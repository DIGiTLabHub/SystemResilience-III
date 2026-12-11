# Case-study specification: human–infrastructure–robotic stormwater-inlet testbed

Version 1.0, 23 November 2026 (specification written before the paper; the current description is in paper Sections 4.1–4.4 and Supplementary Section S6.1, and old labels are mapped in `README.md`). **All parameter values are assumed and synthetic** (see `parameters.csv`). The specification describes a bench-scale laboratory testbed and its simulator `resilience_iii_sim`. It does not describe a field installation.

## 1. Purpose and test questions

The case study tests the formal distinction between the three resilience classes on one physical plant:

1. Resilience-I and Resilience-II leave the attainable set A(θ_ref; w) unchanged. Under θ_ref, G_k = 0 and R̄_k ≤ 1 in every event (Prop. 4(a)), and the frontier V_k(B; D_hold) is constant in k (Prop. 3).
2. Resilience-III changes θ through gated updates. Augmentation raises Q_max(θ) above 1. Recursion improves the production capability across cycles. The test is a held-out frontier shift with certified lower bounds (Prop. 6).
3. The Preliminaries toy confounds faster clearing with augmentation. Factorial ablations (module only, improved clearing only, both) separate the two.
4. Augmentation has served-demand value only when demand exceeds the blocked capacity or storage backs up (Prop. 4(c)).
5. Human decision variables (approval, risk tolerance, budget and its allocation, design selection, trust and override, approval latency) bound what the system can achieve.

## 2. Physical plant (bench scale)

| Element | Model in the simulator | Symbol |
|---|---|---|
| Inlet opening | Normalised capacity 1 − d at reference head h_0 | d ∈ [0,1] |
| Debris blockage | d_0 ~ D; clearability multiplier m scales realised clearing | d_0, m |
| Seal damage (D_hold only) | Additional blocked fraction d_seal in 30 % of held-out events | d_seal |
| Bypass insert | Added aperture β z, z ∈ [0,1]; 3D insert z = 1 on trigger; 4D insert z = 1 − exp(−(t − t_trig)/τ_4D) | β, z |
| 4D programmed closure | Stimulus-responsive aperture closes linearly between h_c1 and h_c2 so that discharge stays below q_safe; fails with probability 1 − φ_reg | h_c1, h_c2, φ_reg |
| Upstream storage | A_p dh/dt = q_in − q_out; overflow above h_max is unserved volume | h, A_p, h_max |
| Orifice outflow | q_out = (1 − d + β z_eff) √h (normalised by q_0) | q_out |
| Downstream limit | Isolation valve caps q_down ≤ q_safe = 1.30 q_0 (gate G4) | Q̄_safe |
| Demand | Inflow hydrograph q_in(t) (one peak in D_prop, two peaks in D_hold, no peak in D_lowdem) | q^dem |

Certified capacity: Q_{k,t} = min{1 − d + β z, Q̄_safe}. Served demand: S_k = 1 − V_overflow / ∫ q_in dt (volume-weighted, Eq. (served)). Recovery time T^rec is the first time Q ≥ 1 − ε_clear (ε_clear = 0.02), because belief-based clearing stops at a residual blockage below ε_clear. The violation indicator χ_k = 1 if the un-throttled discharge would exceed q_safe at any time, that is, if gate G4 had to act.

## 3. Actors

| Actor | Role | Resources and timing |
|---|---|---|
| Operator/engineer (human) | Approves or vetoes fabrication, installation and triggering; sets α, B, the allocation ℓ, design override κ and fallback f; performs QA; approves capability updates a^gate_k | Approval latency lognormal with mean τ^H (1.5 − ξ), ξ = trust; review labour 0.25 (1.5 − ξ) h; extra check 0.5 h if ξ < 0.3 |
| Robot (mobile manipulator) | Inspection (0.25 h), debris clearing at rate r_robot m, insert installation (τ_install), seal repair | Occupancy-exclusive: one task at a time |
| Crew (manual) | Clearing at rate r_manual m (efficiency 0.6 when the robot clears concurrently); installation when the robot is unavailable (2 τ_install) | |
| Additive fabrication station | Prints the selected insert (lognormal duration, mean τ_print × design factor) | One part at a time; up to three reprints after QA failure |
| AI planner / digital twin | Belief update, short-horizon hydraulic prediction, chance-constrained design filter, MILP schedule | Latency τ_plan; cannot issue approvals |

