"""Run every stage of the case study and write CSV results to ../results.

Usage:  python -m resilience_iii_sim.run_all <stage> [<stage> ...]
Stages: highdem opgap legacy events programmes frontiers J human economics joint (or 'all').
All outputs are SYNTHETIC simulation results.
"""
from __future__ import annotations

import math
import os
import sys
import time
from dataclasses import replace
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import pandas as pd

from . import legacy
from .params import (Plant, Human, Sensing, Capability, ALL_DESIGNS, THETA_REF, THETA_AUG,
                     THETA_CLEAR, THETA_BOTH, K0)
from .batch import evaluate, bootstrap_mean_ci
from .scenarios import EVENT_SCENARIOS, PROGRAMME_SCENARIOS, THETAS, POL, B_PROG, ELL
from .learning import run_program
from .frontier import frontier, candidate_policies, clairvoyant
from .classify import classify_event_rows, classify_program

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / 'results'
RES.mkdir(exist_ok=True)
SEED = 2026
N_EVENT = 200
N_FRONT = 100
BUDGETS = list(range(40, 170, 10))
NPROC = max(1, (os.cpu_count() or 2) - 1)


def _quiet():
    fd = os.open(os.devnull, os.O_WRONLY)
    os.dup2(fd, 1)


def _pool():
    return get_context('fork').Pool(NPROC, initializer=_quiet)


def log(msg):
    print(f'[{time.strftime("%H:%M:%S")}] {msg}', file=sys.stderr, flush=True)


def theta_from_row(r) -> Capability:
    lib = tuple(ALL_DESIGNS[x] for x in str(r['library']).split('|') if x and x != 'nan')
    prt = r.get('phi_reg_true')
    prt = None if prt is None or (isinstance(prt, float) and math.isnan(prt)) else float(prt)
    return replace(THETA_REF, r_robot=float(r['r_robot']), tau_print=float(r['tau_print']),
                   tau_install=float(r['tau_install']), phi_print=float(r['phi_print']),
                   phi_act=float(r['phi_act']), phi_reg=float(r['phi_reg']), phi_reg_true=prt,
                   sigma_cam=float(r['sigma_cam']), c_robot=float(r['c_robot']), library=lib,
                   version=int(r['version']))


def stage_legacy():
    ref = pd.read_csv(legacy.reference_csv_path())
    new = pd.DataFrame(legacy.legacy_results())
    num = [c for c in legacy.HEADERS if c != 'scenario']
    diff = float(np.abs(new[num].to_numpy() - ref[num].to_numpy()).max())
    new.to_csv(RES / 'legacy_reproduced.csv', index=False)
    rows = []
    tg = legacy.TIME
    clearing = {'II clearing (r=0.085, 6.5/h)': (0.085, 6.5, 0.0),
                'III-c0 clearing (r=0.095, 6.0/h)': (0.095, 6.0, 0.0),
                'III-c1 clearing (r=0.120, 5.2/h, +8 learning)': (0.120, 5.2, 8.0)}
    modules = {'no module': (None, 0.0), 'module c0 (t_inst=8 h, 25 units)': (8.0, 25.0),
               'module c1 (t_inst=5 h, 20 units)': (5.0, 20.0)}
    for cn, (r, c, lc) in clearing.items():
        for mn, (ti, mc) in modules.items():
            Q, _, _ = legacy.capacity_kernel(tg, legacy.DAMAGE, r, ti, legacy.ALPHA, legacy.TAU_4D, legacy.SAFE_CAPACITY)
            rows.append(dict(clearing=cn, module=mn, L=np.trapezoid(np.maximum(1 - Q, 0), tg),
                             G=np.trapezoid(np.maximum(Q - 1, 0), tg), Rbar=np.trapezoid(Q, tg) / legacy.T,
                             cost=legacy.DAMAGE / r * c + mc + lc))
    pd.DataFrame(rows).to_csv(RES / 'legacy_factorial.csv', index=False)
    log(f'legacy max abs diff = {diff:.3e}')
    return diff


def _event_task(args):
    sc, set_name = args
    df = evaluate(THETAS[sc['theta']], sc['human'], sc['sensing'], POL[sc['policy']], sc['plant'],
                  set_name, N_EVENT, SEED)
    df.insert(0, 'scenario', sc['id']); df.insert(1, 'eval_set', set_name)
    return df


