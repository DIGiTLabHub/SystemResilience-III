# Case study: methods (manuscript draft)

*Working description of the case-study methods. The current text is in Sections 4.1–4.4 of the paper and Supplementary Section S6.1; labels of the earlier draft are mapped in `README.md`. All parameter values are assumed and all results are synthetic simulation output; no bench measurements exist yet.*

## Testbed

The case study instantiates the formulation on a bench-scale stormwater inlet operated by a human–robotic team. Debris blocks a fraction d_0 of the inlet at t = 0. Upstream storage obeys A_p dh/dt = q_in − q_out with orifice outflow q_out = (1 − d + βz)√h, normalised by the clean-inlet capacity q_0 at the reference head h_0. Inflow above the overflow head h_max is lost and counts as unserved demand. An isolation valve keeps the downstream discharge below Q̄_safe = 1.30 q_0. The certified capacity is Q_{k,t} = min{1 − d + βz, Q̄_safe}, as in Eq. (capacity). The time step is Δτ = 0.05 h and the horizon T = 16 h, as in the Preliminaries model.

Two groups of actors (people and automation) share the plant. An engineer approves or vetoes fabrication, installation and triggering, and performs quality assurance (QA). A mobile manipulator inspects the inlet, clears debris and installs printed inserts. A manual crew clears debris and installs inserts when no robot is available. An additive fabrication station prints bypass inserts, and an AI planner with a digital twin maintains the belief and proposes schedules. Robot, crew, printer and operator are exclusive resources. Each task occupies its resource for a lognormal duration with coefficient of variation 0.25.

The augmentation option is a non-structural bypass insert of added aperture ratio β. A static insert printed by conventional 3D printing opens fully once triggered. A 4D-printed insert opens with a first-order response (ν_4D = 1.3 h), as in the Preliminaries. Its programmed shape change also closes the aperture between heads 1.0 h_0 and 1.4 h_0, which keeps the discharge below Q̄_safe. The closure fails with probability 1 − φ_reg, and actuation fails (the insert stays closed) with probability 1 − φ_act. A designed self-healing seal and robotic seal repair are included only as restoration options, so they can restore capacity but cannot raise it above baseline.

## Production capacity and reference production capacity

The production-capacity state is θ = (r̄, ν, c^rate, φ, K, β), where ν collects the latencies of the sense–design–fabricate–install chain. The reference production capacity θ_ref has an empty qualified design library, so Q_max(θ_ref) = 1 and Assumption (cap) holds. Its maximum clearing productivity is r̄(θ_ref) = r_robot + 0.6 r_manual = 0.085 + 0.6 × 0.070 = 0.127 blocked fraction per hour. The factor 0.6 is the crew efficiency when the robot clears at the same time. The realised clearing rate is a policy choice with r_k ≤ r̄: 0.070 for crew only, 0.085 for robot only and 0.127 for both. Camera noise belongs to the information structure ι and not to θ. Three further production capacities form a factorial design that separates augmentation from faster clearing, which the Preliminaries toy model confounds:

* θ_mod adds the qualified library K_0 = {3D, β = 0.10; 3D, β = 0.15; 4D, β = 0.20}, so Q_max = 1.20.
* θ_clr raises r_robot to 0.120 and lowers the robot cost rate from 6.0 to 5.2 units per hour, so r̄ = 0.162 and Q_max = 1.
* θ_both combines both changes.

## Human decision variables

The human decision vector y^H = (a, α, B, κ, f) enters the simulator in five ways. Approval a is required before printing, installation and triggering, so the AI planner cannot issue it. Its timing is lognormal with mean ν^H(1.5 − ξ), where ξ is the engineer's trust in the planner; trust below 0.3 adds a 0.5 h independent check. A veto (probability p_veto) cancels fabrication. The risk tolerance α bounds the predicted exceedance probability in the chance constraint. The budget B caps the committed cost of every task and includes the learning allocation ℓ. Design selection κ can force a design or exclude all designs, and the override f switches to the fallback policy. The approval a^gate_k of a production-capacity update can only reduce acceptance (Assumption (fallback)(ii)).

## Embodied sense–predict–act loop

**Sense.** The camera returns o = d + b_cam + σ_cam ε every 0.5 h, with σ_cam = 0.08 and bias b_cam = 0 except in the stress cases. The inflow forecast has a lognormal peak error (s.d. 0.10) and a peak-time error of 0.3 h. Without sensing, the crew makes one visual estimate (s.d. 0.12) at inspection and one patrol at t = 8 h.

**Predict.** The belief b over d is held on a 101-point grid. It is updated by Bayes' rule with a Gaussian likelihood. Between observations, it is shifted by the commanded clearing and blurred (s.d. 0.5 × shift + 0.01) to account for the unknown clearability of the debris. Clearing continues while P(d > 0.02 | b) ≥ 0.2. The predictor evaluates P(q_down > q_safe | b) for each candidate design from 200 fixed draws of blockage and inflow peak, using the quasi-steady pond relation q = min{q_peak, Q_open √h_max}.

