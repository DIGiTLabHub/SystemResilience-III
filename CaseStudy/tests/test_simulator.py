"""Regression, invariant and classification tests for resilience_iii_sim (synthetic model)."""
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from resilience_iii_sim import legacy  # noqa: E402
from resilience_iii_sim.params import (Plant, Human, Sensing, Policy, THETA_REF, THETA_AUG,  # noqa: E402
                                       THETA_CLEAR, THETA_BOTH, CertifiedSet)
from resilience_iii_sim.engine import run_event  # noqa: E402
from resilience_iii_sim.disturbances import sample, sample_set  # noqa: E402
from resilience_iii_sim.planner import plan_milp, plan_enum, DesignOption, DELTA  # noqa: E402
from resilience_iii_sim.learning import gate, project, run_program  # noqa: E402
from resilience_iii_sim.classify import classify_event_rows, classify_program  # noqa: E402
from resilience_iii_sim.batch import evaluate  # noqa: E402

P = Plant()
III = Policy(mode='robot+manual', planner='milp', fabrication=True)
II = Policy(mode='robot+manual', planner='milp', fabrication=False)
I_ = Policy(mode='manual', planner='fixed', fabrication=False)


# ---------------------------------------------------------------- regression
def test_legacy_reproduces_preliminaries_csv():
    ref = pd.read_csv(legacy.reference_csv_path())
    new = pd.DataFrame(legacy.legacy_results())
    assert list(new['scenario']) == list(ref['scenario'])
    num = [c for c in legacy.HEADERS if c != 'scenario']
    assert np.abs(new[num].to_numpy() - ref[num].to_numpy()).max() < 1e-6


def test_legacy_key_values():
    r = {x['scenario']: x for x in legacy.legacy_results()}
    assert r['Resilience-II: adaptive scheduling']['total_cost_units'] == pytest.approx(45.882352941, abs=1e-6)
    assert r['Resilience-III: production cycle 1']['total_cost_units'] == pytest.approx(54.0, abs=1e-9)


def test_determinism_given_seed():
    a = run_event(THETA_AUG, Human(B=140), Sensing(), III, P, sample('hold', 3))
    b = run_event(THETA_AUG, Human(B=140), Sensing(), III, P, sample('hold', 3))
    for k in ['Rbar', 'L', 'G', 'C', 'S', 'design']:
        assert a[k] == b[k]


# ---------------------------------------------------------------- invariants
@pytest.fixture(scope='module')
def runs():
    out = []
    for s in ['train', 'hold', 'lowdem']:
        for w in sample_set(s, 25):
            for th, pol, sens, hum in [(THETA_REF, I_, Sensing(enabled=False), Human(B=140)),
                                       (THETA_REF, II, Sensing(), Human(B=140)),
                                       (THETA_AUG, III, Sensing(), Human(B=140)),
                                       (THETA_BOTH, III, Sensing(bias=0.15), Human(B=100, alpha=0.2)),
                                       (THETA_AUG, III, Sensing(), Human(B=140, p_veto=1.0)),
                                       (THETA_AUG, III, Sensing(), Human(B=140, f_override=True))]:
                r = run_event(th, hum, sens, pol, P, w, trace=True)
                r['theta'] = th; r['human'] = hum
                out.append(r)
    return out


def test_no_actuation_without_approval(runs):
    for r in runs:
        ev = [e[1] for e in r['log']]
        if {'actuate', 'install_start', 'print_start'} & set(ev):
            assert 'approve' in ev
            t_appr = [e[0] for e in r['log'] if e[1] == 'approve'][0]
            for e in r['log']:
                if e[1] in ('print_start', 'install_start', 'actuate'):
                    assert e[0] >= t_appr - 1e-9


def test_veto_and_override_block_fabrication(runs):
    for r in runs:
        if r['human'].p_veto >= 1.0 or r['human'].f_override:
            assert not r['actuated'] and r['G'] == 0.0 and r['module_cost'] == 0.0


