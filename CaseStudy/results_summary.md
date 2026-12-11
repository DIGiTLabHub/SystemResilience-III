# Case study: results (companion to Section 4 of the paper)

*All numbers are synthetic simulation results from assumed parameters. Unless stated, values are means over n = 200 held-out events (D_hold) at B = 140 cost units, with 95 % bootstrap intervals in brackets. Figure references use the panel files in `figures/`.*

## Legacy toy model and the confound

The new simulator reproduces the Preliminaries reference table to a maximum absolute difference of 1.1 × 10⁻¹⁶. A factorial evaluation of the same toy formulas separates the two changes that the Preliminaries' Resilience-III rows combine. With cycle-1 clearing (r = 0.120 h⁻¹, 5.2 units h⁻¹, 8 units of allocated learning) and no module, R̄ = 0.906 at 34.0 units. The Resilience-II row gives R̄ = 0.868 at 45.9 units. With the cycle-1 module and Resilience-II clearing, R̄ = 1.019 at 65.9 units. Faster clearing therefore explains the cost advantage, and the module explains capacity above baseline (`legacy_factorial.csv`).

## Event-level classes and factorial ablations

Resilience-I and Resilience-II never produced capacity above baseline: G = 0 and peak Q ≤ 1 in all 3,000 θ_ref event runs, as the augmentation requirement (Proposition S4(a)) requires (fig_loss_gain_panel_a). On D_hold, the fixed manual rule (E01) gave R̄ = 0.626 [0.611, 0.640]. Sensing with MILP scheduling (E05, Resilience-II) gave 0.789 [0.779, 0.799]. Robotic seal repair (E04, 0.701) and designed self-healing (E03, 0.655) improved restoration but stayed at G = 0, so they remain Resilience-I.

The factorial production capacities separate the two mechanisms (Table: `scenario_event_summary.csv`; fig_frontier_panel_c):

| Production capacity (event scenario) | R̄ on D_hold | G | E[C] | Share of events augmented |
|---|---|---|---|---|
| θ_ref, Resilience-II (E05) | 0.789 [0.779, 0.799] | 0 | 117.3 | 0 |
| θ_mod, module only (E08) | 0.847 [0.832, 0.861] | 0.88 | 137.6 | 0.81 |
| θ_clr, clearing only (E11) | 0.822 [0.813, 0.831] | 0 | 88.6 | 0 |
| θ_both (E12) | 0.899 [0.888, 0.910] | 1.08 | 123.5 | 0.88 |

Improved clearing raises R̄ at lower cost but cannot raise capacity above the baseline. The module produces G > 0 but costs more. Both changes are production-capacity changes (θ_ref ≺ θ) and so belong to Resilience-III. Only the module realises augmentation.

## Frontier invariance and frontier shift

The Resilience-II frontier on D_hold saturates at V = 0.783 for B ≥ 130. Its operational gap is zero within the policy class: at B = 140, J = V = V̄ ≈ 0.783 (`operational_gap.csv`). Better information or scheduling therefore cannot raise Resilience-II further, as the capacity-ceiling result (Proposition S3) states. On the 200 events of the scenario sample the same Resilience-II policy gives 0.789 (E05); the two estimates differ by sampling. The programme with prior learning (P01) kept θ = θ_ref and J_k = 0.789 in every cycle.

The bootstrap-gated programme (P03, replicate 0) accepted six updates in eight cycles. Its held-out frontier rose across cycles (fig_frontier_panel_a). At B = 140, V moved from 0.783 (θ_ref) through 0.829 (k = 1, after qualification), 0.894 (k = 2) and 0.944 (k = 3) to 1.015 [1.000, 1.031] at k = 8, with Q_max(θ_8) = 1.30 and r_robot = 0.136 h⁻¹. At B = 100, V rose from 0.769 to 0.971. The gate rejected the harmful candidate at k = 4 (φ_print reduced by 0.40, D̂ = −0.057). It also rejected the k = 3 candidate because the upper bound on its violation rate (0.087) exceeded α = 0.05. Across the three replicates, P03 accepted 6, 6 and 6 updates with one rollback. At k = 1 and low budgets the frontier lies below the θ_ref frontier (0.545 vs 0.600 at B = 40), because the allocated learning cost ℓ = 8 is charged against B (up to B = 120); from k = 2 on it lies at or above the θ_ref frontier at every budget. On the declared budget set {130, 140, 150, 160}, every update accepted by P03 and P12 raised V.