def stage_events():
    tasks = [(sc, s) for sc in EVENT_SCENARIOS for s in sc['sets']]
    with _pool() as p:
        runs = pd.concat(p.map(_event_task, tasks, chunksize=1), ignore_index=True)
    runs.to_csv(RES / 'scenario_event_runs.csv', index=False)
    rows = []
    for sc in EVENT_SCENARIOS:
        th = THETAS[sc['theta']]; pol = POL[sc['policy']]
        adaptive = pol.planner == 'milp' or sc['sensing'].enabled
        for s in sc['sets']:
            g = runs[(runs.scenario == sc['id']) & (runs.eval_set == s)]
            row = dict(id=sc['id'], name=sc['name'], group=sc['group'], intended_class=sc['intended_class'],
                       eval_set=s, n=len(g), theta=sc['theta'], policy=sc['policy'],
                       r_bar=th.r_bar(), Q_max=th.Q_max(sc['plant'].q_safe),
                       **classify_event_rows(g, adaptive, th, THETA_REF))
            for m in ['Rbar', 'L', 'G', 'S', 'C', 'flood_volume', 'throttle_h', 't_baseline', 'peak_Q',
                      'H_belief_mean', 'H_belief_plan', 'operator_h', 'crew_h', 'robot_h', 'printer_h',
                      'energy_kWh', 'material_kg', 'failed_parts']:
                x = g[m].to_numpy(dtype=float); x = x[np.isfinite(x)]
                mu, lo, hi = bootstrap_mean_ci(x, 1000) if len(x) else (np.nan,) * 3
                row[m] = mu
                if m in ('Rbar', 'L', 'G', 'S', 'C'):
                    row[m + '_lo'] = lo; row[m + '_hi'] = hi
            row.update(frac_recovered=float(np.isfinite(g['t_baseline']).mean()),
                       chi_rate=g['chi'].mean(), max_qdown=g['max_qdown'].max(),
                       unapproved_actuation=int(g['unapproved_actuation'].sum()),
                       aug_rate=g['augmented_verified'].mean(), veto_rate=g['vetoed'].mean(),
                       actuation_failure_rate=g['actuation_failure'].mean(),
                       fallback_rate=(g['fab_state'] == 'fallback').mean(),
                       design_mode=g['design'].mode().iloc[0])
            rows.append(row)
    pd.DataFrame(rows).to_csv(RES / 'scenario_event_summary.csv', index=False)
    log(f'events: {len(runs)} runs')


def _prog_task(args):
    sc, rep = args
    kw = dict(sc['kw'])
    shift = kw.pop('ops_shift_at', None)
    if shift is not None:
        kw['ops_schedule'] = (lambda k, s=shift: 'hold' if k >= s else 'ops')
    if kw.pop('qualify_3d_only', False):
        kw['qualify_library'] = tuple(d for d in K0 if d.kind == '3D')
    cyc, _ = run_program(sc['human'], sc['sensing'], POL[sc['policy']], Plant(), K=8,
                         seed=SEED + 101 * rep, **kw)
    cyc.insert(0, 'scenario', sc['id']); cyc.insert(1, 'replicate', rep)
    return cyc


def stage_programmes(reps=3):
    tasks = []
    big = [sc for sc in PROGRAMME_SCENARIOS if sc['id'] == 'P12']
    for sc in PROGRAMME_SCENARIOS:
        if sc['id'] != 'P12':
            tasks += [(sc, r) for r in range(1 if sc['id'] == 'P02' else reps)]
    tasks.sort(key=lambda t: 0 if t[0]['id'] == 'P02' else 1)
    with _pool() as p:
        parts = p.map(_prog_task, tasks, chunksize=1)
    for sc in big:                    # main process: the gate itself runs in parallel
        log(f'programme {sc["id"]} (parallel gate) ...')
        parts.append(_prog_task((sc, 0)))
    cyc = pd.concat(parts, ignore_index=True)
    cyc.to_csv(RES / 'programme_cycles.csv', index=False)
    write_programme_summary(cyc)
    log(f'programmes: {len(cyc)} cycle rows')


def write_programme_summary(cyc):
    """Classify every programme replicate and write programme_summary.csv."""
    rows = []
    for sc in PROGRAMME_SCENARIOS:
        for rep, g in cyc[cyc.scenario == sc['id']].groupby('replicate'):
            cl = classify_program(g, POL[sc['policy']].planner == 'milp' or sc['sensing'].enabled,
                                  gated=sc['kw'].get('gate_on', True))
            rows.append(dict(id=sc['id'], name=sc['name'], intended_class=sc['intended_class'],
                             replicate=rep, final_version=int(g['version'].iloc[-1]),
                             final_library=g['library'].iloc[-1], final_r_robot=g['r_robot'].iloc[-1],
                             final_Q_max=g['Q_max'].iloc[-1], n_proposed=int(g['gate_proposed'].sum()),
                             unapproved_actuation=int(g['unapproved_actuation'].sum()),
                             chi_events=int(g['chi'].sum()), mean_Rbar=g['Rbar'].mean(),
                             mean_C=g['C'].mean(), **cl))
    pd.DataFrame(rows).to_csv(RES / 'programme_summary.csv', index=False)


