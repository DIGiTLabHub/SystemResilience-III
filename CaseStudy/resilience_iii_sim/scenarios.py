"""Scenario matrix (event level and programme level). All parameter values are synthetic.

Intended class follows the level definitions of paper Section 3.6 (Definition S6); the realised class is
computed from simulation output by classify.py and may differ (e.g. a vetoed design leaves an
event without augmentation).
"""
from __future__ import annotations

from dataclasses import replace

from .params import (Plant, Human, Sensing, Policy, THETA_REF, THETA_AUG, THETA_CLEAR,
                     THETA_BOTH, K0)

B_EVENT = 140.0     # default per-event budget for event scenarios (cost units)
B_PROG = 140.0      # default per-event budget in programmes
ELL = 8.0           # default learning allocation ell per event (legacy allocated learning cost)

THETAS = {'ref': THETA_REF, 'aug': THETA_AUG, 'clear': THETA_CLEAR, 'both': THETA_BOTH,
          'aug_lowphi': replace(THETA_AUG, phi_print=0.40),
          'aug_lowact': replace(THETA_AUG, phi_act=0.30)}

POL = {
    'I_manual':  Policy(name='I_manual', mode='manual', planner='fixed', fabrication=False),
    'I_robot':   Policy(name='I_robot', mode='robot', planner='fixed', fabrication=False),
    'I_selfheal': Policy(name='I_selfheal', mode='manual', planner='fixed', fabrication=False, seal_option='self_heal'),
    'I_robotseal': Policy(name='I_robotseal', mode='robot', planner='fixed', fabrication=False, seal_option='robot'),
    'II_opt':    Policy(name='II_opt', mode='robot+manual', planner='milp', fabrication=False),
    'II_robot':  Policy(name='II_robot', mode='robot', planner='milp', fabrication=False),
    'III_auto':  Policy(name='III_auto', mode='robot+manual', planner='milp', fabrication=True),
    'III_3D':    Policy(name='III_3D', mode='robot+manual', planner='milp', fabrication=True, designs=('3D-b0.10', '3D-b0.15')),
    'III_4D':    Policy(name='III_4D', mode='robot+manual', planner='milp', fabrication=True, designs=('4D-b0.20',)),
    'III_manual': Policy(name='III_manual', mode='manual', planner='milp', fabrication=True),
    'III_norobot': Policy(name='III_norobot', mode='robot+manual', planner='milp', fabrication=True, robot_available=False),
}

SENS_ON, SENS_OFF = Sensing(), Sensing(enabled=False)
H0 = Human(B=B_EVENT)
P0 = Plant()
# Storage-limited plant: pond overflows at the reference head, so inflow above q0 is lost unless
# capacity exceeds the baseline (demand > q0 part of the event; Prop. 4(c) counterpart).
P_HD = replace(P0, h_max=1.0)


def _e(id_, name, cls, theta, pol, sens=SENS_ON, human=H0, plant=P0, sets=('hold', 'train'),
       group='baseline', notes=''):
    return dict(id=id_, name=name, intended_class=cls, kind='event', theta=theta, policy=pol,
                sensing=sens, human=human, plant=plant, sets=sets, group=group, notes=notes)


