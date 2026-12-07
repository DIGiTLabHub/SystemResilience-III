# resilience_iii_sim: Resilience-III stormwater-inlet case study

Synthetic, deterministic, event-driven simulator of a bench-scale stormwater inlet operated as a collective human–infrastructure–automation system. It instantiates the formulation of the Resilience-III paper (Section 4) and produces the case-study results of Section 5 and Supplementary Section S6. **All parameters and results are synthetic** (see `parameters.csv`). Dependencies: Python ≥ 3.10, numpy ≥ 2, scipy (HiGHS MILP), pandas, matplotlib, pytest.

## Layout

| Path | Content |
|---|---|
| `resilience_iii_sim/legacy.py` | Early toy model (v0.1), kept verbatim as the regression baseline; its reference output is `resilience_iii_sim/reference/resilience_iii_results.csv` |
| `resilience_iii_sim/params.py` | Plant, Design, Capability θ (with r̄, Q_max, dominance check), CertifiedSet, Human y^H, Sensing ι, Policy |
| `resilience_iii_sim/disturbances.py` | D_train/ops, D_hold, D_gate (fresh held-out draws), D_lowdem, D_late; common random numbers |
| `resilience_iii_sim/sensing.py` | Belief over blockage, belief entropy H^b (provisional), exceedance-probability predictor |
| `resilience_iii_sim/planner.py` | Time-indexed MILP (scipy.optimize.milp) and exact enumeration for slack budgets |
| `resilience_iii_sim/engine.py` | Event-driven hybrid simulation with safety gates G1–G5 and resource accounting |
| `resilience_iii_sim/learning.py` | Synthetic proposal model, Proj_{Θ_cert}, evidence gate (Hoeffding bound of the gate guarantee, or bootstrap), retention check, re-certification and rollback |
| `resilience_iii_sim/frontier.py` | Frontier V_k(B; D) over the policy class with bootstrap intervals; clairvoyant approximation |
| `resilience_iii_sim/classify.py` | Formal Resilience-I/II/III classification of realised scenarios |
| `resilience_iii_sim/scenarios.py` | Scenario matrix E01–E34 (event level) and P01–P12 (programmes) |
| `resilience_iii_sim/run_all.py`, `run_case_study.py` (launcher in this folder) | Stages: legacy, events, programmes, frontiers, J, human, highdem, economics |
| `tests/test_simulator.py` | 23 pytest tests: regression, invariants, planner, gate, rollback, classification |
| `figures/scripts/*.py` | One script per figure; each writes one vector PDF per panel to `figures/`. Panel titles are off by default (the paper states the panel content in the captions); set `RIII_TITLES=1` to draw them, and `RIII_FIG_OUT=<folder>` to change the output folder |

## Running

```bash
python -m pytest -q tests                 # 23 tests
python run_case_study.py legacy events programmes frontiers J human highdem economics
cd figures/scripts && for f in fig_*.py; do python $f; done
```

Run each stage in its own process (as above, or one stage per call). In one session, a fork-based worker pool created after an earlier pool in the same process hung, so stages are separated. A full run takes about 25 min on 10 cores. The legacy regression reads its reference CSV from `resilience_iii_sim/reference/` or from `$RIII_REFERENCE_CSV`.

## Modelling conventions

* Q_{k,t} = min{1 − d + βz, Q̄_safe}; L, G, R̄ by the trapezoidal rule on Δt = 0.05 h; S = served volume / inflow volume; χ = 1 if the un-throttled discharge would exceed q_safe (the isolation valve keeps q_down ≤ q_safe in every case).
* T_rec is the first time Q ≥ 1 − ε_clear (ε_clear = 0.02), because belief-based clearing stops at a residual blockage below ε_clear.
* r̄(θ_ref) = 0.085 + 0.6 × 0.070 = 0.127 h⁻¹; K_ref = ∅ so Q_max(θ_ref) = 1.
* Cost C = Σ (resource × rate) + module and QA costs + ℓ; capital enters only the economics stage as the one-time investment I.
* Entropy measures H^b (belief entropy, bits) and H_cap = L are provisional placeholders for the Entropy track.

## Note on proposition numbers in the working documents

`case_study_spec.md`, `scenarios.md`, `scenarios.csv`, `parameters.csv`, `tests/test_simulator.py` and some description strings in `results/` were written against an earlier draft of the paper and cite its proposition numbers. They correspond to the named results of the paper and of Supplementary Section S2 as follows:

| Working documents | Paper (Section 4.5) | Supplementary Information |
|---|---|---|
| Prop. 3 | capacity-ceiling result | Proposition S3 |
| Prop. 4 (a), (c) | augmentation requirement (gain area; served demand) | Proposition S4 |
| Prop. 6 | gate guarantee | Proposition S5 |
| Prop. 8 | cost comparison and amortization | Proposition S7 |

The data files are left unchanged so that they match the results reported in the paper.