## 4. Production-capacity state θ and reference production capacity

θ = (r̄, τ, c^rate, φ, K, β) with components in `params.Capability`:

* r̄ (maximum clearing productivity) = r_robot + 0.6 r_manual at nominal debris. **r̄(θ_ref) = 0.085 + 0.6 × 0.070 = 0.127 blocked fraction per hour.** The realised rate r_k ≤ r̄ is a policy choice (manual only 0.070, robot only 0.085, both 0.127).
* τ = (τ_plan 0.25 h, τ_print 3.0 h, τ_qa 0.5 h, τ_install 0.75 h).
* c^rate = (robot 6.0, crew 7.0, operator 4.0, printer 1.0 per hour; QA 0.5 per part).
* φ = (φ_print 0.85, φ_act 0.92, φ_reg 0.95).
* K = qualified design library; **K_ref = ∅**, so Q_max(θ_ref) = 1 (Assumption 1).
* β = max_{j ∈ K} β_j, bounded by the certified limit 0.30 = Q̄_safe − 1.

Camera noise σ_cam = 0.08 belongs to the information structure ι, not to θ.

Factorial capabilities (synthetic):

| Label | Library K | r_robot | c_robot | Q_max | r̄ |
|---|---|---|---|---|---|
| θ_ref | ∅ | 0.085 | 6.0 | 1.00 | 0.127 |
| θ_mod (module only) | K_0 = {3D-β0.10, 3D-β0.15, 4D-β0.20} | 0.085 | 6.0 | 1.20 | 0.127 |
| θ_clr (improved clearing only) | ∅ | 0.120 | 5.2 | 1.00 | 0.162 |
| θ_both | K_0 | 0.120 | 5.2 | 1.20 | 0.162 |

Design catalogue (qualification after cumulative bench trials): 4D-β0.25 after 8 trials, 3D-β0.25 after 12, 4D-β0.30 after 16.

## 5. Human decision vector y^H = (a, α, B, κ, f)

| Variable | Range in study | Mechanism in the simulator |
|---|---|---|
| a (approval/veto of fabricate, install, trigger) | p_veto ∈ {0, 0.25, 0.5, 0.75, 1} | G1: no print, install or trigger before approval |
| a^gate_k (approval of a capability update) | {0, 1} | v_k = v^stat_k a^gate_k v^dom_k; approval can only reduce acceptance |
| α (risk tolerance) | 0.005 – 0.40 | Chance constraint P(q_down > q_safe | b) ≤ α at design selection and before triggering (G3); also the χ bound of the evidence gate |
| B (per-event budget) | 40 – 160 cost units | G5: no task starts if committed cost would exceed B − ℓ |
| ℓ (learning allocation, part of B) | 0, 4, 8, 16 per event | Funds ⌊ℓ/2⌋ bench trials per cycle |
| κ (design selection/override) | AI choice, forced design, or none | Restricts candidate designs |
| f (fallback override) | {0, 1} | Forces the fallback policy (no fabrication) |
| ξ (trust) and τ^H (approval latency) | ξ ∈ [0.1, 0.9]; τ^H ∈ [0.25, 6] h | Shape the timing and labour of a |

## 6. Embodied intelligence modules (sense → compute/predict → act)

**Sense.** Camera estimate o = d + bias + σ_cam ε every 0.5 h; inflow forecast with lognormal peak error (σ = 0.10) and peak-time error (0.3 h). Without sensing, a fixed manual estimate (σ = 0.12) at inspection and one patrol at t = 8 h.

