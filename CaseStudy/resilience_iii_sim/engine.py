"""Event-driven hybrid simulator of one disturbance event k (within-event time t).

Continuous states (blocked fraction d, aperture activation z, pond head h) are integrated on a
fixed step dt; discrete tasks (detect, inspect, plan, approve, print, QA, install, trigger,
patrol, seal repair) start and finish at grid times and occupy resources (operator, crew,
robot, printer). Safety gates:
  G1 no fabrication/installation/actuation without engineer approval a = 1 (the AI planner
     cannot issue approval; f = 1 forces the fallback policy);
  G2 QA gate on every printed part (cannot be overridden);
  G3 safe-to-trigger chance constraint P(q_down > q_safe | b) <= alpha before opening;
  G4 hard downstream cap q_down <= q_safe by the isolation valve (last resort; chi records
     whether it was needed, i.e. the un-throttled discharge would have exceeded q_safe);
  G5 budget: no task starts if committed cost would exceed the event budget B - ell.
All parameters synthetic. Deterministic given the disturbance sample (CRN streams).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.special import ndtri

from .params import Plant, Capability, Human, Sensing, Policy
from .sensing import Belief, exceedance_probability
from .planner import DesignOption, plan_cached, DELTA
from .disturbances import Disturbance, prior_from

U_LAT, U_VETO, U_PRINT, U_QA, U_INST, U_ACT, U_REG = 0, 1, 2, 6, 10, 11, 12
Z_CAM, Z_FC_PEAK, Z_FC_TIME, Z_VIS = 0, 40, 41, 42
_ZPRED = np.random.default_rng(12345).standard_normal((200, 2))
M_NOMINAL = 1.0


def _ln(mean: float, u: float, cv: float = 0.25) -> float:
    """Lognormal duration with given mean and CV from a fixed uniform."""
    s = math.sqrt(math.log(1 + cv * cv))
    return mean * math.exp(s * float(ndtri(min(max(u, 1e-9), 1 - 1e-9))) - 0.5 * s * s)


def _peak_time(w: Disturbance) -> float:
    tt = np.linspace(0, 16, 641)
    return float(tt[np.argmax(w.inflow(tt))])


def run_event(theta: Capability, human: Human, sensing: Sensing, policy: Policy,
              plant: Plant, w: Disturbance, trace: bool = False) -> dict:
    dt, T = plant.dt, plant.T
    n = int(round(T / dt))
    tgrid = np.linspace(0.0, T, n + 1)
    u, zn = w.u, w.z
    log = []
    has_robot = policy.robot_available and policy.mode in ('robot', 'robot+manual')
    has_crew = policy.mode in ('manual', 'robot+manual') or not has_robot
    B_ev = human.B - human.C_learn
    oracle = sensing.oracle

    res = dict(operator_h=0.0, crew_h=0.0, robot_h=0.0, printer_h=0.0, energy_kWh=0.0,
               material_kg=0.0, failed_parts=0, qa_count=0, module_cost=0.0, qa_cost=0.0)

    def spent():
        return (res['operator_h'] * theta.c_operator + res['crew_h'] * theta.c_manual +
                res['robot_h'] * theta.c_robot + res['printer_h'] * theta.c_printer +
                res['module_cost'] + res['qa_cost'])

    # ---- SENSE: detection and inspection ----
    t_det = 0.1 if (sensing.enabled or oracle) else 0.5
    if has_robot:
        t_insp = t_det + 0.25; res['robot_h'] += 0.25; res['energy_kWh'] += 0.25 * 0.8
    else:
        t_insp = t_det + 0.5; res['operator_h'] += 0.5
    log.append((t_det, 'detect', '')); log.append((t_insp, 'inspect', 'robot' if has_robot else 'operator'))
    prior = policy.learned_prior or prior_from('train')
    bel = Belief(sensing.n_bins, *prior)
    sig_cam = theta.sigma_cam
    H_trace = []
    cam_k = 0
    if oracle:
        bel = Belief(sensing.n_bins, w.d0, 0.005); d_est = w.d0
    elif sensing.enabled:
        obs = w.d0 + sensing.bias + sig_cam * zn[Z_CAM + cam_k]; cam_k += 1
        bel.update(obs, sig_cam); d_est = bel.mean
    else:
        d_est = float(np.clip(w.d0 + 0.12 * zn[Z_VIS], 0, 1))
    H_trace.append((t_insp, bel.entropy_bits()))
    H_plan = bel.entropy_bits()

    # ---- designed seal restoration options (Resilience-I) ----
    robot_busy_until = t_insp
    seal_repair_done = None
    if w.d_seal0 > 0 and policy.seal_option == 'robot' and has_robot:
        seal_repair_done = t_insp + 0.5; robot_busy_until = seal_repair_done
        res['robot_h'] += 0.5; res['energy_kWh'] += 0.4; res['material_kg'] += 0.1
        log.append((seal_repair_done, 'seal_repair', 'robot'))

    # ---- COMPUTE/PLAN ----
    t_plan = t_insp + (theta.tau_plan if policy.planner == 'milp' else 0.25)
    if policy.planner != 'milp':
        res['operator_h'] += 0.25
    m_hat = w.m if oracle else M_NOMINAL
    r_r_nom = theta.r_robot * m_hat if has_robot else 0.0
    r_m_nom = theta.r_manual * m_hat * (plant.eta_interf if has_robot else 1.0) if (has_crew and policy.mode != 'robot') else 0.0
    if policy.mode == 'robot' and has_robot:
        r_m_nom = 0.0
    installer = 'robot' if has_robot else 'crew'
    sfc = 1e-6 if oracle else sensing.sigma_forecast
    fc_peak = w.peak_inflow * math.exp(sfc * zn[Z_FC_PEAK] - 0.5 * sfc ** 2)
    fc_tpeak = _peak_time(w) + (0.0 if oracle else 0.3 * zn[Z_FC_TIME])
    lat_factor = 1.5 - human.trust
    extra_check = 0.5 if human.trust < 0.3 else 0.0
    E_lat = 0.0 if oracle else human.tau_H * lat_factor + extra_check

    chosen, plan, p_exc_chosen = None, None, 0.0
    candidates = []
    if policy.fabrication and policy.planner == 'milp' and not human.f_override:
        names = [d.name for d in theta.library]
        if policy.designs is not None:
            names = [x for x in names if x in policy.designs]
        if human.design_override == 'none':
            names = []
        elif human.design_override is not None:
            names = [x for x in names if x == human.design_override]
        for nm in names:
            dsg = theta.design(nm)
            phi = min(0.99, theta.phi_print * dsg.qa_factor)
            tp = theta.tau_print * dsg.print_factor
            ready = t_plan + E_lat + (tp + theta.tau_qa) / phi
            p_exc = exceedance_probability(dsg, bel.mean, max(bel.sd, 0.02), t_plan, ready,
                                           r_r_nom + r_m_nom, fc_peak, fc_tpeak, sfc, plant,
                                           theta.phi_reg, _ZPRED)
            if p_exc > human.alpha + 1e-12:
                log.append((t_plan, 'chance_constraint_reject', f'{nm} p={p_exc:.3f}'))
                continue
            inst_h = theta.tau_install * (1.0 if installer == 'robot' else 2.0)
            c_inst = inst_h * (theta.c_robot if installer == 'robot' else theta.c_manual)
            cost = ((dsg.module_cost + tp * theta.c_printer + theta.c_qa + theta.tau_qa * theta.c_operator) / phi
                    + c_inst + 0.25 * lat_factor * theta.c_operator + 0.1 * theta.c_operator)
            candidates.append((DesignOption(nm, dsg.beta, dsg.kind, dsg.tau_resp,
                                            round(ready / DELTA) * DELTA,
                                            int(math.ceil(inst_h / DELTA - 1e-9)), round(cost, 4)), p_exc))
    if policy.planner == 'milp':
        opts = tuple(c[0] for c in candidates)
        plan = plan_cached(round(t_plan / DELTA) * DELTA, T, round(min(1.0, d_est) / 0.02) * 0.02,
                           r_r_nom, r_m_nom, theta.c_robot, theta.c_manual, plant.q_safe,
                           round(max(B_ev - spent(), 0.0), 1), opts, installer)
        if plan.design is not None:
            chosen = theta.design(plan.design)
            p_exc_chosen = dict((c[0].name, c[1]) for c in candidates)[plan.design]
        log.append((t_plan, 'plan', f'design={plan.design} t_inst={plan.install_time}'))

    # ---- discrete task state (ACT) ----
    t_approved = t_print_end = t_qa_end = t_ready = t_install_end = t_trigger = None
    attempt = 0; fab_state = 'idle'; z_open = False; reserve = 0.0; next_trig_check = 0.0
    if chosen is not None:
        review_h = 0.25 * lat_factor + extra_check
        res['operator_h'] += review_h
        lat = review_h if oracle else max(review_h, _ln(E_lat, u[U_LAT], 0.5))
        if u[U_VETO] < human.p_veto:
            log.append((t_plan + lat, 'veto', chosen.name)); fab_state = 'vetoed'
        else:
            t_approved = t_plan + lat; fab_state = 'approved'
            log.append((t_approved, 'approve', chosen.name))
            reserve = [c[0] for c in candidates if c[0].name == chosen.name][0].cost
    act_ok = u[U_ACT] < theta.phi_act
    reg_ok = u[U_REG] < (theta.phi_reg if theta.phi_reg_true is None else theta.phi_reg_true)

    clear_until_fixed = None
    if not (sensing.enabled or oracle):
        r_tot = r_r_nom + r_m_nom
        clear_until_fixed = t_plan + (d_est / r_tot if r_tot > 0 else 0.0)
    patrol_done = False
    next_obs = t_insp + sensing.obs_interval
    pending_clear = 0.0

    d_deb, d_seal, z, h = w.d0, w.d_seal0, 0.0, w.q_base ** 2
    Q = np.empty(n + 1); H = np.empty(n + 1); QO = np.empty(n + 1); QIN = w.inflow(tgrid)
    D = np.empty(n + 1); Zs = np.empty(n + 1)
    overflow = 0.0; throttle_h = 0.0; max_qout_un = 0.0
    beta = chosen.beta if chosen is not None else 0.0
    robot_clear_h = crew_clear_h = 0.0

    for i in range(n + 1):
        t = tgrid[i]
        d = min(1.0, d_deb + d_seal)
        Qi = min(plant.q_safe, 1.0 - d + beta * z)
        z_eff = z
        if chosen is not None and chosen.kind == '4D' and reg_ok:
            z_eff = z * min(1.0, max(0.0, (plant.h_c2 - h) / (plant.h_c2 - plant.h_c1)))
        q_un = max(0.0, 1.0 - d + beta * z_eff) * math.sqrt(max(h, 0.0))
        max_qout_un = max(max_qout_un, q_un)
        q_out = min(q_un, plant.q_safe)
        if q_un > plant.q_safe + 1e-9 and i < n:
            throttle_h += dt
        Q[i] = Qi; H[i] = h; QO[i] = q_out; D[i] = d; Zs[i] = z
        if i == n:
            break
        h += (QIN[i] - q_out) * dt / plant.A_p
        if h > plant.h_max:
            overflow += (h - plant.h_max) * plant.A_p; h = plant.h_max

        # fabrication pipeline
        if fab_state == 'approved' and t >= t_approved - 1e-9:
            attempt = 0; fab_state = 'printing'
            tp = _ln(theta.tau_print * chosen.print_factor, u[U_PRINT + attempt])
            t_print_end = t + tp; res['printer_h'] += tp; res['energy_kWh'] += 0.3 * tp
            res['module_cost'] += chosen.module_cost; res['material_kg'] += chosen.material_kg
            log.append((t, 'print_start', f'attempt {attempt}'))
        elif fab_state == 'printing' and t >= t_print_end - 1e-9:
            fab_state = 'qa'; t_qa_end = t + theta.tau_qa
            res['operator_h'] += theta.tau_qa; res['qa_count'] += 1; res['qa_cost'] += theta.c_qa
        elif fab_state == 'qa' and t >= t_qa_end - 1e-9:
            phi = min(0.99, theta.phi_print * chosen.qa_factor)
            if u[U_QA + attempt] < phi:
                fab_state = 'ready'; t_ready = t; log.append((t, 'qa_pass', f'attempt {attempt}'))
            else:
                res['failed_parts'] += 1; log.append((t, 'qa_fail', f'attempt {attempt}'))
                tp_next = theta.tau_print * chosen.print_factor
                if attempt < 3 and t + tp_next < T - 2.0 and spent() + chosen.module_cost + reserve * 0.5 <= B_ev:
                    attempt += 1; fab_state = 'printing'
                    tp = _ln(tp_next, u[U_PRINT + attempt]); t_print_end = t + tp
                    res['printer_h'] += tp; res['energy_kWh'] += 0.3 * tp
                    res['module_cost'] += chosen.module_cost; res['material_kg'] += chosen.material_kg
                    log.append((t, 'print_start', f'attempt {attempt}'))
                else:
                    fab_state = 'fallback'; reserve = 0.0; log.append((t, 'fallback', 'print'))
        if fab_state == 'ready' and t >= max(t_ready, plan.install_time or 0.0) - 1e-9 and t >= robot_busy_until - 1e-9:
            ti = _ln(theta.tau_install * (1.0 if installer == 'robot' else 2.0), u[U_INST])
            t_install_end = t + ti; fab_state = 'installing'
            if installer == 'robot':
                robot_busy_until = t_install_end; res['robot_h'] += ti; res['energy_kWh'] += 0.8 * ti
            else:
                res['crew_h'] += ti
            log.append((t, 'install_start', installer))
        elif fab_state == 'installing' and t >= t_install_end - 1e-9:
            fab_state = 'installed'; reserve = 0.0; log.append((t, 'install_end', ''))
        if fab_state == 'installed':
            p_now = exceedance_probability(chosen, bel.mean if (sensing.enabled or oracle) else d_est,
                                           max(bel.sd, 0.02), t, t, r_r_nom + r_m_nom, fc_peak,
                                           fc_tpeak, sfc, plant, theta.phi_reg, _ZPRED)
            if p_now <= human.alpha + 1e-12 and t_approved is not None:
                t_trigger = t + human.trigger_latency; fab_state = 'triggering'
                res['operator_h'] += human.trigger_latency
            else:
                fab_state = 'installed_wait'; next_trig_check = t + 0.5
        elif fab_state == 'installed_wait' and t >= next_trig_check - 1e-9:
            fab_state = 'installed'
        elif fab_state == 'triggering' and t >= t_trigger - 1e-9:
            if chosen.kind == '3D' or act_ok:
                fab_state = 'active'; z_open = True; log.append((t, 'actuate', chosen.kind))
            else:
                fab_state = 'act_failed'; log.append((t, 'actuation_failure', 'fail-safe closed'))
        if z_open:
            z = 1.0 if (chosen.kind == '3D' or chosen.tau_resp <= 0) else 1.0 - math.exp(-(t + dt - t_trigger) / chosen.tau_resp)

        # SENSE (repeated observations) and belief prediction
        if (sensing.enabled or oracle) and t >= next_obs - 1e-9:
            if oracle:
                bel = Belief(sensing.n_bins, d_deb, 0.005)
            else:
                bel.predict_clear(pending_clear, 0.5 * pending_clear + 0.01)
                if cam_k < 40:
                    obs = d_deb + sensing.bias + sig_cam * zn[Z_CAM + cam_k]; cam_k += 1
                    bel.update(min(max(obs, -0.2), 1.2), sig_cam)
            pending_clear = 0.0
            H_trace.append((t, bel.entropy_bits()))
            next_obs = t + sensing.obs_interval
        # clearing decision
        if oracle:
            want_clear = d_deb > 1e-9
        elif sensing.enabled:
            # continue while P(d > eps_clear | b) >= 0.2 (accounting for clearing since last obs)
            want_clear = float(bel.p[bel.grid > plant.eps_clear + pending_clear].sum()) >= 0.2
        else:
            want_clear = t < clear_until_fixed
            if (not patrol_done) and t >= plant.patrol_time - 1e-9:
                patrol_done = True; res['operator_h'] += 0.25
                est = float(np.clip(d_deb + 0.12 * zn[Z_VIS + 1], 0, 1))
                log.append((t, 'patrol', f'est={est:.3f}'))
                if est > 0.05:
                    r_tot = r_r_nom + r_m_nom
                    clear_until_fixed = t + (est / r_tot if r_tot > 0 else 0.0)
                    want_clear = True
        if t < t_plan - 1e-9:
            want_clear = False
        budget_ok = lambda rate: spent() + reserve + rate * dt <= B_ev + 1e-9
        robot_clearing = False
        if want_clear and has_robot and t >= robot_busy_until - 1e-9 and budget_ok(theta.c_robot):
            robot_clearing = True
            d_deb = max(0.0, d_deb - theta.r_robot * w.m * dt); res['robot_h'] += dt
            res['energy_kWh'] += 0.8 * dt; robot_clear_h += dt; pending_clear += r_r_nom * dt
        crew_free = not (installer == 'crew' and fab_state == 'installing')
        if want_clear and has_crew and policy.mode != 'robot' and crew_free and budget_ok(theta.c_manual):
            eff = plant.eta_interf if robot_clearing else 1.0
            d_deb = max(0.0, d_deb - theta.r_manual * w.m * eff * dt); res['crew_h'] += dt
            crew_clear_h += dt; pending_clear += theta.r_manual * eff * dt
        if d_seal > 0:
            if policy.seal_option == 'self_heal':
                d_seal *= math.exp(-dt / plant.tau_heal)
                if d_seal < 1e-4:
                    d_seal = 0.0
            elif seal_repair_done is not None and t >= seal_repair_done - 1e-9:
                d_seal = 0.0

    # ---- metrics ----
    L = float(np.trapezoid(np.maximum(1.0 - Q, 0.0), tgrid))
    G = float(np.trapezoid(np.maximum(Q - 1.0, 0.0), tgrid))
    Rbar = float(np.trapezoid(Q, tgrid) / T)
    V_in = float(np.trapezoid(QIN, tgrid))
    S = 1.0 - overflow / V_in
    idx = np.where(Q >= 1.0 - plant.eps_clear - 1e-9)[0]   # T_rec with declared tolerance
    t_base = float(tgrid[idx[0]]) if len(idx) else float('nan')
    Ht = np.array(H_trace)
    if len(Ht) > 1:
        tt = np.append(Ht[:, 0], T); hh = np.append(Ht[:, 1], Ht[-1, 1])
        H_bel_mean = float(np.trapezoid(hh, tt) / (tt[-1] - tt[0]))
    else:
        H_bel_mean = float(Ht[0, 1])
    C = spent() + human.C_learn
    out = dict(set=w.set_name, index=w.index, L=L, G=G, Rbar=Rbar, S=S, flood_volume=overflow,
               t_baseline=t_base, peak_Q=float(Q.max()), max_qdown=float(QO.max()),
               max_qdown_unthrottled=max_qout_un, throttle_h=throttle_h,
               chi=int(max_qout_un > plant.q_safe + 1e-9),
               C=C, C_ops=spent(), C_learn=human.C_learn, B=human.B,
               design=chosen.name if chosen is not None else 'none',
               p_exceed_pred=p_exc_chosen, fab_state=fab_state,
               approved=t_approved is not None, actuated=any(e[1] == 'actuate' for e in log),
               actuation_failure=any(e[1] == 'actuation_failure' for e in log),
               vetoed=fab_state == 'vetoed', qa_fail=res['failed_parts'],
               t_approve=t_approved if t_approved is not None else float('nan'),
               t_ready=t_ready if t_ready is not None else float('nan'),
               t_install_end=t_install_end if t_install_end is not None else float('nan'),
               H_belief_plan=H_plan, H_belief_mean=H_bel_mean, H_cap=L,
               robot_clear_h=robot_clear_h, crew_clear_h=crew_clear_h,
               d_est_plan=d_est, d0=w.d0, m=w.m, peak_inflow=w.peak_inflow,
               n_candidates=len(candidates), min_h=float(H.min()),
               q_serv_volume=float(np.trapezoid(QO, tgrid)), **res)
    out['augmented_verified'] = bool(out['actuated'] and G > 1e-9)
    out['log'] = log
    if trace:
        out['trace'] = dict(t=tgrid, Q=Q, h=H, q_out=QO, q_in=QIN, d=D, z=Zs, H_belief=Ht)
    return out