def test_downstream_cap_and_capacity_cap(runs):
    for r in runs:
        assert r['max_qdown'] <= P.q_safe + 1e-9
        assert np.all(r['trace']['Q'] <= P.q_safe + 1e-12)


def test_qa_gate_precedes_installation(runs):
    for r in runs:
        ev = [e[1] for e in r['log']]
        if 'install_start' in ev:
            assert ev.index('qa_pass') < ev.index('install_start')


def test_inventory_and_resources_nonnegative(runs):
    for r in runs:
        for k in ['operator_h', 'crew_h', 'robot_h', 'printer_h', 'energy_kWh', 'material_kg',
                  'module_cost', 'qa_cost']:
            assert r[k] >= 0
        assert np.all(r['trace']['h'] >= -1e-12)
        assert np.all((r['trace']['d'] >= 0) & (r['trace']['d'] <= 1))


def test_budget_respected(runs):
    for r in runs:
        assert r['C'] <= 1.2 * r['B'] + 1e-6     # declared a-priori cost range Cbar = 1.2 B


def test_reference_capability_never_exceeds_baseline(runs):
    """Augmentation requirement (Proposition S4(a)): with theta_ref (empty library) G = 0 and Rbar <= 1."""
    for r in runs:
        if not r['theta'].library:
            assert r['G'] == 0.0 and r['Rbar'] <= 1.0 + 1e-12 and r['peak_Q'] <= 1.0 + 1e-12


def test_metric_identity(runs):
    for r in runs:
        assert r['Rbar'] == pytest.approx(1 - r['L'] / P.T + r['G'] / P.T, abs=1e-9)


def test_low_demand_no_served_gain_from_augmentation():
    """Proposition S4(c) analogue: demand below blocked capacity -> S = 1 with or without the module."""
    for w in sample_set('lowdem', 20):
        a = run_event(THETA_REF, Human(B=140), Sensing(), II, P, w)
        b = run_event(THETA_AUG, Human(B=140), Sensing(), III, P, w)
        assert a['S'] == pytest.approx(1.0, abs=1e-9) and b['S'] == pytest.approx(1.0, abs=1e-9)


# ---------------------------------------------------------------- planner
def test_milp_matches_enumeration_when_budget_slack():
    rng = np.random.default_rng(1)
    for _ in range(4):
        opts = (DesignOption('3D', 0.15, '3D', 0.0, round(rng.uniform(3, 7) / DELTA) * DELTA, 3, 30.0),
                DesignOption('4D', 0.20, '4D', 1.3, round(rng.uniform(4, 8) / DELTA) * DELTA, 3, 40.0))
        d = rng.uniform(0.4, 0.7)
        pm = plan_milp(0.75, 16, d, 0.085, 0.042, 6, 7, 1.3, 1e4, opts)
        pe = plan_enum(0.75, 16, d, 0.085, 0.042, 6, 7, 1.3, 1e4, opts)
        assert pm.objective == pytest.approx(pe.objective, abs=1e-6)


def test_milp_not_worse_than_enumeration_when_budget_binds():
    opts = (DesignOption('3D', 0.15, '3D', 0.0, 3.0, 3, 30.0),)
    pm = plan_milp(0.75, 16, 0.6, 0.085, 0.042, 6, 7, 1.3, 50.0, opts)
    pe = plan_enum(0.75, 16, 0.6, 0.085, 0.042, 6, 7, 1.3, 50.0, opts)
    assert pm.objective >= pe.objective - 1e-6


# ---------------------------------------------------------------- gate, projection, rollback
def test_projection_into_certified_set():
    th = project(replace(THETA_AUG, r_robot=0.4, tau_print=0.1, phi_print=1.2))
    c = CertifiedSet()
    assert th.r_robot == c.r_robot_max and th.tau_print == c.tau_print_min and th.phi_print == c.phi_max