def _front_task(args):
    label, th, fab, B, human, n, set_name, kind = args
    pols = candidate_policies(fab)
    if kind == 'clair':
        return ('clair', clairvoyant(th, human, Sensing(), Plant(), [B], pols, set_name, n, SEED, label))
    V, full = frontier(th, human, Sensing(), Plant(), [B], pols, set_name, n, SEED, label)
    return ('front', V, full)


def stage_frontiers():
    cyc = pd.read_csv(RES / 'programme_cycles.csv')
    hum0 = Human(B=100, C_learn=0.0); hum_l = Human(B=100, C_learn=ELL)
    jobs = {'II|theta_ref': (THETA_REF, False, hum0)}
    for nm, th in [('F|module_only', THETA_AUG), ('F|clearing_only', THETA_CLEAR), ('F|both', THETA_BOTH)]:
        jobs[nm] = (th, bool(th.library), hum0)
    k_map = []
    for scen in ['P03', 'P12', 'P02', 'P05']:
        g = cyc[(cyc.scenario == scen) & (cyc.replicate == 0)].sort_values('k')
        seen = {}
        for _, r in g.iterrows():
            th = theta_from_row(r); k = int(r['k'])
            if th.key() not in seen:
                lab = f'{scen}|v{th.version}|k{k}'
                seen[th.key()] = lab
                jobs[lab] = (th, bool(th.library), hum_l if (k >= 1 and scen != 'P05') else hum0)
            k_map.append(dict(scenario=scen, k=k, label=seen[th.key()]))
    pd.DataFrame(k_map).to_csv(RES / 'frontier_k_map.csv', index=False)
    tasks = [(lab, th, fab, B, hum, N_FRONT, 'hold', 'front') for lab, (th, fab, hum) in jobs.items() for B in BUDGETS]
    last = [l for l in jobs if l.startswith('P03')][-1]
    for lab in ['II|theta_ref', 'F|module_only', 'F|both', last]:
        th, fab, hum = jobs[lab]
        tasks += [(lab, th, fab, B, hum, N_FRONT, 'hold', 'clair') for B in BUDGETS]
    for lab in ['II|theta_ref', 'F|module_only', 'F|both']:
        th, fab, hum = jobs[lab]
        tasks += [(lab + '|lowdem', th, fab, B, hum, N_FRONT, 'lowdem', 'front') for B in BUDGETS]
        tasks += [(lab + '|train', th, fab, B, hum, N_FRONT, 'train', 'front') for B in BUDGETS]
    log(f'frontier tasks: {len(tasks)}')
    with _pool() as p:
        out = p.map(_front_task, tasks, chunksize=1)
    pd.concat([o[1] for o in out if o[0] == 'front'], ignore_index=True).to_csv(RES / 'frontier_V.csv', index=False)
    pd.concat([o[2] for o in out if o[0] == 'front'], ignore_index=True).to_csv(RES / 'frontier_policy_table.csv', index=False)
    pd.concat([o[1] for o in out if o[0] == 'clair'], ignore_index=True).to_csv(RES / 'frontier_clairvoyant.csv', index=False)
    log('frontiers done')


def _J_task(args):
    lab, th, hum, pol = args
    df = evaluate(th, hum, Sensing(), pol, Plant(), 'hold', N_EVENT, SEED)
    return dict(label=lab, B=hum.B, J=df['Rbar'].mean(), J_lo=bootstrap_mean_ci(df['Rbar'], 1000)[1],
                J_hi=bootstrap_mean_ci(df['Rbar'], 1000)[2], J_S=df['S'].mean(), EC=df['C'].mean(),
                chi_rate=df['chi'].mean(), G=df['G'].mean(), L=df['L'].mean())


