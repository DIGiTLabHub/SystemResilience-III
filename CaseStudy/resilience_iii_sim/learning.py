"""Cycle-level (k) production-capacity update with the evidence gate (paper Section 3.5;
Definition S5, Proposition S5) and rollback.

theta_{k+1} = Proj_{Theta_cert}[theta_k + eta_k v_k Delta theta_k], eta_k = 1,
v_k = v^stat_k * a^gate_k * v^dom_k.

* propose(): SYNTHETIC truth model of what one cycle of bench trials (funded by the learning
  allocation ell = y^H.C_learn) does to the production capacity: learning-curve gains with
  diminishing returns, qualification of larger designs after enough cumulative trials, and
  (with probability p_bad) a harmful component. It stands in for real experimental learning.
* gate(): paired trials of incumbent and candidate on FRESH held-out draws from D_hold
  (set 'gate', a new offset each cycle, disjoint from the frontier sample). Hoeffding version:
  v^stat = 1{D^ - 2 Dbar eps_n > eps_min} 1{C^ + Cbar eps_n <= B} 1{chi^ + eps_n <= alpha},
  eps_n = sqrt(ln(3/delta)/(2n)). A bootstrap version at level 1 - delta/3 per factor is also
  provided (any one-sided bound may replace Hoeffding's; paper Section 3.5). v^dom enforces
  retention (condition (ii) of paper Section 3.7; Assumption S2(ii)): the candidate must dominate
  the incumbent componentwise.
* rollback monitor: if the isolation valve was needed (chi = 1) in >= 2 of the last 3
  operational events, or realised Rbar falls below the gate's predicted 5th percentile in 2
  consecutive events, theta reverts to the previous certified version.
* re-certification: at every gate the incumbent's own violation rate on the fresh draws is
  bounded; if its UCB exceeds alpha, the candidate is rejected and theta rolls back.
"""
from __future__ import annotations

import math
from dataclasses import replace

import numpy as np
import pandas as pd

from .params import Capability, CertifiedSet, ALL_DESIGNS, THETA0, K0 as K0_DEFAULT
from .batch import evaluate, evaluate_parallel, disturbances
from .engine import run_event
from .disturbances import prior_from

C_TRIAL = 2.0     # cost units per bench trial (synthetic)
QUALIFY = {'4D-b0.25': 8, '3D-b0.25': 12, '4D-b0.30': 16}   # cumulative trials needed
D_BAR = 1.30      # a-priori range of the paired Rbar difference (Rbar in [0, q_safe])
C_BAR_FACTOR = 1.2   # a-priori cost range [0, 1.2 B] (G5 caps committed cost near B)


def project(th: Capability, cert: CertifiedSet = CertifiedSet()) -> Capability:
    lib = tuple(d for d in th.library if d.beta <= cert.beta_max + 1e-12)
    return replace(th, r_robot=min(th.r_robot, cert.r_robot_max),
                   tau_print=max(th.tau_print, cert.tau_print_min),
                   tau_install=max(th.tau_install, cert.tau_install_min),
                   phi_print=min(max(th.phi_print, 0.0), cert.phi_max),
                   phi_act=min(max(th.phi_act, 0.0), cert.phi_max),
                   phi_reg=min(max(th.phi_reg, 0.0), cert.phi_max),
                   c_robot=max(th.c_robot, cert.c_robot_min), library=lib)


def propose(th: Capability, n_trials: int, cum_trials: int, rng, truth='learning', p_bad=0.25,
            allowed_kinds=('3D', '4D')):
    harm = ''
    if truth == 'none' or n_trials <= 0:
        cand = replace(th, r_robot=th.r_robot + rng.normal(0, 0.001))
    else:
        n = n_trials
        cand = replace(th,
                       r_robot=th.r_robot + (0.15 - th.r_robot) * 0.8 * (1 - math.exp(-n / 10)),
                       tau_print=1.0 + (th.tau_print - 1.0) * math.exp(-n / 8),
                       tau_install=0.3 + (th.tau_install - 0.3) * math.exp(-n / 12),
                       phi_print=1 - (1 - th.phi_print) * math.exp(-n / 10),
                       phi_act=1 - (1 - th.phi_act) * math.exp(-n / 12),
                       c_robot=3.0 + (th.c_robot - 3.0) * math.exp(-n / 20))
        lib = list(th.library)
        for nm, need in QUALIFY.items():
            dsg = ALL_DESIGNS[nm]
            if cum_trials >= need and dsg.kind in allowed_kinds and nm not in [d.name for d in lib]:
                lib.append(dsg)
        cand = replace(cand, library=tuple(lib))
    if truth in ('learning', 'harmful') and n_trials > 0:
        if rng.uniform() < (1.0 if truth == 'harmful' else p_bad):
            kind = rng.integers(0, 3)
            if kind == 0:
                cand = replace(cand, phi_print=max(0.3, cand.phi_print - 0.40)); harm = 'phi_print-0.40'
            elif kind == 1:
                cand = replace(cand, phi_act=max(0.2, cand.phi_act - 0.50)); harm = 'phi_act-0.50'
            else:
                cand = replace(cand, r_robot=max(0.02, th.r_robot - 0.04)); harm = 'r_robot-0.04'
    return replace(cand, version=th.version + 1), harm


