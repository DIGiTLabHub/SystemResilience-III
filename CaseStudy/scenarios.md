# Scenario matrix of resilience levels

Companion to `case_study_spec.md`; machine-readable version in `scenarios.csv`. All values are synthetic. The intended class follows the level definitions of paper Section 3.6 (Definition S6). The realised class is computed from simulation output by `classify.py`:

* **AUG** (augmentation realised): at least one event in which a QA-passed, approved insert was triggered under the chance constraint and G_k > 0.
* **CAP** (production-capacity change): θ strictly dominates θ_ref (θ_ref ≺ θ). Such a θ must have been admitted by the gate.
* **REC** (recursion, programmes only): an update accepted at some cycle k ≥ 1, so that θ_k ≺ θ_{k+1}. Qualification of K_0 accepted at k = 0 (θ_ref ≺ θ_1) is augmentation, not recursion.
* **ADAPT**: belief-based sensing, optimised scheduling or prior learning with θ fixed.

Realised level = III if AUG, CAP or REC holds; II if not III and ADAPT holds; I otherwise. Resilience-I and Resilience-II therefore never change θ and, with K_ref = ∅, never reach Q > 1.

## Event-level scenarios (fixed θ; evaluated on D_hold and D_train, n = 200 each)

| ID | Scenario | θ | Policy | Intended class | Purpose |
|---|---|---|---|---|---|
| E01 | Manual clearing, fixed rule, no sensing | θ_ref | manual, fixed | I | Conventional restoration |
| E02 | Robot clearing, fixed rule | θ_ref | robot, fixed | I | Robot use without adaptation is still I |
| E03 | Manual + designed self-healing seal | θ_ref | manual, fixed | I | Self-healing that restores only (user decision 5) |
| E04 | Robot + robotic seal repair | θ_ref | robot, fixed | I | Robotic repair that restores only |
| E05 | Sensing + belief + MILP, robot + crew (r = r̄_ref) | θ_ref | robot+crew, MILP | II | Best operation within θ_ref |
| E06 | Sensing + MILP, robot only (r < r̄_ref) | θ_ref | robot, MILP | II | Realised rate below r̄ is a policy choice |
| E07 | Library qualified, engineer override f = 1 | θ_mod | fallback | III by CAP | Capability present but unused: outcome equals II |
| E08 | Module only (θ_ref + K_0) | θ_mod | auto design | III | Factorial: augmentation without faster clearing |
| E09 | Module only, static 3D inserts | θ_mod | 3D only | III | 3D vs 4D ablation |
| E10 | Module only, 4D insert | θ_mod | 4D only | III | 3D vs 4D ablation |
| E11 | Improved clearing only (r_robot 0.120, c_robot 5.2) | θ_clr | MILP, no module | III by CAP | Factorial: capability change without augmentation |
| E12 | Module + improved clearing | θ_both | auto design | III | Factorial: both (corresponds to legacy III cycle 1) |
| E13 | Crew clearing and crew installation | θ_mod | manual + fabrication | III | Robot vs manual ablation |
| E14 | Sensing off | θ_mod | auto, no belief | III | Sensing ablation |
| E15/E16 | Camera bias +0.15 / −0.15 | θ_mod | auto | III | Sensor bias stress |
| E17 | Print defects (φ_print = 0.40) | θ_mod (low φ) | auto | III | Failed print stress |
| E18 | Engineer vetoes every design | θ_mod | auto | III → realised by CAP only | Human veto stress |
| E19 | Slow approval (τ^H = 4 h) | θ_mod | auto | III | Approval latency stress |
| E20 | Binding downstream limit Q̄_safe = 1.05 | θ_mod | auto | III | Downstream limit binding |
| E21 | Robot unavailable | θ_mod | crew only | III | Robot unavailability stress |
| E22 | 4D actuation failures (φ_act = 0.30) | θ_mod (low φ_act) | 4D only | III | Actuator failure stress |
| E23 | Low trust (ξ = 0.1) | θ_mod | auto | III | Human trust |
| E24/E25 | α = 0.01 / 0.20 | θ_mod | auto | III | Risk tolerance |
| E26 | Demand ≤ blocked capacity, R-II | θ_ref | MILP | II | Prop. 4(c) |
| E27 | Demand ≤ blocked capacity, module only | θ_mod | auto | III | Prop. 4(c): G > 0 but no served-demand gain |
| E28 | Demand ≤ blocked capacity, module + clearing | θ_both | auto | III | Prop. 4(c) |
| E29–E31 | Storage-limited plant (h_max = h_0, inflow above q_0 overflows), D_hold: R-II / module only / module + clearing | θ_ref / θ_mod / θ_both | as E26–E28 | II / III / III | Demand > q_0 with compound inflow; first peak precedes installation |
| E32–E34 | Storage-limited plant, D_late (main surge 5–8 h after a moderate first peak) | θ_ref / θ_mod / θ_both | as E26–E28 | II / III / III | Demand > q_0 after the module is ready: the case in which G > 0 has served-demand value |

Event scenarios E26–E34 are evaluated on one set each (n = 200).

## Programme-level scenarios (cycles k = 0…8, θ_0 = θ_ref, B = 140, ℓ = 8 unless stated; 3 replicates)

| ID | Scenario | Gate | Intended class | Purpose |
|---|---|---|---|---|
| P01 | Prior (information-structure) learning, θ fixed | none (no θ update) | II | Resilience-II across cycles: Prop. 3 ceiling |
| P02 | Hoeffding gate, n = 3000 fresh D_hold draws per cycle | Prop. 6 | III | Exact Prop. 6 gate at a moderate n |
| P12 | Hoeffding gate, n = 10000 per cycle (1 replicate) | Prop. 6 | III | Exact Prop. 6 gate at large n |
| P03 | Bootstrap gate, level 1 − δ/3 per factor, n = 300 | bootstrap | III | Bench-feasible sample size |
| P04 | No gate (accept all) | off | none (ungated control) | Negative control: violates Def. (classes)(b) |
| P05 | Qualification only (ℓ = 0) | bootstrap | III (augmentation, no recursion) | Separates augmentation from recursion |
| P06 | Proposals without true effect | bootstrap | III (augmentation only expected) | No validated learning |
| P07 | Harmful proposals, gate on | bootstrap | III | Gate rejects regressions |
| P08 | Harmful proposals, gate off | off | none (ungated control) | Regression without the gate |
| P09 | Defect develops in service after an accepted update (k ≥ 3); operation on D_hold from k = 4 | bootstrap + rollback monitor | III | Rollback |
| P10 | 3D-only library programme | bootstrap | III | 3D vs 4D at programme level |
| P11 | Engineer withholds update approval (a^gate = 0) | bootstrap | III attempted → realised II | Human gate approval |

Qualification of K_0 is proposed at k = 0 and retried, combined with the funded learning proposal, until accepted. P02 (Hoeffding, n = 3000) rejected every candidate and is therefore realised as Resilience-II.

Held-out sets: frontiers and J_k use D_hold (n = 100 and 200, seed 2026, indices 0–199). The gate uses fresh D_hold draws from a disjoint index block per cycle (set `gate`, offset 100000 + 20000k). Learning proposals are a synthetic function of the funded trials and do not use D_hold.