## Evidence gate

The Hoeffding gate of the gate guarantee (Proposition S5) is conservative at bench-relevant sample sizes (fig_stress_panel_c):

* **n = 3000 (P02).** The gate rejected every candidate, so the programme was realised as Resilience-II. The cost factor failed in all cycles: the deployed policy spends close to B (Ĉ ≈ 136–139), and the cost radius C̄ε_n = 168 × 0.026 = 4.4 units pushed the upper bound above B. The improvement factor also failed for the qualification candidate (D̂ = 0.048, lower bound −0.020): the improvement factor alone needed about 7,500 paired trials, and the cost factor about 7 × 10⁴.
* **n = 10000 (P12).** The gate accepted three updates: k = 1 (D̂ = 0.109, LCB 0.072), k = 2 (0.049, 0.012) and k = 5 (0.043, 0.006). It reached V = 0.989 at B = 140 and Q_max = 1.30. Each acceptance holds at δ = 0.05; jointly over eight decisions only at 0.60.
* **n = 20000, δ/8 per decision (stage `joint`).** Joint confidence 0.95. The programme made the same decision at every cycle as P12 and reached the same production capacity (`programme_cycles_P12_joint.csv`), so its frontier is unchanged.

The bootstrap gate with n = 300 accepted improvements as small as D̂ = 0.011 (P03 replicate 0; 0.010 in replicate 2), and it once accepted a proposal without true effect (D̂ = 0.006, P06), so its error control is only approximate. For such improvements, the Hoeffding sample-size requirement exceeds 10⁵. Two consequences follow: certified improvement with distribution-free bounds needs either large paired samples or variance-adaptive bounds, and the cost factor requires slack between the expected cost and B.

## Stress and failure cases

No run produced unapproved actuation. The isolation valve caps the downstream discharge at q_safe by construction, so valve activation (χ) is the informative safety statistic; no programme activated it (fig_stress_panel_a). Most stress cases degrade toward the Resilience-II reference rather than below it:

* The fallback override (E07) reproduces Resilience-II exactly; an engineer veto of every design (E18) reproduces R̄ = 0.789 at a slightly higher cost (118.2 vs 117.3 units).
* A camera bias of −0.15 reduced R̄ to 0.819, and turning sensing off (E14) reduced it to 0.792.
* 4D actuation failures (E22, φ_act = 0.30) reduced R̄ to 0.790; the failure is fail-safe closed.

Three cases fall below Resilience-II:

* Print defects (E17, φ_print = 0.40): R̄ = 0.667, with QA fallback in 29 % of events.
* Crew-only operation without a robot (E13, E21): R̄ = 0.688.

Two further cases stay above Resilience-II in R̄ but use the valve:

* A binding downstream limit (E20, Q̄_safe = 1.05): R̄ = 0.810, but the valve was needed in 25 % of events, because the 4D closure band was calibrated for Q̄_safe = 1.30, and S fell from 0.943 to 0.850.
* Static 3D inserts (E09): R̄ = 0.810, with rare valve activations (0.5 %).

The 4D insert reached R̄ = 0.847 against 0.810 for static 3D inserts (E09), because the chance constraint admits the 4D design more often (augmentation in 81 % vs 25 % of events). This advantage depends on the assumed closure reliability φ_reg = 0.95.

At the programme level (fig_stress_panel_b), ungated learning with harmful proposals (P08) deployed regressions: the mean J_k over three replicates fell from 0.836 to 0.720 at k = 3. The gated counterpart (P07) held J_k = 0.836. With the default rate of harmful proposals (0.25), ungated learning (P04) reached a mean J_8 = 1.004 but dipped to 0.951 at k = 5 after a harmful update. A defect that develops in service after acceptance (P09) was detected by re-certification in every replicate (5 rollbacks across 3 replicates; the simulator injects the defect again into the next accepted update after a rollback). The ungated programmes P04 and P08 are labelled `none (ungated control)`. Learning proposals with no true effect (P06) were rejected in 20 of 21 attempts; the three qualifications were accepted. The engineer withholding update approval (P11) kept the programme at Resilience-II.

