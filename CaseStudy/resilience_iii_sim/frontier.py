"""Safe resilience-resource frontier V_k(B; D) and clairvoyant approximation Vbar.

V(B;D|theta) = max over the declared policy class of E_D[rho] s.t. E_D[C] <= B, with the
chance constraint applied per decision (gate G3; a posteriori every reported frontier policy
has a violation rate <= 0.02) and G1-G5 enforced by construction. rho is Rbar
(default) or S. The policy class: {manual, robot, robot+manual} x {no fabrication, fabrication
with chance-constrained MILP design choice}. D_hold is never used for learning; the gate uses
disjoint fresh draws.
Closure (condition (iii) of paper Section 3.7; Assumption S2(iii)): the class is closed under the dominance maps used here
(adding designs to K or raising productivities leaves every incumbent policy available), so
causal-frontier monotonicity in theta is expected up to Monte Carlo error.
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np
import pandas as pd

from .params import Policy
from .batch import evaluate


def candidate_policies(fabrication: bool, robot_available: bool = True, designs=None):
    modes = ['manual', 'robot', 'robot+manual'] if robot_available else ['manual']
    pols = [Policy(name=f'{m}|nofab', mode=m, planner='milp', fabrication=False,
                   robot_available=robot_available) for m in modes]
    if fabrication:
        pols += [Policy(name=f'{m}|fab', mode=m, planner='milp', fabrication=True, designs=designs,
                        robot_available=robot_available) for m in modes]
    return pols


def frontier(theta, human, sensing, plant, budgets, policies, set_name='hold', n=100, seed=2026,
             label='', n_boot=1000):
    rows = []
    for B in budgets:
        hB = replace(human, B=float(B))
        for pol in policies:
            df = evaluate(theta, hB, sensing, pol, plant, set_name, n, seed)
            rows.append(dict(label=label, B=B, policy=pol.name, ER=df['Rbar'].mean(),
                             ES=df['S'].mean(), EL=df['L'].mean(), EG=df['G'].mean(),
                             EC=df['C'].mean(), maxC=df['C'].max(), chi_rate=df['chi'].mean(),
                             aug_rate=df['augmented_verified'].mean(),
                             R_samples=df['Rbar'].to_numpy(), S_samples=df['S'].to_numpy()))
    full = pd.DataFrame(rows)
    out = []
    rng = np.random.default_rng(seed)
    for B, g in full.groupby('B'):
        feas = g[g['EC'] <= B + 1e-9]
        for obj, col, smp in (('Rbar', 'ER', 'R_samples'), ('S', 'ES', 'S_samples')):
            if len(feas) == 0:
                out.append(dict(label=label, B=B, objective=obj, V=np.nan, lo=np.nan, hi=np.nan,
                                policy='infeasible'))
                continue
            best = feas.loc[feas[col].idxmax()]
            x = best[smp]
            bm = x[rng.integers(0, len(x), (n_boot, len(x)))].mean(axis=1)
            out.append(dict(label=label, B=B, objective=obj, V=float(best[col]),
                            lo=float(np.quantile(bm, 0.025)), hi=float(np.quantile(bm, 0.975)),
                            policy=best['policy'], EC=float(best['EC']), EL=float(best['EL']),
                            EG=float(best['EG']), aug_rate=float(best['aug_rate']),
                            chi_rate=float(best['chi_rate']), n=len(x)))
    return pd.DataFrame(out), full.drop(columns=['R_samples', 'S_samples'])


def clairvoyant(theta, human, sensing, plant, budgets, policies, set_name='hold', n=100,
                seed=2026, label=''):
    """Approximate clairvoyant frontier: oracle information about w at event start (true d0,
    debris multiplier, inflow; zero approval latency) and per-w choice of the best policy class
    with C(w) <= B. Approximation within the simulated policy class, not a proven upper bound."""
    so = replace(sensing, oracle=True, enabled=True, bias=0.0)
    out = []
    for B in budgets:
        hB = replace(human, B=float(B))
        R, S = [], []
        for pol in policies:
            df = evaluate(theta, hB, so, pol, plant, set_name, n, seed)
            ok = (df['C'] <= B + 1e-9).to_numpy()
            R.append(np.where(ok, df['Rbar'].to_numpy(), -np.inf))
            S.append(np.where(ok, df['S'].to_numpy(), -np.inf))
        R = np.max(np.vstack(R), axis=0); S = np.max(np.vstack(S), axis=0)
        f = np.isfinite(R)
        out.append(dict(label=label, B=B, Vbar_R=float(R[f].mean()) if f.any() else np.nan,
                        Vbar_S=float(S[f].mean()) if f.any() else np.nan, n_feasible=int(f.sum())))
    return pd.DataFrame(out)