def stage_J():
    """J_k of the deployed pair on D_hold at B = 100 and at the programme budget B = 140."""
    cyc = pd.read_csv(RES / 'programme_cycles.csv')
    tasks = []
    for scen in ['P01', 'P02', 'P12', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09']:
        for rep in sorted(cyc[cyc.scenario == scen].replicate.unique()):
            g = cyc[(cyc.scenario == scen) & (cyc.replicate == rep)].sort_values('k')
            for _, r in g.iterrows():
                k = int(r['k'])
                ell = ELL if (k >= 1 and scen not in ('P01', 'P05')) else 0.0
                pol = POL['II_opt'] if scen == 'P01' else POL['III_auto']
                for B in (100.0, B_PROG):
                    tasks.append((f'{scen}|{rep}|{k}', theta_from_row(r), Human(B=B, C_learn=ell), pol))
    with _pool() as p:
        J = pd.DataFrame(p.map(_J_task, tasks, chunksize=2))
    J[['scenario', 'replicate', 'k']] = J['label'].str.split('|', expand=True)
    J.to_csv(RES / 'J_k_deployed.csv', index=False)
    log('J_k done')


def _human_task(args):
    kind, val, th, hum, pol = args
    df = evaluate(th, hum, Sensing(), pol, Plant(), 'hold', N_EVENT, SEED)
    return dict(variable=kind, value=val, Rbar=df['Rbar'].mean(), S=df['S'].mean(), G=df['G'].mean(),
                L=df['L'].mean(), C=df['C'].mean(), aug_rate=df['augmented_verified'].mean(),
                chi_rate=df['chi'].mean(), design_4D=(df['design'].str.startswith('4D')).mean(),
                design_none=(df['design'] == 'none').mean(), veto_rate=df['vetoed'].mean(),
                Rbar_sd=df['Rbar'].std(), n=len(df))


def _ell_task(args):
    ell, rep = args
    hum = Human(B=B_PROG, C_learn=ell)
    _, ths = run_program(hum, Sensing(), POL['III_auto'], Plant(), K=8, seed=SEED + 101 * rep,
                         gate_method='bootstrap', n_gate=300)
    thK = ths[-1]
    out = []
    for B in [100, 140]:
        df = evaluate(thK, replace(hum, B=B), Sensing(), POL['III_auto'], Plant(), 'hold', N_FRONT, SEED)
        out.append(dict(variable='ell', value=ell, replicate=rep, B=B, Rbar=df['Rbar'].mean(),
                        S=df['S'].mean(), C=df['C'].mean(), final_version=thK.version,
                        final_r_robot=thK.r_robot, final_beta_max=thK.beta_max,
                        cum_learning_cost=8 * ell))
    return out


def stage_human():
    th = THETA_AUG; base = Human(B=140.0); pol = POL['III_auto']
    tasks = [('alpha', a, th, replace(base, alpha=a), pol) for a in [0.005, 0.01, 0.02, 0.05, 0.10, 0.20, 0.40]]
    tasks += [('tau_H', x, th, replace(base, tau_H=x), pol) for x in [0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0]]
    tasks += [('trust', x, th, replace(base, trust=x), pol) for x in [0.1, 0.3, 0.5, 0.7, 0.9]]
    tasks += [('p_veto', x, th, replace(base, p_veto=x), pol) for x in [0.0, 0.25, 0.5, 0.75, 1.0]]
    tasks += [('B', B, th, replace(base, B=float(B)), pol) for B in BUDGETS]
    with _pool() as p:
        out = p.map(_human_task, tasks, chunksize=1)
        ell = p.map(_ell_task, [(e, r) for e in [0.0, 4.0, 8.0, 16.0] for r in range(3)], chunksize=1)
    pd.DataFrame(out).to_csv(RES / 'human_sweeps.csv', index=False)
    pd.DataFrame([x for o in ell for x in o]).to_csv(RES / 'human_learning_allocation.csv', index=False)
    log('human sweeps done')


def stage_economics():
    """C_II(rho) from the theta_ref frontier and break-even K* (paper Eq. (16); Proposition S7) for the P03 programme."""
    V = pd.read_csv(RES / 'frontier_V.csv'); km = pd.read_csv(RES / 'frontier_k_map.csv')
    V = V[V.objective == 'Rbar']
    II = V[V.label == 'II|theta_ref'].sort_values('B')
    ceiling = float(II['V'].max())
    rows = []
    for rho in np.round(np.arange(0.60, 1.001, 0.01), 3):
        ok = II[II['V'] >= rho]
        rows.append(dict(rho_hat=rho, C_II=float(ok['B'].min()) if len(ok) else np.inf, II_ceiling=ceiling))
    cii = pd.DataFrame(rows); cii.to_csv(RES / 'economics_C_II.csv', index=False)
    I_inv = 12 * 2.0 + 40.0     # synthetic: 12 qualification trials x 2 + 40 allocated capital
    p = km[km.scenario == 'P03'].sort_values('k')
    out = []
    for rho in sorted(set(np.round(np.arange(0.66, ceiling + 1e-9, 0.02), 2)) | {round(ceiling + 0.02, 2), round(ceiling + 0.05, 2)}):
        CII = float(cii.loc[np.isclose(cii.rho_hat, rho), 'C_II'].iloc[0]) if np.isclose(cii.rho_hat, rho).any() else np.inf
        ck = []
        for _, r in p.iterrows():
            g = V[V.label == r['label']].sort_values('B')
            ok = g[g['V'] >= rho]
            ck.append(float(ok['B'].min()) if len(ok) else np.inf)
        ops = np.array([c - (ELL if i >= 1 else 0.0) for i, c in enumerate(ck)])
        rec = dict(rho_hat=rho, C_II=CII, I=I_inv, ell=ELL, c_k=';'.join(f'{x:.0f}' for x in ck))
        fin = np.isfinite(ops[1:])
        if fin.sum() >= 1:
            o = ops[1:][fin]; c1 = float(o[0]); cinf = float(o.min())
            ex = o - cinf; kk = np.arange(len(ex)); pos = ex > 1e-9
            gamma = float(np.exp(np.polyfit(kk[pos], np.log(ex[pos]), 1)[0])) if pos.sum() >= 2 else 0.0
            gamma = min(max(gamma, 0.0), 0.99)
            s_inf = CII - cinf - ELL
            Kstar = math.ceil((I_inv + (c1 - cinf) / (1 - gamma)) / s_inf) if (np.isfinite(s_inf) and s_inf > 0) else (0 if not np.isfinite(CII) else np.inf)
            rec.update(c_1=c1, c_inf=cinf, gamma=gamma, s_inf=s_inf, K_star=Kstar,
                       note='II infeasible (C_II = inf): any finite III cost dominates' if not np.isfinite(CII) else '')
        else:
            rec.update(c_1=np.nan, c_inf=np.nan, gamma=np.nan, s_inf=np.nan, K_star=np.nan,
                       note='III frontier also below rho on budget grid')
        out.append(rec)
    pd.DataFrame(out).to_csv(RES / 'economics_breakeven.csv', index=False)
    log('economics done')


def _front_task_plant(args):
    label, th, fab, B, human, n, set_name, plant = args
    V, full = frontier(th, human, Sensing(), plant, [B], candidate_policies(fab), set_name, n, SEED, label)
    return V, full


def stage_highdem():
    """Frontiers on the storage-limited plant (h_max = h0); E29-E34 run in stage_events."""
    from .scenarios import P_HD
    hum0 = Human(B=100, C_learn=0.0)
    tasks = [(f'{lab}|{tag}', th, bool(th.library), B, hum0, N_FRONT, st, P_HD)
             for tag, st in [('highdem', 'hold'), ('late', 'late')]
             for lab, th in [('II|theta_ref', THETA_REF), ('F|module_only', THETA_AUG),
                             ('F|clearing_only', THETA_CLEAR), ('F|both', THETA_BOTH)]
             for B in BUDGETS]
    with _pool() as p:
        out = p.map(_front_task_plant, tasks, chunksize=1)
    V = pd.concat([o[0] for o in out], ignore_index=True)
    F = pd.concat([o[1] for o in out], ignore_index=True)
    V.to_csv(RES / 'frontier_V_highdem.csv', index=False)
    F.to_csv(RES / 'frontier_policy_table_highdem.csv', index=False)
    log('highdem frontiers done')


def stage_opgap():
    from .opgap import stage_opgap as f
    f()



def stage_joint():
    """P12 repeated with delta_k = delta/8 per gate decision, so that the gate guarantee holds jointly
    over the eight decisions at 1 - delta = 0.95 (union bound), with n = 20000 held-out trials per gate."""
    sc = dict([s for s in PROGRAMME_SCENARIOS if s['id'] == 'P12'][0])
    sc['kw'] = dict(sc['kw'], n_gate=20000, delta=0.05 / 8)
    sc['id'] = 'P12joint'
    log('programme P12joint (parallel gate, joint confidence) ...')
    cyc = _prog_task((sc, 0))
    cyc.to_csv(RES / 'programme_cycles_P12_joint.csv', index=False)
    log('joint-confidence programme done')


STAGES = dict(highdem=stage_highdem, opgap=stage_opgap, legacy=stage_legacy, events=stage_events, programmes=stage_programmes,
              frontiers=stage_frontiers, J=stage_J, human=stage_human, economics=stage_economics, joint=stage_joint)

if __name__ == '__main__':
    args = sys.argv[1:] or ['all']
    if args == ['all']:
        args = list(STAGES)
    for a in args:
        t0 = time.time(); log(f'stage {a} ...')
        STAGES[a]()
        log(f'stage {a} finished in {time.time() - t0:.0f} s')
