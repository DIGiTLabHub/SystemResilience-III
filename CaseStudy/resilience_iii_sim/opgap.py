"""Operational gap Delta^op = Vbar(B; D_hold | theta) - J(pi_deployed; theta) on the same n = 100
held-out disturbances used for the frontier (synthetic). Also reports the causal frontier V."""
from __future__ import annotations

import pandas as pd

from .params import Human, Sensing, Plant, THETA_REF, THETA_AUG, THETA_BOTH
from .batch import evaluate
from .scenarios import POL, ELL
from .run_all import RES, theta_from_row, N_FRONT, SEED, log


def stage_opgap():
    V = pd.read_csv(RES / 'frontier_V.csv'); V = V[V.objective == 'Rbar']
    CV = pd.read_csv(RES / 'frontier_clairvoyant.csv')
    cyc = pd.read_csv(RES / 'programme_cycles.csv')
    last = cyc[(cyc.scenario == 'P03') & (cyc.replicate == 0)].sort_values('k').iloc[-1]
    th_last = theta_from_row(last)
    lab_last = [l for l in CV.label.unique() if l.startswith('P03')][0]
    cases = [('II|theta_ref', THETA_REF, 'II_opt', 0.0, 'Resilience-II deployed (sensing + MILP)'),
             ('F|module_only', THETA_AUG, 'III_auto', 0.0, 'module only, deployed fabrication policy'),
             ('F|both', THETA_BOTH, 'III_auto', 0.0, 'module + clearing, deployed fabrication policy'),
             (lab_last, th_last, 'III_auto', ELL, 'P03 final capability, deployed policy')]
    rows = []
    for lab, th, pol, ell, nm in cases:
        for B in (60, 100, 140):
            df = evaluate(th, Human(B=float(B), C_learn=ell), Sensing(), POL[pol], Plant(), 'hold', N_FRONT, SEED)
            v = V[(V.label == lab) & (V.B == B)]['V']
            vb = CV[(CV.label == lab) & (CV.B == B)]['Vbar_R']
            J = float(df['Rbar'].mean())
            rows.append(dict(label=lab, description=nm, B=B, J=J, V=float(v.iloc[0]) if len(v) else float('nan'),
                             Vbar_approx=float(vb.iloc[0]) if len(vb) else float('nan'),
                             gap_V_minus_J=(float(v.iloc[0]) - J) if len(v) else float('nan'),
                             op_gap_Vbar_minus_J=(float(vb.iloc[0]) - J) if len(vb) else float('nan'), n=N_FRONT))
    pd.DataFrame(rows).to_csv(RES / 'operational_gap.csv', index=False)
    log('operational gap done')