EPS_MIN = 0.005   # declared minimum practical improvement in E[Rbar]


def gate(th, cand, human, sensing, policy, plant, n_gate=3000, seed=2026, k=0, delta=0.05,
         eps_min=EPS_MIN, method='hoeffding', require_dominance=True):
    off = 100000 + 20000 * k
    a = evaluate_parallel(th, human, sensing, policy, plant, 'gate', n_gate, seed, off)
    b = evaluate_parallel(cand, human, sensing, policy, plant, 'gate', n_gate, seed, off)
    D = (b['Rbar'] - a['Rbar']).to_numpy(); C = b['C'].to_numpy(); chi = b['chi'].to_numpy()
    n = len(D); B = human.B; Cbar = C_BAR_FACTOR * B
    Dh, Ch, chih = float(D.mean()), float(C.mean()), float(chi.mean())
    eps_n = float(np.sqrt(np.log(3 / delta) / (2 * n)))
    if method == 'hoeffding':
        lcb_D = Dh - 2 * D_BAR * eps_n; ucb_C = Ch + Cbar * eps_n; ucb_chi = chih + eps_n
    else:
        rng = np.random.default_rng(seed + 7 + k)
        idx = rng.integers(0, n, (4000, n)); q = delta / 3
        lcb_D = float(np.quantile(D[idx].mean(1), q))
        ucb_C = float(np.quantile(C[idx].mean(1), 1 - q))
        ucb_chi = float(np.quantile(chi[idx].mean(1), 1 - q))
    chi_inc = a['chi'].to_numpy()
    if method == 'hoeffding':
        ucb_chi_inc = float(chi_inc.mean()) + eps_n
    else:
        ucb_chi_inc = float(np.quantile(chi_inc[idx].mean(1), 1 - q))
    f1 = lcb_D > eps_min; f2 = ucb_C <= B; f3 = ucb_chi <= human.alpha
    v_stat = int(f1 and f2 and f3)
    v_dom = int(cand.dominates(th)) if require_dominance else 1
    a_gate = int(bool(human.approve_theta))
    n_req = float(math.log(3 / delta) * 2 * D_BAR ** 2 / (Dh - eps_min) ** 2) if Dh > eps_min else np.inf
    return dict(v=int(v_stat and v_dom and a_gate), v_stat=v_stat, v_dom=v_dom, a_gate=a_gate,
                f_improve=int(f1), f_cost=int(f2), f_safety=int(f3), n=n, method=method,
                delta=delta, eps_n=eps_n, D_hat=Dh, C_hat=Ch, chi_hat=chih, LCB_D=float(lcb_D),
                UCB_C=float(ucb_C), UCB_chi=float(ucb_chi), n_required_hoeffding=n_req,
                chi_hat_incumbent=float(chi_inc.mean()), UCB_chi_incumbent=ucb_chi_inc,
                recert_fail=int(ucb_chi_inc > human.alpha),
                R_old_mean=float(a['Rbar'].mean()), R_new_mean=float(b['Rbar'].mean()),
                R_new_q05=float(np.quantile(b['Rbar'], 0.05)))


def theta_row(th: Capability) -> dict:
    return dict(version=th.version, r_robot=th.r_robot, tau_print=th.tau_print,
                tau_install=th.tau_install, phi_print=th.phi_print, phi_act=th.phi_act,
                phi_reg=th.phi_reg, phi_reg_true=th.phi_reg_true, sigma_cam=th.sigma_cam,
                c_robot=th.c_robot, library='|'.join(d.name for d in th.library),
                beta_max=th.beta_max)