def test_gate_rejects_no_improvement_and_keeps_theta():
    hum = Human(B=140, C_learn=8)
    g = gate(THETA_AUG, replace(THETA_AUG, version=2), hum, Sensing(), III, P, n_gate=60, method='bootstrap')
    assert g['v'] == 0
    cyc, ths = run_program(hum, Sensing(), III, P, K=2, truth='none', gate_method='bootstrap',
                           n_gate=60, theta0=THETA_AUG)
    for k in range(len(cyc)):
        if cyc['gate_v'].iloc[k] == 0 and k + 1 < len(ths):
            assert ths[k + 1].key() == ths[k].key()


def test_gate_rejects_non_dominating_candidate():
    cand = replace(THETA_AUG, r_robot=0.13, phi_print=0.5, version=2)
    g = gate(THETA_AUG, cand, Human(B=140, C_learn=8), Sensing(), III, P, n_gate=40, method='bootstrap')
    assert g['v_dom'] == 0 and g['v'] == 0


def test_engineer_cannot_force_acceptance_and_veto_blocks():
    g = gate(THETA_REF, THETA_BOTH, Human(B=140, approve_theta=False), Sensing(), III, P, n_gate=40,
             method='bootstrap')
    assert g['a_gate'] == 0 and g['v'] == 0


def test_hoeffding_radius_and_lcb():
    g = gate(THETA_REF, THETA_AUG, Human(B=140), Sensing(), III, P, n_gate=50, method='hoeffding')
    assert g['eps_n'] == pytest.approx(np.sqrt(np.log(3 / 0.05) / 100), rel=1e-12)
    assert g['LCB_D'] == pytest.approx(g['D_hat'] - 2 * 1.3 * g['eps_n'], abs=1e-12)
    assert g['v_stat'] == int(g['LCB_D'] > 0.005 and g['UCB_C'] <= 140 and g['UCB_chi'] <= 0.05)


def test_rollback_reverts_to_earlier_version():
    hum = Human(B=140, C_learn=8)
    cyc, ths = run_program(hum, Sensing(), III, P, K=6, truth='latent', latent_at=1,
                           gate_method='bootstrap', n_gate=40,
                           ops_schedule=lambda k: 'hold' if k >= 2 else 'ops')
    for k in np.where(cyc['rollback'].to_numpy() == 1)[0]:
        if k + 1 < len(ths):
            assert ths[k + 1].version < cyc['version'].iloc[k]


# ---------------------------------------------------------------- classification
def test_classification_I_II_never_change_theta():
    cyc, ths = run_program(Human(B=140), Sensing(), II, P, K=3, learn=False, prior_learning=True)
    assert all(t.key() == THETA_REF.key() for t in ths)
    cl = classify_program(cyc, adaptive=True)
    assert cl['realised_level'] == 'II' and cl['REC'] == 0 and cl['AUG'] == 0
    df = evaluate(THETA_REF, Human(B=140), Sensing(enabled=False), I_, P, 'hold', 20)
    assert classify_event_rows(df, False, THETA_REF, THETA_REF)['realised_level'] == 'I'


def test_classification_III_by_augmentation_and_capability():
    df = evaluate(THETA_AUG, Human(B=140), Sensing(), III, P, 'train', 30)
    assert classify_event_rows(df, True, THETA_AUG, THETA_REF)['realised_level'] == 'III'
    df2 = evaluate(THETA_CLEAR, Human(B=140), Sensing(), II, P, 'train', 10)
    c2 = classify_event_rows(df2, True, THETA_CLEAR, THETA_REF)
    assert c2['realised_level'] == 'III' and c2['AUG'] == 0 and c2['CAP'] == 1


def test_dominance_order_and_qmax():
    assert THETA_BOTH.dominates(THETA_AUG) and THETA_BOTH.dominates(THETA_CLEAR)
    assert THETA_AUG.dominates(THETA_REF) and not THETA_REF.dominates(THETA_AUG)
    assert THETA_REF.Q_max() == 1.0 and THETA_AUG.Q_max() == pytest.approx(1.2)
    assert THETA_REF.r_bar() == pytest.approx(0.085 + 0.6 * 0.070)