EVENT_SCENARIOS = [
    _e('E01', 'R-I manual clearing, fixed rule', 'I', 'ref', 'I_manual', SENS_OFF),
    _e('E02', 'R-I robotic clearing, fixed rule', 'I', 'ref', 'I_robot', SENS_OFF),
    _e('E03', 'R-I manual + designed self-healing seal', 'I', 'ref', 'I_selfheal', SENS_OFF,
       notes='self-healing restores only; seal damage in 30% of D_hold events'),
    _e('E04', 'R-I robot + robotic seal repair', 'I', 'ref', 'I_robotseal', SENS_OFF),
    _e('E05', 'R-II sensing + MILP, robot+crew (r = rbar_ref)', 'II', 'ref', 'II_opt'),
    _e('E06', 'R-II sensing + MILP, robot only (r < rbar_ref)', 'II', 'ref', 'II_robot'),
    _e('E07', 'Engineer fallback override f = 1 (library qualified, unused)', 'III', 'aug', 'III_auto',
       human=replace(H0, f_override=True), group='human',
       notes='class III by capability; outcome equals Resilience-II'),
    _e('E08', 'Factorial: module only (theta_ref + K0)', 'III', 'aug', 'III_auto', group='factorial'),
    _e('E09', 'Ablation: module only, static 3D inserts only', 'III', 'aug', 'III_3D', group='ablation'),
    _e('E10', 'Ablation: module only, 4D insert only', 'III', 'aug', 'III_4D', group='ablation'),
    _e('E11', 'Factorial: improved clearing only (rbar up, cost down)', 'III', 'clear', 'II_opt', group='factorial',
       notes='capability change without augmentation'),
    _e('E12', 'Factorial: module + improved clearing', 'III', 'both', 'III_auto', group='factorial'),
    _e('E13', 'Ablation: crew clearing and crew installation', 'III', 'aug', 'III_manual', group='ablation'),
    _e('E14', 'Ablation: module, sensing off', 'III', 'aug', 'III_auto', SENS_OFF, group='ablation'),
    _e('E15', 'Stress: camera bias +0.15', 'III', 'aug', 'III_auto', replace(SENS_ON, bias=0.15), group='stress'),
    _e('E16', 'Stress: camera bias -0.15', 'III', 'aug', 'III_auto', replace(SENS_ON, bias=-0.15), group='stress'),
    _e('E17', 'Stress: print defects (phi_print = 0.40)', 'III', 'aug_lowphi', 'III_auto', group='stress'),
    _e('E18', 'Stress: engineer vetoes every design (a = 0)', 'III', 'aug', 'III_auto',
       human=replace(H0, p_veto=1.0), group='stress'),
    _e('E19', 'Stress: slow approval (tau_H = 4 h)', 'III', 'aug', 'III_auto', human=replace(H0, tau_H=4.0), group='stress'),
    _e('E20', 'Stress: binding downstream limit (Qsafe = 1.05)', 'III', 'aug', 'III_auto',
       plant=replace(P0, q_safe=1.05, h_max=1.05 ** 2), group='stress'),
    _e('E21', 'Stress: robot unavailable', 'III', 'aug', 'III_norobot', group='stress'),
    _e('E22', 'Stress: 4D actuation failures (phi_act = 0.30)', 'III', 'aug_lowact', 'III_4D', group='stress'),
    _e('E23', 'Human: low trust (xi = 0.1, extra checks)', 'III', 'aug', 'III_auto', human=replace(H0, trust=0.1), group='human'),
    _e('E24', 'Human: low risk tolerance (alpha = 0.01)', 'III', 'aug', 'III_auto', human=replace(H0, alpha=0.01), group='human'),
    _e('E25', 'Human: high risk tolerance (alpha = 0.20)', 'III', 'aug', 'III_auto', human=replace(H0, alpha=0.20), group='human'),
    _e('E26', 'Demand <= blocked capacity: R-II', 'II', 'ref', 'II_opt', sets=('lowdem',), group='demand'),
    _e('E27', 'Demand <= blocked capacity: module only', 'III', 'aug', 'III_auto', sets=('lowdem',), group='demand'),
    _e('E28', 'Demand <= blocked capacity: module + clearing', 'III', 'both', 'III_auto', sets=('lowdem',), group='demand'),
    _e('E29', 'Demand > q0, storage-limited (h_max = h0): R-II', 'II', 'ref', 'II_opt', plant=P_HD, sets=('hold',), group='demand'),
    _e('E30', 'Demand > q0, storage-limited: module only', 'III', 'aug', 'III_auto', plant=P_HD, sets=('hold',), group='demand'),
    _e('E31', 'Demand > q0, storage-limited: module + clearing', 'III', 'both', 'III_auto', plant=P_HD, sets=('hold',), group='demand'),
    _e('E32', 'Delayed main surge, storage-limited: R-II', 'II', 'ref', 'II_opt', plant=P_HD, sets=('late',), group='demand'),
    _e('E33', 'Delayed main surge, storage-limited: module only', 'III', 'aug', 'III_auto', plant=P_HD, sets=('late',), group='demand'),
    _e('E34', 'Delayed main surge, storage-limited: module + clearing', 'III', 'both', 'III_auto', plant=P_HD, sets=('late',), group='demand'),
]

HP = Human(B=B_PROG, C_learn=ELL)


def _p(id_, name, cls, human=HP, sensing=SENS_ON, policy='III_auto', group='programme', notes='', **kw):
    return dict(id=id_, name=name, intended_class=cls, kind='programme', human=human,
                sensing=sensing, policy=policy, group=group, notes=notes, kw=kw)


PROGRAMME_SCENARIOS = [
    _p('P01', 'R-II programme: prior (information-structure) learning, theta fixed', 'II',
       human=replace(HP, C_learn=0.0), policy='II_opt', learn=False, prior_learning=True),
    _p('P02', 'R-III programme, Hoeffding gate (Prop. 6), n = 3000 fresh D_hold draws per cycle', 'III',
       gate_method='hoeffding', n_gate=3000),
    _p('P03', 'R-III programme, bootstrap gate (level 1-delta/3), n = 300 per cycle', 'III',
       gate_method='bootstrap', n_gate=300),
    _p('P04', 'R-III programme without gate (accept all proposals)', 'III (ungated)', gate_on=False,
       notes='violates Definition (classes)(b); negative control'),
    _p('P05', 'R-III qualification only (ell = 0)', 'III', human=replace(HP, C_learn=0.0),
       gate_method='bootstrap', n_gate=300),
    _p('P06', 'Stress: no validated learning (proposals have no true effect)', 'III', truth='none',
       gate_method='bootstrap', n_gate=300),
    _p('P07', 'Stress: harmful proposals (p_bad = 1), gate on', 'III', truth='harmful',
       gate_method='bootstrap', n_gate=300),
    _p('P08', 'Stress: harmful proposals (p_bad = 1), gate off', 'III (ungated)', truth='harmful', gate_on=False),
    _p('P09', 'Stress: 4D closure defect develops in service after the first update accepted at k >= 3; operations on D_hold from k = 4', 'III',
       truth='latent', latent_at=3, gate_method='bootstrap', n_gate=300, ops_shift_at=4,
       notes='rollback monitor test'),
    _p('P10', 'Ablation: 3D-only library programme', 'III', gate_method='bootstrap', n_gate=300,
       allowed_kinds=('3D',), qualify_3d_only=True),
    _p('P12', 'R-III programme, Hoeffding gate (Prop. 6), n = 10000 fresh D_hold draws per cycle', 'III',
       gate_method='hoeffding', n_gate=10000, notes='run in the main process with a parallel gate'),
    _p('P11', 'Human: engineer withholds update approval (a_gate = 0)', 'III (attempted)',
       human=replace(HP, approve_theta=False), gate_method='bootstrap', n_gate=300),
]