def run_program(human, sensing, policy, plant, K=8, seed=2026, learn=True, gate_on=True,
                truth='learning', p_bad=0.25, n_gate=3000, gate_method='hoeffding', delta=0.05,
                ops_schedule=None, theta0=THETA0, qualify_library=K0_DEFAULT, prior_learning=False,
                allowed_kinds=('3D', '4D'), latent_at=None, require_dominance=True,
                eps_min=EPS_MIN):
    """Run cycles k = 0..K from theta_0 = theta0 (default theta_ref).

    End of cycle 0: candidate = theta_0 + qualified library K_0 (one-time qualification
    investment I, outside per-event cost). End of cycles k >= 1: learning candidate funded by
    ell = human.C_learn, charged in every event from k = 1. Candidates pass Proj_{Theta_cert}
    and the evidence gate (if gate_on). Returns (cycles DataFrame, list of theta_k).
    """
    rng = np.random.default_rng([seed, 99])
    th = theta0; history = [th]; thetas, rows = [], []
    cum = 0; deployed_pred_q05 = None; recent_chi, below = [], 0; obs_d = []; pol = policy
    for k in range(K + 1):
        thetas.append(th)
        set_name = ops_schedule(k) if ops_schedule else 'ops'
        w = disturbances(set_name, K + 1, seed + 1000 * (k + 1))[k]
        hk = human if (learn and k >= 1) else replace(human, C_learn=0.0)
        ev = run_event(th, hk, sensing, pol, plant, w)
        row = dict(k=k, ops_set=set_name, Rbar=ev['Rbar'], L=ev['L'], G=ev['G'], S=ev['S'],
                   C=ev['C'], design=ev['design'], actuated=ev['actuated'], chi=ev['chi'],
                   augmented_verified=ev['augmented_verified'], throttle_h=ev['throttle_h'],
                   unapproved_actuation=bool(ev['actuated'] and not ev['approved']),
                   H_belief_mean=ev['H_belief_mean'], Q_max=th.Q_max(plant.q_safe),
                   r_bar=th.r_bar(plant.eta_interf), **theta_row(th))
        rolled = 0
        if len(history) > 1:
            recent_chi.append(int(ev['chi']))
            below = below + 1 if (deployed_pred_q05 is not None and ev['Rbar'] < deployed_pred_q05) else 0
            if sum(recent_chi[-3:]) >= 2 or below >= 2:
                history.pop(); th = history[-1]; rolled = 1
                recent_chi, below, deployed_pred_q05 = [], 0, None
        row['rollback'] = rolled
        if prior_learning:      # Resilience-II: information-structure learning, theta fixed
            obs_d.append(ev['d_est_plan'])
            if len(obs_d) >= 2:
                m0, s0 = prior_from('train'); n_ = len(obs_d)
                mu = (m0 * 2 + np.sum(obs_d)) / (2 + n_)
                sd = max(0.03, float(np.sqrt((s0 ** 2 * 2 + np.var(obs_d) * n_) / (2 + n_))))
                pol = replace(pol, learned_prior=(float(mu), sd))
        g = dict(v=np.nan, harm='', proposed=0, kind='')
        if k < K and learn and not rolled:
            harm = ''; cand = None; kind = ''
            if qualify_library and not th.library:
                # qualification of K_0 (retried each cycle until accepted); from k >= 1 it is
                # combined with the funded learning proposal
                if k >= 1 and human.C_learn > 0:
                    n_tr = int(human.C_learn // C_TRIAL); cum += n_tr
                    cand, harm = propose(th, n_tr, cum, rng, 'learning' if truth == 'latent' else truth,
                                         p_bad, allowed_kinds)
                    lib = tuple(qualify_library) + tuple(d for d in cand.library if d not in qualify_library)
                    cand = replace(cand, library=lib); kind = 'qualification+learning'
                else:
                    cand = replace(th, library=tuple(qualify_library), version=th.version + 1); kind = 'qualification'
            elif human.C_learn > 0:
                n_tr = int(human.C_learn // C_TRIAL); cum += n_tr
                cand, harm = propose(th, n_tr, cum, rng, 'learning' if truth == 'latent' else truth,
                                     p_bad, allowed_kinds); kind = 'learning'
            if cand is not None:
                cand = project(cand)
                if gate_on:
                    gres = gate(th, cand, human, sensing, policy, plant, n_gate, seed, k, delta,
                                eps_min=eps_min, method=gate_method, require_dominance=require_dominance)
                else:
                    gres = dict(v=1)
                g = dict(gres, harm=harm, proposed=1, kind=kind)
                if gate_on and gres.get('recert_fail', 0) == 1 and len(history) > 1:
                    # re-certification of the deployed production capacity failed on fresh held-out
                    # draws: reject the candidate and roll back to the previous certified version
                    history.pop(); th = history[-1]; g['v'] = 0; g['recert_rollback'] = 1
                    recent_chi, below, deployed_pred_q05 = [], 0, None
                    row['rollback'] = 1
                elif gres['v'] == 1:
                    if truth == 'latent' and latent_at is not None and k >= latent_at and cand.phi_reg_true is None \
                            and not any(t.phi_reg_true is not None for t in history):
                        # defect develops in service after the gate passed (material ageing):
                        # the 4D closure works with probability 0.2 instead of phi_reg
                        cand = replace(cand, phi_reg_true=0.2); harm = 'latent in-service phi_reg_true=0.2'
                        g['harm'] = harm
                    th = cand; history.append(th); deployed_pred_q05 = gres.get('R_new_q05')
                    recent_chi, below = [], 0
        row.update({f'gate_{a}': b for a, b in g.items()})
        rows.append(row)
    return pd.DataFrame(rows), thetas