## Human decision variables

The human decision variables bound the production-capacity gain (fig_human panels). Each effect below holds the other variables at their defaults:

* **Risk tolerance.** Lowering α from 0.05 to 0.005 cut the share of augmented events from 0.81 to 0.26, and R̄ from 0.847 to 0.808. Above α = 0.05 the chance constraint did not bind.
* **Approval latency.** Raising the approval latency ν^H from 0.25 h to 6 h lowered R̄ from 0.851 to 0.787, below the Resilience-II value.
* **Veto.** A veto probability from 0 to 1 moved R̄ linearly from 0.847 to the Resilience-II value 0.789.
* **Trust.** Trust had a smaller effect (0.835 at ξ = 0.1 vs 0.851 at ξ = 0.9).
* **Budget.** The optimiser chose a design in 1.5 % of events at B = 60 and 18.5 % at B = 70; augmentation occurred only for B ≥ 80. The module-only production capacity exceeded Resilience-II only above B ≈ 120.
* **Learning allocation.** R̄ of the final production capacity θ_8 at B = 140 was 0.840 for ℓ = 0 (qualification only), 0.947 for ℓ = 4, 1.011 for ℓ = 8 and 1.025 for ℓ = 16 (means over 3 replicates).

## Served demand

Served demand responds to augmentation only when demand exceeds the baseline capacity after the module is ready (fig_frontier_panel_d):

* **Demand below blocked capacity (D_lowdem).** S = 1.000 with and without the module, although G = 1.40 (E26–E27), as Proposition S4(c) states.
* **Storage-limited plant, D_hold.** The module lowered S slightly (paired difference −0.005 [−0.007, −0.002]). The first peak precedes installation, and fabrication diverts budget from clearing.
* **Delayed main surge (D_late).** The module raised S by 0.008 [0.004, 0.012], and module plus clearing raised it by 0.035 [0.031, 0.038].

S counts inflow volume not lost to overflow (stored volume counts as served); computed from the served discharge instead, the three paired differences are about 0.000, +0.013 and +0.041. Capacity above baseline is therefore a necessary but not a sufficient condition for a service gain.

## Economics

The Resilience-II frontier does not exceed V = 0.783 on D_hold at any budget in the grid, so within the grid C_II(ρ̂) = ∞ above that level (fig_economics_panel_a). Resilience-III reaches ρ̂ = 0.80 at 60 units per event at k = 8. At an equal target ρ̂ = 0.72, Resilience-II needs 80 units per event. The P03 programme needs 90, 60, 50, 50, 50, 40, 40 and 40 units in the events k = 1, …, 8 after the investment, including ℓ = 8. With I = 64 units, Proposition S7 gives c_1 = 82, c_∞ = 32, γ = 0.68, s_∞ = 40 and K* = 6. The realised cumulative costs, counted from k = 1, cross at K = 4 (fig_economics_panel_b); K* is a sufficient count. The Preliminaries comparison of 54.00 against 45.88 units is therefore a comparison at unequal performance. At equal performance and over enough events, the synthetic programme amortises its investment. This result depends on the assumed learning curve and on I.

## Entropy diagnostics (not used in the paper)

Sensing reduced the time-averaged belief entropy on D_hold from 5.16 bits (no sensing, prior only) to 3.35 bits (E05). It was lower under θ_clr and θ_both (3.15 and 3.24 bits on D_hold), because faster clearing drives the belief to a narrow region near zero blockage sooner. The paper does not use these diagnostics.

## Limitations

* All parameters, the learning-proposal model and the 4D material response are assumed.
* The clairvoyant frontier is approximated within the simulated policy class.
* Frontier estimates use n = 100 events per budget point.
* Programme results rest on three replicates (one for the Hoeffding programmes P02, P12 and the joint-confidence repetition of P12).
* The served-demand results depend on the storage configuration.