**Compute/predict.** Discrete belief b over d (101 bins), Bayes update with Gaussian likelihood and a prediction step that shifts mass by commanded clearing (process-noise s.d. 0.5 × shift + 0.01). Clearing continues while P(d > ε_clear | b) ≥ 0.2. Belief entropy H^b (bits) is recorded as a provisional entropy measure. Short-horizon prediction of P(q_down > q_safe | b) uses 200 fixed draws of (d_0, q_peak) and the quasi-steady pond relation q_un = min{q_peak, Q_open √h_max}.

**Plan.** (i) Chance-constrained design filter. (ii) Time-indexed MILP (Δ = 0.25 h slots; `scipy.optimize.milp`, HiGHS) that maximises Σ_s Q_s Δ over clearing allocations x^r_s, x^m_s ∈ [0,1], design/slot binaries y_{js}, residual blockage d_s and capacity Q_s, subject to the clearing dynamics, the activation profile of each design, installer occupancy, at most one insert, Q_s ≤ Q̄_safe and the remaining budget. When the budget is slack, an exhaustive (design, slot) enumeration with greedy clearing gives the same optimum and is used for speed (verified in the tests).

**Act.** Event-driven task execution with lognormal durations, QA pass/fail (φ_print × design factor), up to three reprints, robot installation, trigger after G3, 4D actuation success φ_act (fail-safe closed on failure).

## 7. Safety gates

G1 no fabrication, installation or actuation without approval; G2 QA on every printed part; G3 safe-to-trigger chance constraint; G4 isolation valve enforcing q_down ≤ q_safe (activation recorded as χ = 1); G5 budget. The fallback policy (clearing only) is always available (Assumption 2(i)).

## 8. Optimisation routines

| Level | Routine | Implementation |
|---|---|---|
| Event | Chance-constrained design selection | `engine.run_event` + `sensing.exceedance_probability` |
| Event | Task scheduling and resource allocation | `planner.plan_milp` (MILP) / `planner.plan_enum` |
| Cycle | Evidence-gated capability update with projection, retention check and rollback | `learning.run_program`, `learning.gate`, `learning.project` |
| Cycle | Frontier V_k(B; D_hold) over the policy class {manual, robot, robot+crew} × {no fabrication, fabrication} | `frontier.frontier` |
| Cycle | Clairvoyant approximation V̄ (oracle information, per-w policy choice) | `frontier.clairvoyant` |
| Programme | C_II(ρ̂) and break-even K* (Prop. 8) | `run_all.stage_economics` |

**Evidence gate (Prop. 6).** Paired trials of incumbent and candidate on n fresh draws from D_hold (a new block each cycle, disjoint from the frontier sample). D_i = R̄' − R̄ ∈ [−D̄, D̄] with D̄ = 1.30; C_i ∈ [0, C̄] with C̄ = 1.2 B; χ_i ∈ {0,1}; ε_n = √(ln(3/δ)/(2n)), δ = 0.05, ε_min = 0:

v^stat = 1{D̂ − 2D̄ε_n > ε_min} · 1{Ĉ + C̄ε_n ≤ B} · 1{χ̂ + ε_n ≤ α}, with declared minimum improvement ε_min = 0.005.

A bootstrap version (percentile bounds at level 1 − δ/3 per factor) is also run, as permitted by the remark after the gate definition. The retention check v^dom requires the candidate to dominate the incumbent componentwise (retention, condition (ii) of paper Section 3.7). The rollback monitor reverts to the previous certified version if χ = 1 in two of the last three events or R̄ falls below the gate's predicted 5th percentile twice in a row. In addition, every gate re-certifies the deployed production capacity: if the upper bound on the incumbent's own violation rate on the fresh draws exceeds α, the candidate is rejected and θ rolls back.

**Closure of the policy class.** Adding designs to K or raising productivities leaves every incumbent policy available. The class is therefore closed under the dominance maps used here, and causal-frontier monotonicity in θ is expected up to Monte Carlo error.

## 9. Disturbance distributions

