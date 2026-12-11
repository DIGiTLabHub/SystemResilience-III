# resilience_iii_sim: Resilience-III stormwater-inlet case study

Synthetic, deterministic, event-driven simulator of a bench-scale stormwater inlet operated as a collective human–infrastructure–automation system. It instantiates the formulation of the Resilience-III paper (Section 3, formulation in Sections 3.3–3.7) and produces the case-study results of Section 4 (Sections 4.5–4.7) and Supplementary Section S6. **All parameters and results are synthetic** (see `parameters.csv`). Dependencies: Python ≥ 3.10, numpy ≥ 2, scipy (HiGHS MILP), pandas, matplotlib, pytest.

## Layout

| Path | Content |
|---|---|
| `resilience_iii_sim/legacy.py` | Early toy model (v0.1), kept verbatim as the regression baseline; its reference output is `resilience_iii_sim/reference/resilience_iii_results.csv` |
| `resilience_iii_sim/params.py` | Plant, Design, Capability (production capacity θ, with r̄, Q_max, dominance check), CertifiedSet, Human y^H, Sensing ι, Policy |
| `resilience_iii_sim/disturbances.py` | D_prop (proposal set; code name `train`)/ops, D_hold, D_gate (fresh held-out draws), D_lowdem, D_late; common random numbers |
| `resilience_iii_sim/sensing.py` | Belief over blockage, belief entropy H^b (diagnostic, not used in the paper), exceedance-probability predictor |
| `resilience_iii_sim/planner.py` | Time-indexed MILP (scipy.optimize.milp) and exact enumeration for slack budgets |
| `resilience_iii_sim/engine.py` | Event-driven hybrid simulation with safety gates G1–G5 and resource accounting |
| `resilience_iii_sim/learning.py` | Synthetic proposal model, Proj_{Θ_cert}, evidence gate (Hoeffding bound of the gate guarantee, or bootstrap), retention check, re-certification and rollback |
| `resilience_iii_sim/frontier.py` | Frontier V_k(B; D) over the policy class with bootstrap intervals; clairvoyant approximation |
| `resilience_iii_sim/classify.py` | Resilience-I/II/III classification of realised scenarios (flags AUG, CAP, REC, ADAPT; ungated programmes are labelled `none (ungated control)`) |
| `resilience_iii_sim/scenarios.py` | Scenario matrix E01–E34 (event level) and P01–P12 (programmes); stage `joint` repeats P12 with δ/8 per decision and n = 20000 (joint confidence 0.95) |
| `resilience_iii_sim/run_all.py`, `run_case_study.py` (launcher in this folder) | Stages: legacy, events, programmes, frontiers, J, human, highdem, opgap, economics, joint |
| `tests/test_simulator.py` | 23 pytest tests: regression, invariants, planner, gate, rollback, classification |
| `figures/scripts/*.py` | One script per figure; each writes one vector PDF per panel to `figures/`. Panel titles are off by default (the paper states the panel content in the captions); set `RIII_TITLES=1` to draw them, and `RIII_FIG_OUT=<folder>` to change the output folder |

## Running

```bash
python -m pytest -q tests                 # 23 tests
python run_case_study.py legacy events programmes frontiers J human highdem opgap economics joint
cd figures/scripts && for f in fig_*.py; do python $f; done
```

Run each stage in its own process (as above, or one stage per call). In one session, a fork-based worker pool created after an earlier pool in the same process hung, so stages are separated. A full run takes about 25 min on 10 cores. The legacy regression reads its reference CSV from `resilience_iii_sim/reference/` or from `$RIII_REFERENCE_CSV`.

## Modelling conventions

* Q_{k,t} = min{1 − d + βz, Q̄_safe}; L, G, R̄ by the trapezoidal rule on Δτ = 0.05 h; S = 1 − overflow volume / inflow volume (volume still stored at T counts as served; paper Section 4.1); χ = 1 if the un-throttled discharge would exceed q_safe (the isolation valve keeps q_down ≤ q_safe in every case).
* T_rec (output `t_baseline`) is the first time Q ≥ 1 − ε_clear (ε_clear = 0.02), because belief-based clearing stops at a residual blockage below ε_clear; the paper does not use it.
* r̄(θ_ref) = 0.085 + 0.6 × 0.070 = 0.127 h⁻¹; K_ref = ∅ so Q_max(θ_ref) = 1.
* Cost C = Σ (resource × rate) + module and QA costs + ℓ; capital enters only the economics stage as the one-time investment I.
* The belief entropy H^b (bits) and H_cap = L are recorded as diagnostics; the paper does not use them.
* The MILP planner fixes the design and its installation slot; executed clearing follows the belief rule P(d > 0.02 | b) ≥ 0.2 (paper Section 4.2).
* From cycle k = 1 the learning allocation ℓ is charged to the event budget B, also in the frontier estimator (paper Sections 3.6 and 4.6).

## Note on proposition numbers in the working documents

`case_study_spec.md`, `case_study_methods.md`, `scenarios.md`, `scenarios.csv`, `results_summary.md`, some code comments and some description strings in `results/` were written against an earlier draft of the paper and cite its labels. They correspond to the named results of the paper and of Supplementary Section S2 as follows:

| Working documents | Paper | Supplementary Information |
|---|---|---|
| Prop. 3; Proposition (ceiling) | capacity-ceiling result (Section 3.7) | Proposition S3 |
| Prop. 4 (a), (c); Proposition (gain) | augmentation requirement (gain area; served demand) (Section 3.7) | Proposition S4 |
| Prop. 6; Proposition (gate); Definition (gate) | gate guarantee (Section 3.7); evidence gate, Eq. (13) (Section 3.5) | Proposition S5; Definition S5 |
| Prop. 7; Proposition (safety) | safety and rollback (Section 3.7) | Proposition S6 |
| Prop. 8; Proposition (amortise) | cost comparison and amortization, Eq. (16) (Section 3.7) | Proposition S7 |
| Assumption 1 | baseline cap, Eq. (14) | Assumption S1 |
| Assumption 2 (i)–(iii); Assumption (fallback) | certified fallback, retention, closure: conditions (i)–(iii) (Section 3.7) | Assumption S2 |
| Definition (classes) | formal definition of the levels (Section 3.6) | Definition S6 |

The data files are left unchanged so that they match the results reported in the paper.