**Plan.** Candidate designs that violate the chance constraint are removed first. A time-indexed mixed-integer linear program then chooses the design and its installation slot, against a planned clearing effort of robot and crew, in 0.25 h slots; the simulator uses only the design and the slot, and executed clearing follows the belief rule P(d > 0.02 | b) ≥ 0.2. It maximises the planned capacity integral subject to the clearing dynamics, the activation profile of each design, installer occupancy, Q ≤ Q̄_safe and the remaining budget. The program is solved with HiGHS through `scipy.optimize.milp`. When the budget does not bind, an exhaustive search over (design, slot) pairs with greedy clearing is exact and is used for speed; the test suite checks that the two methods agree.

**Act.** Tasks execute event by event. A printed part passes QA with probability φ_print × design factor (base φ_print = 0.85), and up to three reprints are allowed within the budget. After installation, the trigger is released only if the chance constraint still holds for the current belief (gate G3).

## Safety gates

Five gates hold in every run:

1. G1: no fabrication, installation or actuation without approval.
2. G2: QA on every printed part.
3. G3: a safe-to-trigger chance constraint.
4. G4: the isolation valve, whose activation is recorded as the violation indicator χ_k = 1.
5. G5: the budget.

A fallback policy (clearing only) is always available.

## Disturbance sets

Training-type events (D_train) have d_0 ~ U(0.40, 0.70), a clearability multiplier m ~ U(0.85, 1.10) and one inflow peak. Held-out events (D_hold) have heavier and more matted debris, d_0 ~ U(0.50, 0.85) and m ~ U(0.60, 0.95), seal damage in 30 % of events and two inflow peaks. The evidence gate draws fresh D_hold samples from an index block that is disjoint for each cycle and from the frontier sample. Two demand regimes test Proposition (gain)(c):

* D_lowdem: inflow stays below the blocked capacity.
* Storage-limited plant (h_max = h_0), evaluated on D_hold and on D_late. D_late has a moderate first peak followed 5–8 h later by a main surge of 1.20–1.50 q_0.

All sets use common random numbers, so paired comparisons share exogenous randomness.

## Cycle-level learning and evidence gate

Each cycle k funds ⌊ℓ/2⌋ bench trials, at 2 cost units per trial. A synthetic proposal model maps the trials of the cycle to an increment of the continuous components with diminishing returns. It qualifies larger designs (4D β = 0.25, 3D β = 0.25 and 4D β = 0.30) after 8, 12 and 16 cumulative trials. With probability 0.25 the increment carries a harmful component. Qualification of K_0 is proposed at the end of cycle 0 and retried until accepted. Candidates are projected onto Θ_cert (r_robot ≤ 0.15, ν_print ≥ 1 h, φ ≤ 0.99, β ≤ 0.30) and must dominate the incumbent componentwise (retention, condition (ii) of paper Section 3.7).

The gate of Definition (gate) is applied with δ = 0.05, ε_min = 0.005, D̄ = 1.30 and C̄ = 1.2 B. Two versions are reported:

* the Hoeffding version of Proposition (gate), with n = 3000 (P02) and n = 10000 (P12) paired trials per cycle, and n = 20000 with δ/8 per decision for joint confidence 0.95 (stage `joint`);
* a percentile-bootstrap version at level 1 − δ/3 per factor, with n = 300 (P03 and the stress programmes).

The remark after the gate definition permits the bootstrap version. The deployed production capacity is also re-certified at every gate: if the upper bound on its own violation rate exceeds α, the candidate is rejected and θ rolls back. An operational monitor also rolls back after two valve activations in three events, or after two consecutive events below the gate's predicted 5th percentile; in the reported runs only re-certification triggered a rollback.

## Frontier, clairvoyant bound and operational gap

The frontier V_k(B; D_hold) is estimated on a budget grid B ∈ {40, 50, …, 160} with n = 100 held-out events per point, with ℓ charged to B from k = 1; the declared budget set of the frontier-shift test is {130, 140, 150, 160}. The policy class contains {manual, robot, robot + crew} × {no fabrication, fabrication with chance-constrained design}. Adding designs or raising productivities leaves every incumbent policy available, so the class satisfies the closure condition stated after Proposition (safety). Intervals are 95 % percentile-bootstrap intervals of the mean. The clairvoyant frontier V̄ is approximated by giving the planner the true w at t = 0 and reducing the approval delay to the review time (0.25 h), and by choosing the best policy class for each w subject to C(w) ≤ B. This approximation is not a proven upper bound. The operational gap Δ^op = V̄ − J is computed on the same 100 events. The cost comparison uses C_II(ρ̂), the smallest grid budget at which the Resilience-II frontier reaches ρ̂. The break-even count K* of Proposition (amortise) uses I = 64 units, made up of 12 qualification trials and 40 units of allocated capital (assumed).

## Diagnostics not used in the paper

Two entropy measures are recorded as diagnostics. The belief entropy H^b = −Σ b log₂ b (bits) is reported at planning time and as a time average. The capacity-deficit integral H_cap = L_k is a placeholder for a production-capacity-level measure.

## Reproducibility

The simulator is deterministic given the seed (2026). A pytest suite of 23 tests checks the following:

* regression against the Preliminaries reference table (maximum absolute difference 1.1 × 10⁻¹⁶);
* invariants: no actuation without approval, Q ≤ Q̄_safe, non-negative resources, and the budget;
* agreement between the MILP and enumeration planners;
* gate rejection, retention, engineer approval and rollback;
* the classification rules.