| Set | d_0 | m | Seal damage | Inflow | Use |
|---|---|---|---|---|---|
| D_prop / D_ops | U(0.40, 0.70) | U(0.85, 1.10) | none | base U(0.35, 0.50), one peak U(0.90, 1.35) at t ∈ [2, 6] h | Operations, proposal |
| D_hold | U(0.50, 0.85) | U(0.60, 0.95) | 30 %: U(0.05, 0.15) | base U(0.35, 0.55), two peaks U(1.00, 1.50) and U(0.80, 1.30), gap 3–6 h | Frontier, J_k |
| D_gate | as D_hold | | | | Fresh draws for the gate (offset 100000 + 10000k) |
| D_lowdem | as D_prop | | none | base U(0.20, 0.28), no peak | Prop. 4(c): demand below blocked capacity |
| D_late | as D_hold | | as D_hold | first peak U(0.90, 1.10) at t ∈ [1.5, 3] h; main surge U(1.20, 1.50) 5–8 h later | Demand > q_0 after the module is ready |

Storage-limited plant variant (scenarios E29–E34 and the served-demand frontiers): h_max = h_0 = 1, so any inflow above the outlet capacity at the reference head overflows. In the default plant h_max = Q̄_safe², so the clean inlet alone passes q_safe at overflow head and capacity above baseline can never add served demand.

Common random numbers: each disturbance carries fixed uniform and normal streams, so paired comparisons use identical exogenous randomness.

## 10. Metrics

Per event: L_k, G_k, R̄_k = 1 − L/T + G/T, T^rec_k, peak Q, S_k, flood volume, χ_k, throttle hours, H^b at planning and time-averaged (provisional), H_cap = L_k (provisional capacity-deficit integral), resource vector c_k (operator h, crew h, robot h, printer h, energy kWh, material kg, failed parts, QA count, module and QA cost) and C_k = pᵀc_k + ℓ. The price vector p is the set of cost rates in θ (Table §4). Capital and CO2e are not modelled per event; the one-time capability investment I enters the economics stage.

Per cycle: θ_k record, candidate θ'_k, gate statistics (n, D̂, Ĉ, χ̂, ε_n, LCB, UCBs, v^stat, a^gate, v^dom, v), rollback flag, J_k on D_hold, frontier V̂_k(B) with 95 % bootstrap intervals, clairvoyant approximation and operational gap Δ^op_k = V̄ − J_k.

## 11. Data schema (results/)

| File | One row per | Key columns |
|---|---|---|
| `legacy_reproduced.csv` | legacy policy | Preliminaries columns (regression) |
| `legacy_factorial.csv` | clearing × module combination | L, G, Rbar, cost |
| `operational_gap.csv` | capability × B | J, V, V̄ approximation, Δ^op on the same 100 D_hold events |
| `frontier_V_highdem.csv` | label × B × objective | frontiers on the storage-limited plant (D_hold and D_late) |
| `scenario_event_runs.csv` | event run | scenario, eval_set, index, metrics, resource vector, gate outcomes |
| `scenario_event_summary.csv` | scenario × eval set | means with 95 % CI, realised class, AUG/CAP flags |
| `programme_cycles.csv` | programme × replicate × cycle | θ_k components, event metrics, gate_* statistics, rollback |
| `programme_summary.csv` | programme × replicate | realised class, accepted updates, rollbacks, final θ |
| `frontier_V.csv` | capability label × B × objective | V, lo, hi, optimal policy class, E[C], aug rate, χ rate |
| `frontier_policy_table.csv` | label × B × policy class | E[R̄], E[S], E[C] |
| `frontier_clairvoyant.csv` | label × B | V̄_R, V̄_S |
| `J_k_deployed.csv` | programme × replicate × k | J, J_S, E[C], χ rate |
| `human_sweeps.csv`, `human_learning_allocation.csv` | variable value | R̄, S, G, C, augmentation and design shares |
| `economics_C_II.csv`, `economics_breakeven.csv` | ρ̂ | C_II, c_k, γ, s_∞, K* |
| `parameters.csv` | parameter | value, unit, status, source/justification |
