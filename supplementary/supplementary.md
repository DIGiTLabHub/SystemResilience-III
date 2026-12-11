# Supplementary Information for: Resilience-III: Enhancing Production Capacity in Collective Human–Infrastructure–Automation Systems

ZhiQiang Chen, Division of Natural and Built Environments, University of Missouri–Kansas City, Kansas City, MO, USA

> Markdown rendering of the Supplementary Information. The typeset PDF in this folder is the reference version; section, equation, table and figure numbers follow it. Numbers without the prefix S refer to the main paper.

## Abstract

This document supplements the main paper. Section S1 gives the complete notation. Section S2 gives the formal framework: it restates the formulation of Sections 3.3–3.7 of the main paper as definitions and modeling assumptions, and it states and proves the results that the main paper summarizes in words. Section S3 lists the case-study parameters and all event-level scenarios. Section S4 extends the literature review (publication trends, conceptual lineage, measurement, embodied technologies, terminology and the co-occurrence test). Section S5 gives the extended discussion of the concept and the formulation, including the realization routes and the full instantiation of the stormwater case. Section S6 gives the additional case-study methods and results and the extended responses to objections. Section S7 gives additional discussion: biological and information-theoretic readings, and the realization pathway and generalization. Section and equation numbers without the prefix S refer to the main paper; definitions, assumptions, lemmas and propositions are numbered with the prefix S and appear only in this document. All case-study values are synthetic.

# S1 Notation

Tables S1 and S2 list the notation for the event scale and for the cycle scale and the frontier. Equation numbers without the prefix S refer to the main paper.

**Table S1.** Notation for the event scale (within-event time $`\tau`$, epoch $`j`$, cycle $`k`$).

| Symbol | Meaning |
|:---|:---|
| $`\tau`$; $`\tau_j=j\Delta\tau`$, $`j`$, $`N`$, $`\Delta\tau`$, $`T`$ | Within-event time; decision epoch, epoch index ($`j=0,\dots,N`$), number of steps, step length, horizon $`T=N\Delta\tau`$ |
| $`t`$, $`t_k`$ | Life-cycle time; onset of event $`k`$ ($`\tau=t-t_k`$) |
| $`k`$, $`K`$, $`Y`$ | Cycle (event) index, $`k=0,\dots,K-1`$; number of events; service horizon |
| $`x_{k,j}`$ | Hybrid state; in the case study $`(d,z,h,m,e,\sigma)`$ |
| $`d`$, $`z`$, $`h`$ | Blocked fraction of the original opening; activation of the augmentation module; hydraulic head |
| $`m`$, $`e`$, $`\sigma`$ | Material and robot inventories; operational energy; discrete task/approval/installation mode |
| $`w_k`$, $`\mathcal{D}`$ | Disturbance (all exogenous randomness of event $`k`$) and its distribution |
| $`\mathcal{D}_{\mathrm{prop}}`$, $`\mathcal{D}_{\mathrm{hold}}`$ | Proposal and held-out disturbance distributions |
| $`u_{k,j}`$, $`\mathcal{U}(\boldsymbol{\theta},y^H)`$ | Operational action and admissible action set |
| $`\mathcal{U}^{\mathrm{crit}}`$ | Safety-critical actions (fabricate, install, trigger) that require approval |
| $`\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)`$ | Admissible action sequences under production capacity $`\boldsymbol{\theta}`$ and disturbance $`w`$ |
| $`F`$ | Transition map, Eq. (1) |
| $`o_{k,j}`$, $`\Gamma`$, $`\epsilon_{k,j}`$ | Observation, observation map, observation noise |
| $`b_{k,j}`$, $`\mathcal{B}_\iota`$ | Belief and belief-update map |
| $`\iota\in\mathcal{I}`$ | Information structure (sensor configuration and estimator) |
| $`y^H_{k,j}`$ | Human decision vector $`(a,\alpha,B,\kappa,f)`$ |
| $`a_{k,j}`$, $`a^{\mathrm{gate}}_k`$ | Approval or veto of an action; approval of a capacity update |
| $`\alpha`$, $`B`$ | Risk tolerance of the chance constraint; resource budget |
| $`\kappa_k`$, $`f_{k,j}`$ | Design selection from $`\mathcal{K}_k`$; override to the fallback policy |
| $`g`$ | Hard constraints (reach, inventory, energy, print acceptance) |
| $`q_0`$, $`q_{\mathrm{cap}}`$ | Nominal capacity of the undamaged inlet; safe capacity in the current state |
| $`Q_{k,j}`$, $`\bar Q_{\mathrm{safe}}`$ | Normalized certified capacity, Eq. (3); downstream-rated design limit normalized by $`q_0`$ ($`\bar Q_{\mathrm{safe}}\ge1`$) |
| $`q^{\mathrm{dem}}`$, $`q^{\mathrm{serv}}`$, $`s`$ | Demand, served discharge, releasable storage |
| $`q^{\mathrm{down}}`$, $`q_{\mathrm{safe}}`$ | Actual downstream discharge; downstream safety limit $`\bar Q_{\mathrm{safe}}q_0`$ |
| $`\chi_k`$ | Event violation indicator $`\mathbf{1}\{\max_j q^{\mathrm{down}}_{k,j}>q_{\mathrm{safe}}\}`$ |
| $`A^{\mathrm{rst}}_k`$, $`L_k`$, $`G_k`$, $`\bar R_k`$ | Restoration area, lost-capacity area, gained-capacity area, mean normalized capacity, Eq. (5) |
| $`R^{\mathrm{rst}}_k`$, $`R^{\mathrm{aug}}_k`$ | Restoring measure $`1-L_k/T`$; augmented resilience measure $`G_k/T`$, Eq. (6) |
| $`\tau^{\times}_k`$, $`S_k`$ | Unit-crossing time, Eq. (7); volume-weighted served-demand ratio, Eq. (4) |
| $`\tau^{\mathrm{inst}}_k`$ | Installation time of the insert in event $`k`$ (a policy outcome) |
| $`\rho`$ | Performance functional, nondecreasing in $`Q`$ (default $`\bar R`$) |
| $`c_k`$, $`p`$, $`C_k`$ | Resource vector, price vector, scalar cost $`C_k=p^{\top}c_k`$ |
| $`\pi`$, $`\Pi(\boldsymbol{\theta},\iota)`$, $`\Pi_{\mathrm{safe}}`$ | Policy, admissible policy set, safe policy set, Eq. (8) |
| $`\pi^{\mathrm{fb}}`$, $`\pi_{\mathrm{ref}}`$ | Fallback policy; fixed reference (Resilience-I) policy |

**Table S2.** Notation for the cycle scale and the frontier.

| Symbol | Meaning |
|:---|:---|
| $`\boldsymbol{\theta}_k\in\Theta`$ | Production-capacity state $`(\bar r,\nu,c^{\mathrm{rate}},\phi,\mathcal{K},\beta)`$ |
| $`\bar r`$, $`r_k`$ | Maximum clearing productivity (production capacity); realized clearing rate (policy), $`r_k\le\bar r_k`$ |
| $`\nu`$, $`\nu_{4D}`$ | Latencies of the sense–design–fabricate–install chain; activation time constant |
| $`c^{\mathrm{rate}}`$, $`\phi`$ | Cost rates; fabrication and actuation reliabilities |
| $`\mathcal{K}`$, $`\beta`$ | Qualified design library; maximum certified augmentation ratio (added aperture area over the original opening area) |
| $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | Reference (as-designed) production capacity, $`\boldsymbol{\theta}_0=\boldsymbol{\theta}_{\mathrm{ref}}`$ |
| $`\mathcal{A}(\boldsymbol{\theta};w)`$ | Attainable set of (capacity trajectory, resources, violation), Eq. (9) |
| $`Q_{\max}(\boldsymbol{\theta})`$ | Maximum certified capacity (Definition S2) |
| $`\preceq`$, $`\prec`$, $`\Lambda_w`$ | Capacity order, strict enlargement, dominance map (Definition S3) |
| $`V(B;\mathcal{D}\mid\boldsymbol{\theta})`$, $`V_k`$ | Resilience–resource frontier, Eq. (10); $`V_k=V(\cdot\mid\boldsymbol{\theta}_k)`$ |
| $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta})`$ | Clairvoyant bound (perfect information), upper bound |
| $`J_k`$, $`\Delta^{\mathrm{op}}_k`$ | Value achieved by the deployed pair; operational gap $`\bar V-J_k`$ |
| $`J(\pi;\boldsymbol{\theta})`$ | Expected held-out performance $`\mathbb{E}_{\mathcal{D}_{\mathrm{hold}}}[\rho(\pi,w;\boldsymbol{\theta})]`$ |
| $`\Theta_{\mathrm{cert}}`$, $`\mathrm{Proj}_{\Theta_{\mathrm{cert}}}`$ | Certified production-capacity set; projection onto it (candidate construction, Section S5.2) |
| $`\widehat{\Delta\boldsymbol{\theta}}_k`$, $`\eta_k`$ | Proposed production-capacity increment; step size (candidate construction, Section S5.2) |
| $`\boldsymbol{\theta}'_k`$, $`\pi'_k`$ | Candidate production capacity and candidate policy |
| $`v_k`$, $`v^{\mathrm{stat}}_k`$ | Gate (statistical test times human approval); statistical gate, Eq. (13) |
| $`n`$, $`\delta`$, $`\varepsilon_n`$, $`\varepsilon_{\min}`$ | Held-out sample size, confidence parameter, Hoeffding half-width, minimum improvement |
| $`D_i`$, $`\bar D`$, $`\bar C`$ | Paired performance difference; bounds on $`\vert D_i\vert `$ and on $`C_i`$ |
| $`C_{\mathrm{II}}(\hat\rho)`$ | Minimum Resilience-II budget for performance $`\hat\rho`$ |
| $`I`$, $`C^{\mathrm{op}}_k`$, $`\ell_k`$, $`\gamma`$, $`s_\infty`$ | Capacity investment; operating cost per event; allocated learning cost; learning decay factor; long-run saving per event |
| $`K^{*}`$, $`\varsigma`$, $`\lambda_e`$ | Break-even number of events after the investment, Eq. (16); discount factor; event rate |

# S2 Formal framework and proofs

This section states the formulation of Sections 3.3–3.7 of the main paper as definitions, modeling assumptions and results, and proves the results. Equations that also appear in the main paper carry the main paper’s equation numbers; equations numbered with the prefix S appear only in this document. Lemmas and propositions share one counter. Throughout, candidate and deployed policies are admissible. The deployed policies of a fixed-capacity program, and the initial policy $`\pi_0`$ of every program, are feasible: $`\pi_k\in\Pi_{\mathrm{safe}}(\boldsymbol{\theta}_k,\iota_k;\alpha)`$ and $`\mathbb{E}_{\mathcal{D}}[C(\pi_k,w;\boldsymbol{\theta}_k)]\le B`$. For the later policies of a gated program, feasibility is a conclusion of Proposition S5, not an assumption. For a gated program, $`(\boldsymbol{\theta}_k,\pi_k)`$ depends on the gate samples, and statements about it are conditional on the history up to cycle $`k`$.

## S2.1 Definitions

Decisions, approvals and observations occur at discrete decision epochs $`\tau_j=j\Delta\tau`$, $`j=0,1,\dots,N`$, with step $`\Delta\tau`$ and horizon $`T=N\Delta\tau`$. Actions are taken at $`j=0,1,\dots,N-1`$; a quantity with index $`j`$ is its value at $`\tau_j`$, and capacity and discharge are interpolated linearly between epochs, so that the event measures are integrals over $`[0,T]`$. No result depends on $`\Delta\tau`$.

**Definition S1 (Event-scale system).** For cycle $`k`$ with production capacity $`\boldsymbol{\theta}_k\in\Theta`$, the event-scale system consists of the following elements.

1.  A hybrid state $`x_{k,j}\in\mathcal{X}`$ of continuous physical quantities, inventories and a discrete mode (task, approval and installation status).

2.  A disturbance $`w_k\in\mathcal{W}`$ drawn from a distribution $`\mathcal{D}`$, which collects all exogenous randomness of the event; $`w_{k,j}`$ denotes its part revealed at epoch $`j`$. Proposal and held-out distributions are written $`\mathcal{D}_{\mathrm{prop}}`$ and $`\mathcal{D}_{\mathrm{hold}}`$.

3.  An operational action $`u_{k,j}\in\mathcal{U}(\boldsymbol{\theta}_k,y^{H}_{k,j})\subseteq\mathcal{U}`$ and the transition
    ``` math
    \begin{equation}
    \tag{1}
    x_{k,j+1}=F\bigl(x_{k,j},u_{k,j},w_{k,j};\boldsymbol{\theta}_k\bigr).
    \end{equation}
    ```

4.  An observation and a belief
    ``` math
    \begin{equation}
    \tag{2}
    o_{k,j}=\Gamma(x_{k,j})+\epsilon_{k,j},\qquad
    b_{k,j}=\mathcal{B}_{\iota}\bigl(b_{k,j-1},u_{k,j-1},o_{k,j}\bigr),
    \end{equation}
    ```
    where $`\Gamma`$ is the observation map, $`\iota\in\mathcal{I}`$ is the information structure and $`b_{k,0}`$ is a prior belief that already conditions on $`o_{k,0}`$.

5.  A human decision vector $`y^{H}_{k,j}=(a_{k,j},\alpha,B,\kappa_k,f_{k,j})`$ with approval or veto $`a_{k,j}\in\{0,1\}`$, risk tolerance $`\alpha\in(0,1)`$, budget $`B`$, design selection $`\kappa_k`$ and fallback override $`f_{k,j}\in\{0,1\}`$. Actions in a safety-critical subset $`\mathcal{U}^{\mathrm{crit}}`$ belong to $`\mathcal{U}(\boldsymbol{\theta}_k,y^{H}_{k,j})`$ only if $`a_{k,j}=1`$. If $`f_{k,j}=1`$, the action is the output of the fallback policy $`\pi^{\mathrm{fb}}(\boldsymbol{\theta}_k)`$.

6.  Hard constraints $`g(x_{k,j},u_{k,j};\boldsymbol{\theta}_k)\le 0`$ that every admissible action satisfies.

Approvals and overrides follow a declared protocol or are part of $`w_k`$. $`\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)`$ denotes the action sequences that satisfy $`u_j\in\mathcal{U}(\boldsymbol{\theta},y^H_j)`$ and the hard constraints along the trajectory of Eq. (1).

The normalized certified capacity, served discharge, served-demand ratio, violation indicator and event metrics are
``` math
\begin{gather}
Q_{k,j}=\min\Bigl\{\frac{q_{\mathrm{cap}}(x_{k,j};\boldsymbol{\theta}_k)}{q_0},\ \bar Q_{\mathrm{safe}}\Bigr\},\tag{3}\\
q^{\mathrm{serv}}_{k,j}\le\min\bigl\{q^{\mathrm{dem}}_{k,j}+s_{k,j},\ q_0Q_{k,j},\ q_{\mathrm{safe}}\bigr\},\qquad S_k=\frac{\int_0^T q^{\mathrm{serv}}_{k}(\tau)\,d\tau}{\int_0^T q^{\mathrm{dem}}_{k}(\tau)\,d\tau},\tag{4}\\
A^{\mathrm{rst}}_k=\int_0^T\min\{Q_k(\tau),1\}\,d\tau,\quad
L_k=\int_0^T[1-Q_k(\tau)]_+\,d\tau,\notag\\
G_k=\int_0^T[Q_k(\tau)-1]_+\,d\tau,\quad
\bar R_k=\frac1T\int_0^TQ_k(\tau)\,d\tau=\frac{A^{\mathrm{rst}}_k+G_k}{T},\tag{5}\\
\bar R_k=R^{\mathrm{rst}}_k+R^{\mathrm{aug}}_k,\qquad R^{\mathrm{rst}}_k=\frac{A^{\mathrm{rst}}_k}{T}=1-\frac{L_k}{T},\qquad R^{\mathrm{aug}}_k=\frac{G_k}{T},\tag{6}
\end{gather}
```
and $`\chi_k=\mathbf{1}\{\max_j q^{\mathrm{down}}_{k,j}>q_{\mathrm{safe}}\}`$, where $`\bar Q_{\mathrm{safe}}\ge1`$ and $`q_{\mathrm{safe}}=\bar Q_{\mathrm{safe}}\,q_0`$. The identities $`A^{\mathrm{rst}}_k+L_k=T`$ and $`\bar R_k=(A^{\mathrm{rst}}_k+G_k)/T`$ hold because $`\min\{Q,1\}+[1-Q]_+=1`$ and $`Q=\min\{Q,1\}+[Q-1]_+`$ pointwise and integration is linear; Eq. (6) follows by division by $`T`$. The unit-crossing time is $`\tau^{\times}_k=\sup\{\tau:Q_k(\tau')\le1\ \text{for all}\ \tau'\le\tau\}`$, with $`\tau^{\times}_k=T`$ if no crossing occurs, and
``` math
\begin{equation}
\tag{7}
0\le R^{\mathrm{aug}}_k\le\bigl[Q_{\max}(\boldsymbol{\theta}_k)-1\bigr]_+\Bigl(1-\frac{\tau^{\times}_k}{T}\Bigr)\le\bigl(\bar Q_{\mathrm{safe}}-1\bigr)\Bigl(1-\frac{\tau^{\times}_k}{T}\Bigr).
\end{equation}
```
*Proof of Eq. (7).* The integrand $`[Q_k-1]_+`$ is non-negative and zero on $`[0,\tau^{\times}_k]`$. After $`\tau^{\times}_k`$ it is at most $`[Q_{\max}(\boldsymbol{\theta}_k)-1]_+`$ (Definition S2), and $`Q_{\max}(\boldsymbol{\theta}_k)\le\bar Q_{\mathrm{safe}}`$ by Eq. (3); with $`\bar Q_{\mathrm{safe}}\ge1`$, the last bound follows. Integration over $`[\tau^{\times}_k,T]`$ and division by $`T`$ give Eq. (7).$`\square`$

The performance functional $`\rho`$ is nondecreasing in $`Q_{k,j}`$ for every $`j`$ (default $`\rho=\bar R`$), and the cost is $`C_k=p^\top c_k`$ with $`p\ge0`$. A policy $`\pi\in\Pi(\boldsymbol{\theta},\iota)`$ is a causal map $`u_{k,j}=\pi(b_{k,j},y^H_{k,j})\in\mathcal{U}(\boldsymbol{\theta},y^H_{k,j})`$ that satisfies the hard constraints, and
``` math
\begin{equation}
\tag{8}
\Pi_{\mathrm{safe}}(\boldsymbol{\theta},\iota;\alpha,\mathcal{D})=\Bigl\{\pi\in\Pi(\boldsymbol{\theta},\iota):\ \mathbb{P}_{w\sim\mathcal{D}}\bigl(\chi^{\pi,w}=1\bigr)\le\alpha\Bigr\},
\end{equation}
```
written $`\Pi_{\mathrm{safe}}(\boldsymbol{\theta},\iota;\alpha)`$ when $`\mathcal{D}`$ is clear from the context.

**Definition S2 (Attainable set and maximum certified capacity).** For $`\boldsymbol{\theta}\in\Theta`$ and $`w\in\mathcal{W}`$,
``` math
\begin{equation}
\tag{9}
\mathcal{A}(\boldsymbol{\theta};w)=\bigl\{(Q^{u},c^{u},\chi^{u}) : u\in\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)\bigr\},
\end{equation}
```
where $`(Q^{u},c^{u},\chi^{u})`$ are the capacity trajectory, resource vector and violation indicator generated by $`u`$ under $`w`$ and $`\boldsymbol{\theta}`$. The maximum certified capacity is $`Q_{\max}(\boldsymbol{\theta})=\sup_{w\in\mathcal{W}}\sup_{u\in\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)}\max_j Q^u_j`$.

By construction, the outcome of every policy $`\pi\in\Pi(\boldsymbol{\theta},\iota)`$ under every $`w`$ lies in $`\mathcal{A}(\boldsymbol{\theta};w)`$.

**Definition S3 (Capacity order).** Production capacity $`\boldsymbol{\theta}'`$ dominates $`\boldsymbol{\theta}`$, written $`\boldsymbol{\theta}\preceq\boldsymbol{\theta}'`$, if for every $`w`$ there is a map $`\Lambda_w:\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)\to\mathcal{U}_{0:N-1}(\boldsymbol{\theta}';w)`$, measurable in $`w`$, such that for every $`u`$ the image $`u'=\Lambda_w(u)`$ satisfies $`Q^{u'}_j\ge Q^{u}_j`$ for all $`j`$, $`c^{u'}\le c^{u}`$ componentwise and $`\chi^{u'}\le\chi^{u}`$. The enlargement is strict, $`\boldsymbol{\theta}\prec\boldsymbol{\theta}'`$, if $`\boldsymbol{\theta}\preceq\boldsymbol{\theta}'`$ and $`\boldsymbol{\theta}'\not\preceq\boldsymbol{\theta}`$.

**Definition S4 (Resilience–resource frontier).** The frontier of production capacity $`\boldsymbol{\theta}`$ is
``` math
\begin{equation}
\tag{10}
V(B;\mathcal{D}\mid\boldsymbol{\theta})=\sup_{\iota\in\mathcal{I}}\ \sup\Bigl\{\mathbb{E}_{\mathcal{D}}\bigl[\rho(\pi,w;\boldsymbol{\theta})\bigr]:\ \pi\in\Pi_{\mathrm{safe}}(\boldsymbol{\theta},\iota;\alpha,\mathcal{D}),\ \mathbb{E}_{\mathcal{D}}\bigl[C(\pi,w;\boldsymbol{\theta})\bigr]\le B\Bigr\},
\end{equation}
```
and $`V_k(B;\mathcal{D})=V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)`$. The clairvoyant (perfect-information) bound $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta})`$ is the same supremum over all measurable selections $`w\mapsto u(w)\in\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)`$ with $`\mathbb{E}[C]\le B`$ and $`\mathbb{P}(\chi^{u(w)}=1)\le\alpha`$. The value of the deployed pair is $`J_k=\mathbb{E}_{\mathcal{D}}[\rho(\pi_k,w;\boldsymbol{\theta}_k)]`$, and the operational gap is $`\Delta^{\mathrm{op}}_k=\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)-J_k`$.

At the end of cycle $`k`$, a candidate $`(\boldsymbol{\theta}'_k,\pi'_k)`$ with $`\boldsymbol{\theta}'_k\in\Theta_{\mathrm{cert}}`$ is proposed from trials on $`\mathcal{D}_{\mathrm{prop}}`$ (Section S5.2 describes the construction used in the case study), and
``` math
\begin{equation}
\tag{12}
(\boldsymbol{\theta}_{k+1},\pi_{k+1})=
\begin{cases}
(\boldsymbol{\theta}'_k,\pi'_k), & v_k=1,\\
(\boldsymbol{\theta}_k,\pi_k), & v_k=0.
\end{cases}
\end{equation}
```

**Definition S5 (Evidence gate).** Let $`w_1,\dots,w_{n}`$ be held-out disturbances drawn i.i.d. from $`\mathcal{D}_{\mathrm{hold}}`$, independent of the proposal trials used to construct $`(\boldsymbol{\theta}'_k,\pi'_k)`$, and run the incumbent and the candidate on each $`w_i`$. Define $`D_i=\rho(\pi'_k,w_i;\boldsymbol{\theta}'_k)-\rho(\pi_k,w_i;\boldsymbol{\theta}_k)\in[-\bar D,\bar D]`$, $`C_i=C(\pi'_k,w_i;\boldsymbol{\theta}'_k)\in[0,\bar C]`$ and $`\chi_i\in\{0,1\}`$, with sample means $`\hat D`$, $`\hat C`$ and $`\hat\chi`$, and let $`\varepsilon_n=\sqrt{\ln(3/\delta)/(2n)}`$. The statistical gate is
``` math
\begin{equation}
\tag{13}
v^{\mathrm{stat}}_k=\mathbf{1}\bigl\{\hat D-2\bar D\varepsilon_n>\varepsilon_{\min}\bigr\}\cdot
\mathbf{1}\bigl\{\hat C+\bar C\varepsilon_n\le B\bigr\}\cdot
\mathbf{1}\bigl\{\hat\chi+\varepsilon_n\le\alpha\bigr\},
\end{equation}
```
and the gate is $`v_k=v^{\mathrm{stat}}_k\,a^{\mathrm{gate}}_k`$ with engineer approval $`a^{\mathrm{gate}}_k\in\{0,1\}`$.

**Definition S6 (Resilience classes).** A program $`(\boldsymbol{\theta}_k,\pi_k)_{k\ge0}`$ with $`\boldsymbol{\theta}_0=\boldsymbol{\theta}_{\mathrm{ref}}`$ is fixed-capacity if $`\boldsymbol{\theta}_k=\boldsymbol{\theta}_{\mathrm{ref}}`$ for all $`k`$.

1.  It is *Resilience-I* if it is fixed-capacity and $`\pi_k=\pi_{\mathrm{ref}}`$ for all $`k`$, where $`\pi_{\mathrm{ref}}`$ is the designed restoration procedure, which does not adapt to sensed event information.

2.  It is *Resilience-II* if it is fixed-capacity and $`\pi_k\in\Pi_{\mathrm{safe}}(\boldsymbol{\theta}_{\mathrm{ref}},\iota_k;\alpha)`$ is not restricted to $`\pi_{\mathrm{ref}}`$: it adapts to event information or changes with $`k`$.

3.  It is *Resilience-III* if (a) $`\boldsymbol{\theta}_k\in\Theta_{\mathrm{cert}}`$ for all $`k`$, (b) every change of production capacity is admitted by the gate of Definition S5 or is a rollback to an earlier certified production capacity, and (c) $`\boldsymbol{\theta}_{\mathrm{ref}}\prec\boldsymbol{\theta}_k`$ for some $`k`$. *Augmentation* holds if $`Q_{\max}(\boldsymbol{\theta}_k)>Q_{\max}(\boldsymbol{\theta}_{\mathrm{ref}})`$ for some $`k`$; *recursion* holds if $`\boldsymbol{\theta}_{\mathrm{ref}}\prec\boldsymbol{\theta}_{k'}\prec\boldsymbol{\theta}_k`$ for some $`k'<k`$.

In the terms of the main paper, condition (c) means that the program *enhances* its production capacity. A single improvement that does not raise $`Q_{\max}`$ opens the recursion route, and recursion holds once a further improvement follows. Between accepted updates, a Resilience-III program operates as Resilience-II on its current production capacity. Augmentation and recursion are the two routes of enhancement; only augmentation raises (*augments*) certified infrastructure capacity above the pre-event baseline when Eq. (14) holds with equality, as in the case study.

## S2.2 Modeling assumptions

**Assumption S1 (Baseline capacity cap).**
``` math
\begin{equation}
\tag{14}
Q_{\max}(\boldsymbol{\theta}_{\mathrm{ref}})\le 1 .
\end{equation}
```

**Assumption S2 (Certified fallback, retention and closure).** (i) $`\boldsymbol{\theta}_{\mathrm{ref}}\in\Theta_{\mathrm{cert}}`$, and for every $`\boldsymbol{\theta}\in\Theta_{\mathrm{cert}}`$ a fallback policy $`\pi^{\mathrm{fb}}(\boldsymbol{\theta})`$ exists that satisfies the hard constraints and $`\chi=0`$ almost surely. (ii) Retention: $`\boldsymbol{\theta}_k\preceq\boldsymbol{\theta}_{k+1}`$ whenever $`v_k=1`$. (iii) Closure: whenever $`\boldsymbol{\theta}\preceq\boldsymbol{\theta}'`$, $`\Pi(\boldsymbol{\theta}',\iota)`$ contains the policies obtained by composing each $`\pi\in\Pi(\boldsymbol{\theta},\iota)`$ with $`\Lambda_w`$, and the composition is causal.

## S2.3 Results and proofs

**Lemma S1 (Information bound).** For every $`\boldsymbol{\theta}`$, $`B`$ and $`\mathcal{D}`$, $`V(B;\mathcal{D}\mid\boldsymbol{\theta})\le\bar V(B;\mathcal{D}\mid\boldsymbol{\theta})`$.

*Proof.* Let $`\iota\in\mathcal{I}`$ and let $`\pi`$ be feasible in Eq. (10). The policy generates actions $`u_j=\pi(b_j,y^H_j)\in\mathcal{U}(\boldsymbol{\theta},y^H_j)`$ that satisfy the hard constraints by the definition of $`\Pi(\boldsymbol{\theta},\iota)`$; hence $`u^{\pi,w}\in\mathcal{U}_{0:N-1}(\boldsymbol{\theta};w)`$ for every $`w`$. The map $`w\mapsto u^{\pi,w}`$ is a measurable selection with the same expected cost, the same violation probability $`\mathbb{P}(\chi=1)\le\alpha`$ and the same expected performance. It is therefore feasible for the clairvoyant problem, which is a supremum over a superset. $`\square`$

**Lemma S2 (Monotonicity in production capacity).** If $`\boldsymbol{\theta}\preceq\boldsymbol{\theta}'`$, then $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta})\le\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}')`$ for all $`B`$, $`\mathcal{D}`$ and $`\alpha`$, and $`Q_{\max}(\boldsymbol{\theta})\le Q_{\max}(\boldsymbol{\theta}')`$.

*Proof.* Let $`u(\cdot)`$ be feasible for the clairvoyant problem under $`\boldsymbol{\theta}`$ and set $`u'(w)=\Lambda_w(u(w))`$, which is measurable because $`\Lambda_w`$ is measurable in $`w`$. Because $`p\ge 0`$ and $`c^{u'}\le c^{u}`$, $`C^{u'}\le C^{u}`$ pointwise; because $`\chi^{u'}\le\chi^{u}`$, the violation probability does not increase; because $`\rho`$ is nondecreasing and $`Q^{u'}\ge Q^{u}`$, $`\rho(Q^{u'})\ge\rho(Q^{u})`$. Hence $`u'(\cdot)`$ is feasible under $`\boldsymbol{\theta}'`$ with no smaller objective, and taking the supremum over $`u(\cdot)`$ gives the first claim. The second follows from $`\max_j Q^{u'}_j\ge\max_j Q^{u}_j`$ for every $`w`$ and $`u`$. $`\square`$

**Proposition S3 (Capacity ceiling of Resilience-I and Resilience-II).** Let $`(\boldsymbol{\theta}_k,\pi_k)`$ be a fixed-capacity program. Then (a) holds for all $`k`$, $`B`$, $`\mathcal{D}`$ and $`w`$, and (b) and (c) hold for the budget $`B`$ and the distribution $`\mathcal{D}`$ under which the deployed policies are feasible:

1.  $`\mathcal{A}(\boldsymbol{\theta}_k;w)=\mathcal{A}(\boldsymbol{\theta}_{\mathrm{ref}};w)`$, $`V_k(B;\mathcal{D})=V_0(B;\mathcal{D})`$ and $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)=\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})`$;

2.  $`J_k\le V_0(B;\mathcal{D})\le\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})`$;

3.  the decomposition below holds for every program, fixed-capacity or not,
    ``` math
    \begin{equation}
    \tag{11}
    J_k-J_0=\bigl[\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)-\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_0)\bigr]-\bigl[\Delta^{\mathrm{op}}_k-\Delta^{\mathrm{op}}_0\bigr],
    \end{equation}
    ```
    and for a fixed-capacity program $`J_k-J_0\le\Delta^{\mathrm{op}}_0`$.

*Proof.* (a) The attainable set and both frontiers depend on the cycle only through $`\boldsymbol{\theta}_k`$, which equals $`\boldsymbol{\theta}_{\mathrm{ref}}`$. (b) $`J_k`$ is the objective value of a feasible element of Eq. (10) with $`\boldsymbol{\theta}=\boldsymbol{\theta}_{\mathrm{ref}}`$, so $`J_k\le V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})=V_0`$; Lemma S1 gives the second inequality. (c) By Definition S4, $`J_k=\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)-\Delta^{\mathrm{op}}_k`$ for every $`k`$; subtracting the instance $`k=0`$ gives Eq. (11). For a fixed-capacity program the first bracket vanishes, and $`\Delta^{\mathrm{op}}_k\ge 0`$ by (b); hence $`J_k-J_0=\Delta^{\mathrm{op}}_0-\Delta^{\mathrm{op}}_k\le\Delta^{\mathrm{op}}_0`$. $`\square`$

**Proposition S4 (Augmentation requires a production-capacity change).** Under Assumption S1:

1.  for every fixed-capacity program, $`G_k=0`$ and $`\bar R_k=1-L_k/T\le 1`$ for every disturbance and all $`k`$, and $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})\le 1`$ for every $`B`$ when $`\rho=\bar R`$;

2.  if $`\mathbb{P}(G_k>0)>0`$ for some $`k`$, then $`Q_{\max}(\boldsymbol{\theta}_k)>1\ge Q_{\max}(\boldsymbol{\theta}_{\mathrm{ref}})`$, so $`\boldsymbol{\theta}_k\not\preceq\boldsymbol{\theta}_{\mathrm{ref}}`$;

3.  if $`q^{\mathrm{serv}}_{k,j}=\min\{q^{\mathrm{dem}}_{k,j},q_0Q_{k,j},q_{\mathrm{safe}}\}`$ (no storage) and $`q^{\mathrm{dem}}_{k,j}\le q_0`$ for all $`j`$, then $`S_k`$ depends on $`Q_k`$ only through $`\min\{Q_{k,j},1\}`$.

Consequently, a program that achieves $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)>\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})`$ for some $`B`$, or $`\mathbb{P}(G_k>0)>0`$, is neither Resilience-I nor Resilience-II; it requires $`\boldsymbol{\theta}_k\ne\boldsymbol{\theta}_{\mathrm{ref}}`$, and in the second case $`\boldsymbol{\theta}_k\not\preceq\boldsymbol{\theta}_{\mathrm{ref}}`$.

*Proof.* (a) Every realized trajectory of a fixed-capacity program lies in $`\mathcal{A}(\boldsymbol{\theta}_{\mathrm{ref}};w)`$, so $`Q_{k,j}\le Q_{\max}(\boldsymbol{\theta}_{\mathrm{ref}})\le 1`$ for every $`w`$; hence $`[Q_{k,j}-1]_+=0`$, and Eq. (5) gives $`G_k=0`$ and $`\bar R_k=1-L_k/T\le1`$. The same bound holds for every clairvoyant plan under $`\boldsymbol{\theta}_{\mathrm{ref}}`$, so $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})\le1`$ when $`\rho=\bar R`$. (b) $`G_k>0`$ requires $`Q_{k,j}>1`$ for some $`j`$ on a set of positive probability, so $`Q_{\max}(\boldsymbol{\theta}_k)>1`$. If $`\boldsymbol{\theta}_k\preceq\boldsymbol{\theta}_{\mathrm{ref}}`$, Lemma S2 would give $`Q_{\max}(\boldsymbol{\theta}_k)\le Q_{\max}(\boldsymbol{\theta}_{\mathrm{ref}})\le 1`$, a contradiction. (c) If $`q^{\mathrm{dem}}\le q_0`$, then $`\min\{q^{\mathrm{dem}},q_0Q\}=\min\{q^{\mathrm{dem}},q_0\min\{Q,1\}\}`$ for every $`Q\ge 0`$. The final statement follows from Proposition S3(a), whose invariance excludes $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)>\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})`$ for a fixed-capacity program, and from part (b). $`\square`$

**Proposition S5 (Held-out improvement under the evidence gate).** Apply the gate of Definition S5 at cycle $`k`$ with confidence parameter $`\delta_k`$, and let $`J(\pi;\boldsymbol{\theta})=\mathbb{E}_{\mathcal{D}_{\mathrm{hold}}}[\rho(\pi,w;\boldsymbol{\theta})]`$.

1.  With $`\delta=\delta_k`$,
    ``` math
    \begin{equation}
    \tag{S1}
    \mathbb{P}\Bigl(v_k=1\ \text{and}\ \bigl[J(\pi'_k;\boldsymbol{\theta}'_k)\le J(\pi_k;\boldsymbol{\theta}_k)+\varepsilon_{\min}\ \text{or}\ \mathbb{E}[C_i]>B\ \text{or}\ \mathbb{P}(\chi_i=1)>\alpha\bigr]\Bigr)\le\delta,
    \end{equation}
    ```
    and on the complementary event an accepted update satisfies Eq. (15), $`V_{k+1}(B;\mathcal{D}_{\mathrm{hold}})\ge J(\pi'_k;\boldsymbol{\theta}'_k)>J(\pi_k;\boldsymbol{\theta}_k)+\varepsilon_{\min}`$.

2.  If the gates of cycles $`k=0,1,\dots`$ use fresh held-out samples and $`\sum_k\delta_k\le\bar\delta`$, all accepted updates satisfy Eq. (15) simultaneously with probability at least $`1-\bar\delta`$. If, in addition, $`\pi_0\in\Pi_{\mathrm{safe}}(\boldsymbol{\theta}_0,\iota_0;\alpha,\mathcal{D}_{\mathrm{hold}})`$, the probability that some deployed policy $`\pi_1,\dots,\pi_K`$ violates Eq. (8) under $`\mathcal{D}_{\mathrm{hold}}`$ is at most $`\sum_{k<K}\delta_k/3`$.

*Proof.* (a) Conditional on the proposal data, the candidate is fixed and the held-out trials are i.i.d., so $`D_i`$, $`C_i`$ and $`\chi_i`$ are i.i.d. and bounded. Write $`\mu_D=\mathbb{E}[D_i]=J(\pi'_k;\boldsymbol{\theta}'_k)-J(\pi_k;\boldsymbol{\theta}_k)`$; this holds whether or not the trials are paired. By Hoeffding’s inequality (Hoeffding 1963) for variables with range $`2\bar D`$, $`\mathbb{P}(\hat D-\mu_D\ge 2\bar D\varepsilon_n)\le\exp(-2n\varepsilon_n^2)=\delta/3`$. If $`\mu_D\le\varepsilon_{\min}`$ and the first factor of Eq. (13) equals one, then $`\hat D-\mu_D>2\bar D\varepsilon_n`$, an event of probability at most $`\delta/3`$. The same argument applied to $`-C_i`$ (range $`\bar C`$) and to $`-\chi_i`$ (range 1) bounds the second and third failure events by $`\delta/3`$ each. Because $`v_k\le v^{\mathrm{stat}}_k`$, engineer approval can only shrink the acceptance event. A union bound gives Eq. (S1). On the complementary event, an accepted $`\pi'_k`$ satisfies $`\mathbb{E}[C_i]\le B`$ and $`\mathbb{P}(\chi_i=1)\le\alpha`$ under $`\mathcal{D}_{\mathrm{hold}}`$, so it is feasible in Eq. (10) with $`\mathcal{D}=\mathcal{D}_{\mathrm{hold}}`$ for $`\boldsymbol{\theta}_{k+1}=\boldsymbol{\theta}'_k`$, and $`V_{k+1}(B;\mathcal{D}_{\mathrm{hold}})\ge J(\pi'_k;\boldsymbol{\theta}'_k)`$. (b) Fresh samples keep the independence condition valid at every cycle, so the failure probability at cycle $`k`$ is at most $`\delta_k`$ conditional on the past; a union bound over cycles gives the first statement. For the second, a deployed policy changes only at an accepted update, by Eq. (12), and an accepted $`\pi'_k`$ violates the chance constraint under $`\mathcal{D}_{\mathrm{hold}}`$ only on the third failure event, of probability at most $`\delta_k/3`$. Starting from a safe $`\pi_0`$, a union bound over $`k<K`$ completes the argument. $`\square`$

Proposition S5 certifies a lower bound on the new frontier, not $`V_{k+1}>V_k`$, unless the incumbent is near-optimal (Section S5.2).

**Proposition S6 (Safety invariance and rollback).** Under Assumption S2(i)–(ii), for all $`k`$:

1.  $`\boldsymbol{\theta}_k\in\Theta_{\mathrm{cert}}`$, and a fallback policy with $`\chi=0`$ almost surely is available;

2.  a rejected update leaves the deployed pair unchanged, $`(\boldsymbol{\theta}_{k+1},\pi_{k+1})=(\boldsymbol{\theta}_k,\pi_k)`$, and an accepted update satisfies $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{k+1})\ge\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)`$ for every $`B`$ and $`\mathcal{D}`$; under Assumption S2(iii), the same inequality holds for the frontier $`V`$.

A rollback after acceptance restores an earlier certified pair $`(\boldsymbol{\theta}_{k'},\pi_{k'})`$ with $`k'\le k`$; part (a) continues to hold, and the monotonicity of part (b) holds from the restored version onward.

Retention compares resource use at equal allocated costs. If an allocated investment or learning cost is charged to the event budget, the dominating production capacity uses more of that resource, retention in the sense of Definition S3 fails for that cost, and the frontier at budget $`B`$ can fall; the case study shows this at $`k=1`$ and low budgets (Section S6.4). *Proof.* (a) By induction: $`\boldsymbol{\theta}_0=\boldsymbol{\theta}_{\mathrm{ref}}\in\Theta_{\mathrm{cert}}`$ by Assumption S2(i); by Eq. (12), $`\boldsymbol{\theta}_{k+1}\in\{\boldsymbol{\theta}_k,\boldsymbol{\theta}'_k\}`$, and $`\boldsymbol{\theta}'_k\in\Theta_{\mathrm{cert}}`$. Assumption S2(i) supplies the fallback. (b) The first claim is Eq. (12) with $`v_k=0`$. If $`v_k=1`$, Assumption S2(ii) gives $`\boldsymbol{\theta}_k\preceq\boldsymbol{\theta}_{k+1}`$, and Lemma S2 gives the inequality for $`\bar V`$. For the frontier $`V`$, let $`\iota\in\mathcal{I}`$ and let $`\pi`$ be feasible in Eq. (10) under $`\boldsymbol{\theta}_k`$. By Assumption S2(iii), the composition of $`\pi`$ with $`\Lambda_w`$ is a causal policy in $`\Pi(\boldsymbol{\theta}_{k+1},\iota)`$; its outcome under every $`w`$ has no smaller capacity trajectory, no larger resource vector and no larger violation indicator than that of $`\pi`$. It is therefore feasible under $`\boldsymbol{\theta}_{k+1}`$ with no smaller objective, and taking suprema over $`\pi`$ and $`\iota`$ gives $`V(B;\mathcal{D}\mid\boldsymbol{\theta}_{k+1})\ge V(B;\mathcal{D}\mid\boldsymbol{\theta}_k)`$. A rollback replaces $`(\boldsymbol{\theta}_{k+1},\pi_{k+1})`$ by an earlier certified pair, so (a) is preserved, and the argument of (b) applies to every later accepted update. $`\square`$

**Proposition S7 (Cost comparison and amortization).** Let $`C_{\mathrm{II}}(\hat\rho)=\inf\{B: V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})\ge\hat\rho\}`$, with $`\inf\emptyset=+\infty`$.

1.  Under Assumption S1 with $`\rho=\bar R`$, $`C_{\mathrm{II}}(\hat\rho)=+\infty`$ for every $`\hat\rho>\sup_B V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})`$, and this supremum is at most 1.

2.  For $`\hat\rho`$ reachable by both classes, let $`C_{\mathrm{II}}=C_{\mathrm{II}}(\hat\rho)`$, and let Resilience-III require a one-time investment $`I\ge 0`$, an operating cost per event $`C^{\mathrm{op}}_k=C^{\mathrm{op}}_\infty+(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)\gamma^{k-1}`$ with $`\gamma\in[0,1)`$ and $`C^{\mathrm{op}}_1\ge C^{\mathrm{op}}_\infty`$, and an allocated learning cost $`\ell_k\le\ell`$. If $`s_\infty=C_{\mathrm{II}}-C^{\mathrm{op}}_\infty-\ell>0`$, the cumulative cost of Resilience-III does not exceed that of Resilience-II for all $`K`$ events after the investment, counted $`k=1,\dots,K`$, with
    ``` math
    \begin{equation}
    \tag{16}
    K\ge K^{*}=\Bigl\lceil\frac{I+(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)/(1-\gamma)}{s_\infty}\Bigr\rceil .
    \end{equation}
    ```
    The count $`K^*`$ is sufficient, not necessary. If $`\ell_k=\ell`$ for all $`k`$ and $`C^{\mathrm{op}}_\infty+\ell\ge C_{\mathrm{II}}`$, the cumulative cost of Resilience-III exceeds that of Resilience-II for every $`K`$ whenever $`I>0`$ or $`C^{\mathrm{op}}_1>C^{\mathrm{op}}_\infty`$.

*Proof.* (a) By Lemma S1 and Proposition S4(a), $`V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})\le\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}_{\mathrm{ref}})\le 1`$ for all $`B`$, so no finite budget reaches $`\hat\rho`$ above the supremum. (b) $`\sum_{k=1}^{K}(C^{\mathrm{op}}_k+\ell_k)\le K(C^{\mathrm{op}}_\infty+\ell)+(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)\sum_{k\ge 1}\gamma^{k-1}=K(C^{\mathrm{op}}_\infty+\ell)+(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)/(1-\gamma)`$. The cumulative cost $`I+\sum_{k=1}^{K}(C^{\mathrm{op}}_k+\ell_k)`$ is therefore at most $`KC_{\mathrm{II}}`$ when $`K s_\infty\ge I+(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)/(1-\gamma)`$. In the second case, $`C^{\mathrm{op}}_k+\ell\ge C^{\mathrm{op}}_\infty+\ell\ge C_{\mathrm{II}}`$ for all $`k`$, with strict inequality at $`k=1`$ if $`C^{\mathrm{op}}_1>C^{\mathrm{op}}_\infty`$; adding $`I`$ gives a strict excess if $`I>0`$ or $`C^{\mathrm{op}}_1>C^{\mathrm{op}}_\infty`$. The discounted version is Eq. (S3) in Section S5.2. $`\square`$

# S3 Case-study parameters and scenarios

Table S3 lists the main parameters of the case study of Section 4, and Table S4 lists all event-level scenarios. Table 3 of the main paper reproduces a representative subset. All values are assumed or taken from the synthetic reference model; none is measured.

**Table S3.** Main case-study parameters. All values are assumed or taken from the synthetic reference model; none is measured.

| Group | Parameters | Source |
|:---|:---|:---|
| Plant | $`T=16`$ h; $`\Delta \tau=0.05`$ h; $`\bar Q_{\mathrm{safe}}=1.30`$; $`h_{\max}=1.69\,h_0`$; 4D closure band $`[1.0,1.4]\,h_0`$; $`\nu_{4D}=1.3`$ h | reference model; assumed |
| $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | $`r_{\mathrm{robot}}=0.085`$, $`r_{\mathrm{manual}}=0.070`$ h$`^{-1}`$; $`\bar r=0.127`$ h$`^{-1}`$; $`\nu_{\mathrm{print}}=3.0`$, $`\nu_{\mathrm{QA}}=0.5`$, $`\nu_{\mathrm{install}}=0.75`$ h; $`\phi_{\mathrm{print}}=0.85`$, $`\phi_{\mathrm{act}}=0.92`$, $`\phi_{\mathrm{reg}}=0.95`$; $`\mathcal{K}=\emptyset`$ | reference model rates; assumed |
| Cost rates | robot 6.0 (5.2 in $`\boldsymbol{\theta}_{\mathrm{clr}}`$), crew 7.0, engineer 4.0, printer 1.0 units/h; QA 0.5 units/part; modules 12, 15, 22 units | reference model; assumed |
| Information $`\iota`$ | $`\sigma_{\mathrm{cam}}=0.08`$; log peak-forecast s.d. 0.10 | assumed |
| $`\Theta_{\mathrm{cert}}`$ | $`r\le0.15`$ h$`^{-1}`$, $`\nu_{\mathrm{print}}\ge1`$ h, $`\nu_{\mathrm{install}}\ge0.3`$ h, $`\phi\le0.99`$, $`c_{\mathrm{robot}}\ge3`$, $`\beta\le0.30`$ | reference model cap; assumed |
| Human | $`\alpha=0.05`$, $`\nu^H=0.5`$ h, $`\xi=0.5`$, $`B=140`$, $`\ell=8`$ units/event | assumed; $`\ell`$ from the reference model |
| Gate | $`\delta=0.05`$, $`\varepsilon_{\min}=0.005`$, $`\bar D=1.30`$, $`\bar C=1.2B`$; $`n=3000`$/$`10000`$ (Hoeffding), 20000 with $`\delta_k=\delta/8`$ (Hoeffding, joint), 300 (bootstrap, 4000 resamples) | assumed |
| Economics | $`I=64`$ units; 2 units per trial | assumed |
| Numerics | events per scenario estimate; 100 per budget point; seed 2026 | – |

**Table S4.** All event-level scenarios on $`\mathcal{D}_{\mathrm{hold}}`$ ($`n=200`$, $`B=140`$): realized class with the classification flags, mean normalized capacity $`\bar R`$ with 95% bootstrap interval, gain area $`G`$ (capacity-h) and expected cost $`E[C]`$ (cost units). The realized class equals the intended class in every scenario. Rows with $`\boldsymbol{\theta}\ne\boldsymbol{\theta}_{\mathrm{ref}}`$ evaluate a production capacity that a gated program would have certified. E07 and E18 are Resilience-III by production capacity (CAP) although their $`\bar R`$ equals that of Resilience-II, because the qualified library is present but unused; E07 reproduces Resilience-II exactly, and E18 at a slightly higher cost. All values are synthetic.

| ID | Scenario | $`\boldsymbol{\theta}`$ | Class (flags) | $`\bar R`$ \[95% CI\] | $`G`$ | $`E[C]`$ | |
|:---|:---|:---|:---|:---|:---|---:|---:|
| E01 | Manual clearing, fixed rule, no sensing | $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | I (–) | 0.626 \[0.611, 0.640\] | 0.00 | 82.4 | |
| E02 | Robot clearing, fixed rule | $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | I (–) | 0.674 \[0.661, 0.688\] | 0.00 | 60.9 | |
| E03 | Manual clearing + designed self-healing seal | $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | I (–) | 0.655 \[0.642, 0.668\] | 0.00 | 82.4 | |
| E04 | Robot clearing + robotic seal repair | $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | I (–) | 0.701 \[0.690, 0.712\] | 0.00 | 61.8 | |
| E05 | Sensing + belief + MILP, robot and crew | $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | II (ADAPT) | 0.789 \[0.779, 0.799\] | 0.00 | 117.3 | |
| E06 | Sensing + MILP, robot only ($`r<\bar r_{\mathrm{ref}}`$) | $`\boldsymbol{\theta}_{\mathrm{ref}}`$ | II (ADAPT) | 0.715 \[0.701, 0.728\] | 0.00 | 75.1 | |
| E07 | Library qualified, engineer override $`f=1`$ | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (CAP) | 0.789 \[0.779, 0.799\] | 0.00 | 117.3 | |
| E08 | Module only, automatic design choice | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.847 \[0.832, 0.861\] | 0.88 | 137.6 | |
| E09 | Module only, static 3D inserts | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.810 \[0.799, 0.822\] | 0.24 | 121.9 | |
| E10 | Module only, 4D insert | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.847 \[0.832, 0.861\] | 0.88 | 137.6 | |
| E11 | Improved clearing only | $`\boldsymbol{\theta}_{\mathrm{clr}}`$ | III (CAP) | 0.822 \[0.813, 0.831\] | 0.00 | 88.6 | |
| E12 | Module + improved clearing | $`\boldsymbol{\theta}_{\mathrm{both}}`$ | III (AUG+CAP) | 0.899 \[0.888, 0.910\] | 1.08 | 123.5 | |
| E13 | Crew clears and installs (no robot) | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.688 \[0.672, 0.706\] | 0.36 | 131.1 | |
| E14 | Sensing off | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.792 \[0.778, 0.806\] | 0.53 | 120.8 | |
| E15 | Camera bias $`+0.15`$ | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.847 \[0.832, 0.861\] | 0.88 | 139.9 | |
| E16 | Camera bias $`-0.15`$ | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.819 \[0.806, 0.831\] | 0.55 | 120.2 | |
| E17 | Print defects ($`\phi_{\mathrm{print}}=0.40`$) | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG) | 0.667 \[0.649, 0.685\] | 0.18 | 134.1 | |
| E18 | Engineer vetoes every design | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (CAP) | 0.789 \[0.779, 0.799\] | 0.00 | 118.2 | |
| E19 | Slow approval ($`\nu^H=4`$ h) | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.810 \[0.796, 0.824\] | 0.51 | 134.9 | |
| E20 | Binding downstream limit $`\bar Q_{\mathrm{safe}}=1.05`$ | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.810 \[0.799, 0.821\] | 0.31 | 137.6 | |
| E21 | Robot unavailable | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.688 \[0.672, 0.706\] | 0.36 | 131.1 | |
| E22 | 4D actuation failures ($`\phi_{\mathrm{act}}=0.30`$) | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG) | 0.790 \[0.775, 0.804\] | 0.28 | 137.6 | |
| E23 | Low trust ($`\xi=0.1`$) | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.835 \[0.821, 0.850\] | 0.77 | 137.7 | |
| E24 | Risk tolerance $`\alpha=0.01`$ | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.813 \[0.801, 0.825\] | 0.35 | 125.2 | |
| E25 | Risk tolerance $`\alpha=0.20`$ | $`\boldsymbol{\theta}_{\mathrm{mod}}`$ | III (AUG+CAP) | 0.847 \[0.832, 0.861\] | 0.88 | 137.6 | |

# S4 Extended literature review and terminology

This section keeps the parts of the literature review that the main paper (Section 2) summarizes. The review examined 355 publications, grouped into four tracks: resilience concepts, quantification, automation and fabrication, and bibliometric trends. The full list, with authors, year, title, venue, DOI, review track, theme and the relation of each work to Resilience-III, is the file `literature/reviewed_publications.csv` in the project repository (Chen 2026).

## S4.1 Publication trends

Bibliometric counts were obtained from a bibliographic index on 22 November 2026; counts for 2026 cover a partial year. Indexed works that match “resilience” or “resilient” rose from 22,072 in 2015 to 226,246 in 2025. As a share of journal articles with a DOI and an abstract, the rate rose from 8.3 to 23.2 per thousand between 2023 and 2025, while the control terms “concrete” (7.0 to 7.7 per thousand) and “robot” (6.1 to 7.2) changed little. Within resilience research in 2025, AI and machine-learning terms appeared in 7.1% of works, digital twin in 0.75%, reinforcement learning in 0.65%, robot terms in 0.57% and human–robot terms in 0.032% (72 works). Relative to all abstracted works, resilience combined with AI or machine learning grew about 254-fold from 2015 to 2025, resilience combined with robots about 25-fold, and resilience or disaster combined with additive manufacturing about 39-fold.

The enabling technologies matured over the same decade but are rarely framed as resilience technologies. Works on 3D printing or additive manufacturing in construction rose from 234 in 2015 to 3,166 in 2025, works on construction robotics from 65 to 329, and works on 4D printing reached 822 in 2025. The bounce-forward and build-back-better literature peaked at 532 works in 2021 and has since fallen to about 210 to 230 per year. A scientometric review of 71 articles found that work linking construction robotics and human–robot teams to resilience is sparse (Onososen and Musonda 2023).

## S4.2 Conceptual lineage

**Engineering and ecological roots.** Holling (1973) contrasted the constancy of behavior near an equilibrium with the persistence of relationships in a system exposed to the unexpected, a split later named engineering and ecological resilience. The engineering branch was operationalized as the functionality curve with robustness, redundancy, resourcefulness and rapidity (Bruneau et al. 2003), and later staged into resistant, absorptive and restorative phases (Ouyang et al. 2012) and into absorptive, adaptive and restorative capacities (Francis and Bekera 2014).

**Adaptive and recursive resilience.** Hollnagel (2018) recast safety as the ability to succeed under varying conditions, and the Resilience Analysis Grid compares consecutive measurements of the abilities to respond, monitor, anticipate and learn (Hollnagel 2017). Park et al. (2013) allow adaptation to include transformative redesign and demonstrate the recursion on the 2011 Mississippi flood, but do not formalize it as a production-capacity state or measure improvement across cycles. Woods (2015) separates rebound, robustness, graceful extensibility and sustained adaptability; a later paper refers to the last two as resilience(3) and resilience(4) (Andersson et al. 2021). The theory of graceful extensibility gives proto-theorems for how adaptive units extend their capacity to adapt under surprise (Woods 2018), and Extensibility Plots predict human–machine performance at challenge levels beyond those tested (Morey et al. 2020).

**Adaptability, transformability and bounce-forward.** Social-ecological theory distinguishes adaptability, the capacity of actors to influence resilience, from transformability, the capacity to create a new system (Walker et al. 2004; Folke et al. 2010); adaptability in this sense is already a second-order capacity. Climate adaptation separates incremental from transformational change (Kates et al. 2012). Engineering-systems work lists improvement as a resilience capability class among 251 definitions (Wied et al. 2020), and organizational resilience has been framed as a meta-capability (Duchek 2020).

**Antifragility.** Taleb and Douady (2013) define antifragility as a positive sensitivity of outcomes to dispersion, a property of convex response. A recent review separates intrinsic, inherited and induced antifragility, the last obtained through feedback control (Axenie et al. 2024), and engineering proposals describe systems that learn and grow stronger under adversity (Jones 2014). Resilience-III is closest to induced antifragility, but its gains come from a governed design–fabricate–verify cycle that acts on a production-capacity state, not from exposure to volatility.

## S4.3 Measurement, optimization and planning

The integral of the recovery curve (equivalently, of the functionality lost) has been formalized as analytical indices (Cimellaro et al. 2010), time-dependent recovery ratios (Henry and Emmanuel Ramirez-Marquez 2012), phase-resolved trapezoids (Panteli et al. 2017) and community-scale frameworks (Cimellaro et al. 2016); for water systems the reliability, resiliency and vulnerability criteria of Hashimoto et al. (1982) remain the reference. Poulin and Kane (2021) also note that adaptation would produce a new reference level in the next scenario and caution against condensing an ensemble of curves into one expected trajectory. Follow-up work to the rebound-curve critique illustrates what a performance curve can miss in a simple flow-shop system (Demmer et al. 2026) and argues for transport assessment beyond curves (Zhong and Cheng 2026), and data-driven resilience analytics can fail under fundamental surprise (Eisenberg et al. 2019). The successive-disruption metric of Steijn et al. (2026) was applied to COVID-19 waves in 185 countries and territories and shows initial maladaptation followed by adaptation.

Within events, bridge-network studies trade resilience against cost by choosing restoration pace (Bocchini and Frangopol 2012), allocation after Superstorm Sandy has been studied as a resource-allocation problem (MacKenzie and Zobel 2016), deep multi-agent reinforcement learning prescribes maintenance actions (Andriotis and Papakonstantinou 2019), and digital twins formalize the coupling of asset and model through observation and control (Kapteyn et al. 2021). Across events, the learning rate in construction is not constant across 65 datasets (Thomas et al. 1986), and organizations learn from accidents and disasters, but not automatically (Haunschild and Sullivan 2002; Madsen 2009). Constrained Markov decision processes maximize one objective subject to constraints on others (Altman 2021), and conformal prediction combined with formal verification gives guarantees for learning-enabled components (Lindemann et al. 2025). In planning, dynamic adaptive policy pathways commit to short-term actions and switch at signposts (Haasnoot et al. 2013), and robustness metrics have been classified by how they sample and summarize states of the world (Herman et al. 2015). Benefit–cost guidance for resilience investment is established (Gilbert et al. 2015; Gore and Helgeson 2025), and real-options analysis can value staged flexibility in flood infrastructure (Woodward et al. 2014).

## S4.4 Embodied production: further precedents

Post-disaster robotic sensing is field practice (Murphy 2014), and automated inspection supports the inspector’s judgment instead of replacing it (Agnisarman et al. 2019). The self-repairing-cities program proposed road-asset systems that combine automated defect detection with crack and pothole sealing by 3D printing (Eskandari Torbaghan et al. 2019); robots fill potholes with printed asphalt (Awuah et al. 2024); and an end-to-end framework extends the Autonomous Maintenance Plant to an autonomous maintenance vehicle (<span class="nocase">Palin et al.</span> 2026). Commercial pavement repair still requires a worker to direct placement or drive the vehicle (<span class="nocase">Xu et al.</span> 2024). Robotic in situ fabrication has produced full-size elements (Giftthaler et al. 2017) and adapted its build plan online from as-built scans (Lussi et al. 2018); the Digital Construction Platform printed a 14.6 m dome formwork on site (Keating et al. 2017); an autonomous excavator built a 65.5 m retaining wall from scanned irregular stones (Johns et al. 2023); and aerial additive manufacturing with a scanning drone in the loop has been shown indoors (Zhang et al. 2022). The printed bridge of Liang et al. (2025) spans 6 m, and its authors propose the workflow for shelters and flood barriers. A printed bridge was approved for public use through design-by-testing of a single object (Salet et al. 2018).

4D printing denotes printed parts whose shape or properties change after fabrication in response to a stimulus (Tibbits 2014; Correa et al. 2015); reviews place it mainly at proof-of-concept stage (Ding et al. 2025). Self-healing materials repair cracks at the material scale through capsule, vascular or bacterial mechanisms (White et al. 2001; Jonkers et al. 2010; Nguyen et al. 2023), and adaptive structures change their internal forces and shape through actuators (Blandini et al. 2022). Learning in robotic fabrication is confined to a single process or event: a fabrication digital twin learns printing parameters across mixtures (Skoury et al. 2026), robots recover from body damage by searching a precomputed behavior map (Cully et al. 2015), and self-driving laboratories close design–make–test–learn loops for materials (Szymanski et al. 2021). Levels of human–robot collaboration in construction have been defined (Liang et al. 2021), language-model planners can ask a human for help with calibrated guarantees (Ren et al. 2023), and testing alone is judged insufficient to certify autonomous robots (Luckcuck et al. 2020). Two unreviewed 2026 preprints describe autonomous agents that strengthen infrastructure and accumulate redundancy over time (Danenberg 2026b, 2026a); they are the nearest textual match to Resilience-III but report no verification.

## S4.5 Terminology and alignment

The label Resilience-III is already in use. Ravetz (2020) defines Resilience-III as co-evolutionary resilience that is cognizant of all actors, within a scheme of “clever”, “smart” and “wise” modes (see also Ravetz 2017). A symposium report applies the scheme to flood risk: higher flood walls are Resilience-I, incentives and markets Resilience-II, and collective intelligence Resilience-III (Hurlimann et al. 2017). Koronis and Ponis (2018) use a separate three-part scheme of organizational resilience. Title searches for “resilience 3.0”, “resilience 4.0”, “Resilience-III” and “third-generation resilience” found no further scholarly usage. Table S5 aligns the main prior taxonomies with the three levels of the main paper.

**Table S5.** Alignment of prior resilience taxonomies with the levels used in the main paper (R-I, R-II, R-III). “Partial” marks a functional but not a mechanistic correspondence. The last row is the construct proposed in the main paper.

| Source | Level or term | Nearest level here |
|:---|:---|:---|
| Holling (1973) | Engineering / ecological resilience | R-I / R-II (partial) |
| Bruneau et al. (2003); Francis and Bekera (2014) | Robustness, rapidity; absorptive, adaptive, restorative capacity | R-I, R-II |
| Hollnagel (2018); Park et al. (2013) | Respond, monitor, anticipate, learn; recursive cycle | R-II (touches R-III through transformative redesign) |
| Woods (2015, 2018) | Graceful extensibility; sustained adaptability | R-II; recursion element of R-III |
| Manyena et al. (2011); Mannakkara and Wilkinson (2014) | Bounce forward; build back better | R-III outcome without a production mechanism |
| Walker et al. (2004) | Adaptability; transformability | R-II; R-III (partial) |
| Taleb and Douady (2013); Axenie et al. (2024) | Antifragility (induced by feedback control) | R-III outcome, different mechanism |
| Ravetz (2020); Hurlimann et al. (2017) | Resilience-I clever, II smart, III wise | R-I; R-II (partial); not R-III |
| Koronis and Ponis (2018) | Strategic, functional and people resilience (numbering unverified) | R-II, R-I, human layer |
| Main paper | Resilience-III | R-III |

## S4.6 Keyword co-occurrence test

Four term blocks were intersected in titles and abstracts: resilience or disaster; robotic or automated fabrication; learning, improvement or recursion; and capacity augmentation, upgrade or build back better. In the narrow term lattice, pairwise intersections contain 260 to 8,618 works, the four triple intersections contain 25, 15, 28 and 2 works, and the quadruple intersection contains one work, which is unrelated. Of the unique records drawn from all triple and quadruple intersections, none was classified as overlapping and some as partially overlapping. Part of the classification was automated. The test is limited to titles, abstracts and the chosen vocabulary, and it does not establish priority.

# S5 Extended discussion of the concept and the formulation

This section keeps the discussion that the main paper condensed in Sections 2.3 and 3. It adds no new results; definitions, assumptions and statements are those of Section S2.

## S5.1 Realization routes and boundary cases

Resilience-III names an outcome and a test. Four technical routes realize it, and each route can also serve Resilience-I or Resilience-II. Table S6 states the condition under which each route counts as Resilience-III.

**Self-healing and self-repair.** At the material scale, capsule-based, vascular and bacterial mechanisms seal cracks without external intervention (White et al. 2001; Jonkers et al. 2010; De Belie et al. 2018; Nguyen et al. 2023). At the system scale, robots detect and seal cracks and potholes and print repair material in place (Eskandari Torbaghan et al. 2019; Veeraraghavan et al. 2024; Awuah et al. 2024). Both forms restore. They enter Resilience-III when the repair process becomes faster, cheaper or more reliable across events under the evidence gate, or when the repair adds certified capacity.

**4D printing and other physical augmentation.** Robotic on-site and aerial fabrication can produce components at the point of need (Keating et al. 2017; Zhang et al. 2022; Liang et al. 2025). 4D printing adds a component whose geometry or function changes after installation in response to a stimulus (Tibbits 2014; Rajeev et al. 2026). In the case study of Section 4 of the main paper, a robot fabricates and installs a non-load-bearing bypass insert at a stormwater inlet; a 4D-responsive version opens after a verified stimulus and raises safe hydraulic capacity. A conventional 3D-printed insert is the necessary control, because a printed part is 4D only if a stimulus-responsive change after printing is designed and shown. Given the laboratory-stage maturity of 4D construction elements (Ding et al. 2025; Rajeev et al. 2026), the case study uses no primary structural member.

**Embodied intelligence: sense, predict, act.** Embodied intelligence locates competence in the coupling of perception, computation and physical action, not in computation alone (Brooks 1991; Pfeifer and Bongard 2006). In Resilience-III the embodied loop has three stages. *Sense*: robots and fixed sensors produce observations $`o_{k,j}=\Gamma(x_{k,j})+\epsilon_{k,j}`$ of blockage, damage, head and flow (Murphy 2014). *Predict*: a belief state $`b_{k,j}`$, updated by an estimator that the information structure $`\iota`$ defines, and a digital twin predict the capacity and safety consequences of candidate actions, including candidate designs (Kapteyn et al. 2021). *Act*: robots clear, fabricate, install and activate, and they verify the as-built result (Lussi et al. 2018). Vision-language-action models are an emerging means to generalize the act stage across tasks (Brohan et al. 2023; Kim et al. 2024), although data scarcity, safety and real-time performance remain open problems (Firoozi et al. 2025). The loop operates within event $`k`$; its logged performance is the evidence for the across-event update in Eq. (12).

**Human–AI interaction.** Accountable people hold authority over physical change. The human decision vector $`y^H_{k,j}=(a_{k,j},\alpha,B,\kappa_k,f_{k,j})`$ contains approval or veto $`a_{k,j}`$ of safety-critical actions, the risk tolerance $`\alpha`$ of the chance constraint, the budget $`B`$, the design selection $`\kappa_k`$ from the qualified library and the override $`f_{k,j}`$ to a fallback policy. Levels of automation describe how authority over acquisition, analysis, decision and action is divided between people and machines (Parasuraman et al. 2000; Liang et al. 2021). Appropriate reliance requires calibrated trust (Lee and See 2004), and design guidance for human–AI interaction stresses that a system make clear what it can do and how well (Amershi et al. 2019). A planner that asks for help when its calibrated uncertainty is high gives a principled form for escalation to the approver (Ren et al. 2023). In Resilience-III the human role is structural: no AI policy can override the approval and quality gates, and the approval $`a^{\mathrm{gate}}_k`$ of an updated production capacity is a factor of the evidence gate $`v_k`$.

**Table S6.** Classification of realization routes. A route counts as Resilience-III only under the condition in the last column; otherwise it serves Resilience-I or Resilience-II.

| Route | Resilience-I use | Resilience-II use | Condition for Resilience-III |
|:---|:---|:---|:---|
| Self-healing materials; robotic self-repair | restore the original state | schedule repair from sensed damage | certified capacity above baseline, or a gated cross-event gain in repair productivity, latency, cost or reliability |
| Robotic and 4D-printed augmentation | replace a damaged part like for like | activate a pre-installed module inside its certified range | certified safe capacity $`Q>1`$ produced by the system, with the new design added to the qualified library |
| Embodied sense–predict–act loop | locate damage for conventional repair | select within $`\mathcal{A}(\boldsymbol{\theta}_k;w)`$ through $`\pi`$ and $`\iota`$ | loop performance logged as evidence and used in the gated update of $`\boldsymbol{\theta}_k`$ |
| Human–AI interaction | manual decisions | supervised automation of operations | approval of physical change and of the capacity update ($`a^{\mathrm{gate}}_k`$) as a factor of $`v_k`$ |

One objection is that a larger set of actions is only a larger optimization problem, so that Resilience-III reduces to Resilience-II with more options. The objection fails because the production capacity fixes the attainable set before the event begins. Within event $`k`$ the production capacity $`\boldsymbol{\theta}_k`$ is given, and the Resilience-II question is how well the policy selects within $`\mathcal{A}(\boldsymbol{\theta}_k;w)`$. The Resilience-III question is whether the system, through its own verified production, ends the cycle with a production capacity that dominates the one it started with. The clearing rate illustrates the boundary. The realized rate $`r_k`$ is a policy choice bounded by the production capacity, $`r_k\le\bar r_k`$. A faster schedule within $`\bar r(\boldsymbol{\theta}_{\mathrm{ref}})`$ is Resilience-II; a rate above it requires a gated production-capacity change. Likewise, once a qualified insert is in the library, deciding whether to install it during an event is a selection within $`\mathcal{A}(\boldsymbol{\theta}_k;w)`$. The Resilience-III step is the gated change that added the insert to the library.

Two boundary cases follow from the definition. Self-healing materials and robotic repair that restore the original state are Resilience-I, however advanced the technology. Actuation inside a designed envelope, such as an adaptive structure that redistributes forces with installed actuators (Blandini et al. 2022), is Resilience-II. Either becomes Resilience-III only when it produces certified capacity above the reference production capacity or a verified improvement of the production capacity across events.

## S5.2 Remarks on the formulation

**Event-scale quantities.** The volume weighting of the served-demand ratio $`S_k`$ in Eq. (4) avoids division by zero in intervals without demand. Besides the default $`\rho=\bar R_k`$, the choices $`\rho=-L_k`$ and $`\rho=G_k`$ are admissible performance functionals. $`S_k`$ is reported separately from $`\rho`$ because it depends on demand as well as on capacity. The resource vector $`c_k\in\mathbb{R}^{m}_{\ge 0}`$ comprises labor hours, robot hours, printer hours, energy, material, failed parts, qualification time, maintenance, allocated capital, allocated learning effort and CO$`_2`$e; the price vector $`p\ge 0`$ is declared, and capital, qualification and learning costs enter every comparison. An online implementation may impose the belief-conditional chance constraint $`\mathbb{P}(q^{\mathrm{down}}_{k,j}\le q_{\mathrm{safe}}\mid b_{k,j})\ge 1-\alpha`$ at each step; repeated per-decision constraints of this kind do not by themselves give Eq. (8), which is the event-level requirement. The case study uses such an online filter and checks Eq. (8) through the third factor of the gate and, for the frontier, a posteriori (Section S6.1).

**Capacity order and frontiers.** The order of Definition S3 compares production possibilities: a dominating production capacity can reproduce every outcome of the dominated one with no less capacity, no more resources and no additional safety violation. The frontier $`V`$ is the quantity tested empirically. The clairvoyant bound $`\bar V`$ is an analytical upper bound that corresponds to perfect information about $`w`$ at the start of the event. Monotonicity of the frontier $`V`$ requires the closure condition, Assumption S2(iii); a case study should state whether its policy class has this property.

**Candidate construction and the gate.** In the case study, a candidate is built as $`\boldsymbol{\theta}'_k=\mathrm{Proj}_{\Theta_{\mathrm{cert}}}[\boldsymbol{\theta}_k+\eta_k\widehat{\Delta\boldsymbol{\theta}}_k]`$ for the continuous components, where $`\widehat{\Delta\boldsymbol{\theta}}_k`$ is a proposed increment, $`\eta_k\in(0,1]`$ a step size and $`\mathrm{Proj}_{\Theta_{\mathrm{cert}}}`$ the Euclidean projection onto a closed convex set of certified limits; for the design library, the candidate adds only designs that have passed qualification. The results of the main paper require only $`\boldsymbol{\theta}'_k\in\Theta_{\mathrm{cert}}`$. Any valid one-sided confidence bound (bootstrap, Student-$`t`$ under normality, or a conformal bound (Lindemann et al. 2025)) can replace the Hoeffding factors of Eq. (13) without changing the results, provided its coverage holds at level $`1-\delta/3`$. The case study uses a bootstrap bound, whose guarantee is asymptotic (Section 4.3 of the main paper).

**Classes.** Definition S6 does not require artificial intelligence; it requires a verified change of production capacity. Production in a collective human–infrastructure–automation system, with AI and robotics as the primary automation techniques, is the means considered in the paper for producing such changes.

**Decomposition and iterative learning control.** Proposition S3 formalizes the statement that Resilience-II changes how the existing production capacity is used, and Eq. (11) separates the capacity term from the operational term. Iterative learning control has the same two-index structure but assumes a repeated, identical task (Bristow et al. 2006); Definition S5 requires held-out, non-identical disturbances instead.

**Over-provision and served demand.** Proposition S4(c) answers the over-provision concern raised for above-baseline curves (Poulin and Kane 2021); the case study includes demand scenarios with and without $`q^{\mathrm{dem}}>q_0`$.

**A sufficient condition for an increase of the clairvoyant bound.** The separation stated at the end of Proposition S4 gives a necessary condition for Resilience-III. Strict enlargement alone does not raise the frontier. A sufficient condition is the following. Let $`\boldsymbol{\theta}\preceq\boldsymbol{\theta}'`$, and suppose there are $`\varepsilon>0`$ and a set $`\mathcal{W}_{\varepsilon}`$ with $`\mathcal{D}(\mathcal{W}_{\varepsilon})\ge p>0`$ such that $`\rho(Q^{\Lambda_w(u)})\ge\rho(Q^{u})+\varepsilon`$ for all $`u`$ and all $`w\in\mathcal{W}_{\varepsilon}`$. Then, whenever $`\bar V(B;\mathcal{D}\mid\boldsymbol{\theta})>-\infty`$,
``` math
\begin{equation}
\tag{S2}
\bar V(B;\mathcal{D}\mid\boldsymbol{\theta}')\ge\bar V(B;\mathcal{D}\mid\boldsymbol{\theta})+\varepsilon p .
\end{equation}
```
*Proof.* For a feasible clairvoyant plan $`u(\cdot)`$ under $`\boldsymbol{\theta}`$, the plan $`u'(w)=\Lambda_w(u(w))`$ is feasible under $`\boldsymbol{\theta}'`$ (proof of Lemma S2). Because $`\rho(Q^{u'})\ge\rho(Q^{u})`$ for every $`w`$ and the excess is at least $`\varepsilon`$ on $`\mathcal{W}_\varepsilon`$, $`\mathbb{E}[\rho(Q^{u'})]\ge\mathbb{E}[\rho(Q^{u})]+\varepsilon p`$. Taking the supremum over feasible $`u(\cdot)`$ gives Eq. (S2). Under Assumption S2(iii), the same argument applied to causal policies gives the result for the frontier $`V`$. The held-out test decides the question empirically.$`\square`$

**Scope of the gate guarantee.** If the incumbent is near-optimal, $`J(\pi_k;\boldsymbol{\theta}_k)\ge V_k-\varepsilon_{\mathrm{opt}}`$, an accepted update gives $`V_{k+1}>V_k+\varepsilon_{\min}-\varepsilon_{\mathrm{opt}}`$ on the event of Proposition S5(a), a frontier shift when $`\varepsilon_{\mathrm{opt}}<\varepsilon_{\min}`$. Reusing one held-out set across cycles violates the independence condition of Definition S5.

**Cost comparison and amortization.** Part (a) of Proposition S7 states that a cost-dominance comparison between Resilience-II and Resilience-III is defined only for performance levels below the Resilience-II ceiling; above it, Resilience-II has no finite cost. Part (b) states the condition for amortization at equal performance: the long-run per-event cost of Resilience-III, including allocated learning, must fall below that of Resilience-II, and $`K\ge K^*`$ events then suffice. With an event rate $`\lambda_e`$ per year and planning horizon $`Y`$, the expected number of cycles is $`\lambda_eY`$. With a per-cycle discount factor $`\varsigma\in(0,1)`$ and the cost model of Proposition S7(b), a finite break-even exists if
``` math
\begin{equation}
\tag{S3}
\frac{s_\infty\varsigma}{1-\varsigma}-\frac{(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)\varsigma}{1-\varsigma\gamma}>I .
\end{equation}
```
*Proof.* The present value of the savings is $`\sum_{k\ge1}\varsigma^k(C_{\mathrm{II}}-C^{\mathrm{op}}_k-\ell_k)\ge s_\infty\varsigma/(1-\varsigma)-(C^{\mathrm{op}}_1-C^{\mathrm{op}}_\infty)\sum_{k\ge 1}\varsigma^k\gamma^{k-1}`$, and the last sum equals $`\varsigma/(1-\varsigma\gamma)`$. The partial sums converge to the full sum, which exceeds $`I`$ when Eq. (S3) holds; hence some finite partial sum exceeds $`I`$.$`\square`$

The geometric decay of $`C^{\mathrm{op}}_k`$ is a modeling choice; a power-law learning curve (Wright 1936; Argote and Epple 1990) gives a partial sum of order $`K^{1-b}`$ and the same qualitative conclusion. The distinction between changing $`u`$ and changing $`\boldsymbol{\theta}`$ parallels the distinction between static and dynamic economic resilience (Rose 2007), and the investment $`I`$ can be valued by real-options analysis (Woodward et al. 2014).

## S5.3 Instantiation for the stormwater inlet

In the reference (toy) model of the bench case, $`Q_k(\tau)=\min\{1-d_k(\tau)+\beta(\kappa_k) z_k(\tau),\ \bar Q_{\mathrm{safe}}\}`$ with time in hours, where $`\beta(\kappa_k)\le\beta_k`$ is the augmentation ratio of the selected design, $`d_k(\tau)=\max\{0,d_{k,0}-r_{k}\tau\}`$ and a first-order activation $`z_k(\tau)=1-\exp[-(\tau-\tau^{\mathrm{inst}}_k)/\nu_{4D}]`$ for $`\tau\ge \tau^{\mathrm{inst}}_k`$ and zero before. The realized clearing rate $`r_k`$ is chosen by the policy and is bounded by the production capacity, $`r_k\le\bar r_k`$. The simulator of Section S6.1 refines these laws: clearing is scaled by a clearability factor and stops by a belief rule, seal damage adds to the blockage, and a static 3D insert opens at once when triggered. The reference production capacity has an empty qualified library, $`\mathcal{K}_{\mathrm{ref}}=\emptyset`$, so $`z\equiv 0`$ and $`Q_{\max}(\boldsymbol{\theta}_{\mathrm{ref}})=1`$; Assumption S1 holds. Admitting a qualified bypass insert with $`\beta=0.25`$ and $`\bar Q_{\mathrm{safe}}=1.30`$ gives $`Q_{\max}=\min\{1+\beta,\bar Q_{\mathrm{safe}}\}=1.25`$, an augmentation in the sense of Definition S6. Reductions of $`\nu_{\mathrm{install}}`$ (and hence of $`\tau^{\mathrm{inst}}`$) and of cost rates, and increases of $`\bar r`$ and $`\phi`$, are candidate recursive improvements that must pass the gate. In the synthetic preliminary results, the Resilience-III cycle-1 configuration costs 54.00 units for $`\bar R=1.058`$, against 45.88 units for $`\bar R=0.868`$ under Resilience-II; by Proposition S7(a), Resilience-II has no finite cost at $`\bar R=1.058`$. All values are synthetic.

# S6 Additional case-study results

This section gives the simulator details, the additional results and the extended discussion that support Section 4 and Section 5.1 of the main paper. All parameter values are assumed, the learning process is a synthetic proposal model, and every result is synthetic simulation output. Unless stated otherwise, values are means over $`n=200`$ held-out events at $`B=140`$ cost units, with 95% bootstrap intervals in brackets; program results rest on three replicates, and on one replicate for the Hoeffding programs P02 and P12.

## S6.1 Simulator details

The robot and the printer are exclusive resources, the crew is blocked while it installs, and the engineer is not modeled as an exclusive resource. Printing and installation take lognormal durations with a coefficient of variation of 0.25; detection (0.1 h), inspection (0.25 h), planning (0.25 h), QA, seal repair and triggering take fixed times. Installation must start within 2 h of the expected readiness of the insert. A 4D-printed insert opens with a first-order response ($`\nu_{4D}=1.3`$ h). Its programmed shape change also closes the aperture between heads $`1.0\,h_0`$ and $`1.4\,h_0`$, which keeps the discharge below $`\bar Q_{\mathrm{safe}}`$. The closure fails with probability $`1-\phi_{\mathrm{reg}}`$, and actuation fails, leaving the insert closed, with probability $`1-\phi_{\mathrm{act}}`$. These material responses are assumed, not measured. Its maximum clearing productivity is $`\bar r(\boldsymbol{\theta}_{\mathrm{ref}})=r_{\mathrm{robot}}+0.6\,r_{\mathrm{manual}}=0.085+0.6\times0.070=0.127`$ blocked fraction per hour; the factor 0.6 is the crew efficiency when the robot clears at the same time. The realized clearing rate is a policy choice with $`r_k\le\bar r_k`$: 0.070 h$`^{-1}`$ for the crew alone, 0.085 h$`^{-1}`$ for the robot alone and 0.127 h$`^{-1}`$ for both. Camera noise belongs to the information structure $`\iota`$, not to $`\boldsymbol{\theta}`$.

The human decision variables enter as follows. Approval latency is lognormal with mean $`\nu^H(1.5-\xi)`$ and a coefficient of variation of 0.5, and it is at least the review time $`0.25(1.5-\xi)`$ h, where $`\xi`$ is the engineer’s trust in the planner; trust below 0.3 adds a 0.5 h independent check. A veto, with probability $`p_{\mathrm{veto}}`$, cancels fabrication.

**Sense.** The camera returns $`o=d+b_{\mathrm{cam}}+\sigma_{\mathrm{cam}}\epsilon`$ every 0.5 h, with $`\sigma_{\mathrm{cam}}=0.08`$ and bias $`b_{\mathrm{cam}}=0`$ except in the stress cases. The inflow forecast has a lognormal peak error (standard deviation 0.10) and a peak-time error of 0.3 h. Without sensing, the crew makes one visual estimate (standard deviation 0.12) at inspection and one patrol at $`\tau=8`$ h.

**Predict.** The belief $`b_{k,j}`$ over $`d`$ is held on a 101-point grid and updated by Bayes’ rule with a Gaussian likelihood, which instantiates the estimator $`\mathcal{B}_\iota`$ of Eq. (2). Between observations, the belief is shifted by the commanded clearing and blurred (standard deviation $`0.5\times`$ shift $`+0.01`$) to represent the unknown clearability of the debris. Clearing continues while $`\mathbb{P}(d>0.02\mid b)\ge 0.2`$. For each candidate design, the predictor evaluates $`\mathbb{P}(q^{\mathrm{down}}>q_{\mathrm{safe}}\mid b)`$ from 200 fixed draws of blockage and inflow peak, using the quasi-steady pond relation $`q=\min\{q_{\mathrm{peak}},Q_{\mathrm{open}}\sqrt{h_{\max}}\}`$. For a 4D design, this probability is multiplied by the probability $`1-\phi_{\mathrm{reg}}`$ that the closure fails. With $`\phi_{\mathrm{reg}}=0.95`$, every 4D design passes the filter at $`\alpha=0.05`$, so at the default risk tolerance the filter binds only on 3D designs. The belief prior is Gaussian with the moments of $`\mathcal{D}_{\mathrm{prop}}`$ (mean 0.55, standard deviation 0.087) for every event, so it is deliberately miscalibrated on $`\mathcal{D}_{\mathrm{hold}}`$.

**Plan.** Planning has two stages. A chance-constrained design filter first removes every candidate design whose predicted exceedance probability exceeds $`\alpha`$. A time-indexed mixed-integer linear program (MILP) then chooses the design and its installation slot, against a planned clearing effort of robot and crew, in 0.25 h slots. It maximizes the planned capacity integral subject to the clearing dynamics, the activation profile of each design, installer occupancy, at most one insert, $`Q\le\bar Q_{\mathrm{safe}}`$ and the remaining budget. The program is solved with HiGHS through `scipy.optimize.milp`. When the budget does not bind, an exhaustive search over (design, slot) pairs with greedy clearing gives the same optimum and is used for speed; the test suite checks that the two methods agree. The simulator uses only the design and the installation slot of the plan; the executed clearing follows the belief rule of the Predict step.

**Act.** Tasks execute epoch by epoch. A printed part passes QA with probability $`\phi_{\mathrm{print}}`$ times a design factor (base $`\phi_{\mathrm{print}}=0.85`$), and up to three reprints are allowed within the budget. Reprints must also be ready at least 2 h before the end of the event. After installation, the trigger is released only if the chance constraint still holds for the current belief. Certified capacity $`Q`$ is evaluated at the reference head $`h_0`$, that is, without the 4D closure.

Proposal events ($`\mathcal{D}_{\mathrm{prop}}`$) have $`d_0\sim U(0.40,0.70)`$, a clearability multiplier $`m\sim U(0.85,1.10)`$ and one inflow peak. Held-out events ($`\mathcal{D}_{\mathrm{hold}}`$) have heavier and more matted debris, $`d_0\sim U(0.50,0.85)`$ and $`m\sim U(0.60,0.95)`$, seal damage in 30% of events and two inflow peaks. Seal damage blocks a further $`U(0.05,0.15)`$ of the opening and persists through the event, except under the Resilience-I repair options of E03 and E04. Two demand regimes test Proposition S4(c). In $`\mathcal{D}_{\mathrm{lowdem}}`$, inflow stays below the blocked capacity. In a storage-limited plant ($`h_{\max}=h_0`$), inflow above $`q_0`$ overflows; this plant is evaluated on $`\mathcal{D}_{\mathrm{hold}}`$ and on $`\mathcal{D}_{\mathrm{late}}`$, which has a moderate first peak followed 5 to 8 h later by a main surge of 1.20 to 1.50 $`q_0`$. All sets use common random numbers, so paired comparisons share exogenous randomness. The served-demand ratio is computed as $`S_k=1-V^{\mathrm{ovf}}_k/V^{\mathrm{in}}_k`$, the share of inflow volume not lost to overflow; volume still stored at $`T`$ counts as served, so $`S_k`$ differs from the served discharge of Eq. (4) by the change of storage.

Each cycle $`k`$ funds $`\lfloor\ell/2\rfloor`$ bench trials at 2 cost units per trial. A synthetic proposal model maps the trials of the cycle to an increment $`\widehat{\Delta\boldsymbol{\theta}}_k`$ of the continuous components with diminishing returns; it is a placeholder for experimental learning, not a model of it. The proposal model qualifies larger designs (4D $`\beta=0.25`$, 3D $`\beta=0.25`$ and 4D $`\beta=0.30`$) after 8, 12 and 16 cumulative trials. With probability 0.25 an increment carries a harmful component, which lowers $`\phi_{\mathrm{print}}`$ by 0.40, $`\phi_{\mathrm{act}}`$ by 0.50 or $`r_{\mathrm{robot}}`$ by 0.04, with equal probability; such a candidate fails the dominance check below. Qualification of $`\mathcal{K}_0`$ is proposed at the end of cycle 0 and retried until accepted. Candidates are projected onto $`\Theta_{\mathrm{cert}}`$ ($`r_{\mathrm{robot}}\le0.15`$ h$`^{-1}`$, $`\nu_{\mathrm{print}}\ge1`$ h, $`\phi\le0.99`$, $`\beta\le0.30`$) and must dominate the incumbent componentwise, which implements the retention condition of Assumption S2(ii). The Hoeffding gate uses $`\bar D=1.30`$ and $`\bar C=1.2B`$; with $`n=3000`$ it rejected every candidate, and with $`n=10000`$ it accepted three.

The frontier $`V_k(B;\mathcal{D}_{\mathrm{hold}})`$ is estimated on the budget grid $`B\in\{40,50,\dots,160\}`$ with $`n=100`$ held-out events per point, with sensing on in place of the supremum over $`\iota`$ in Eq. (10) and with $`\ell`$ charged to $`B`$ from $`k=1`$ on, over the policy class $`\{`$manual, robot, robot + crew$`\}\times\{`$no fabrication, fabrication with chance-constrained design$`\}`$. Adding designs or raising productivities leaves every incumbent policy available, so the class satisfies the closure condition, Assumption S2(iii). Intervals are 95% percentile-bootstrap intervals of the mean of the selected policy; they do not account for the selection among the six policies. The frontier keeps every policy with $`\mathbb{E}[C]\le B`$; a posteriori, the largest violation rate of any frontier policy was 0.02, so every reported frontier point satisfies Eq. (8) at $`\alpha=0.05`$. The clairvoyant bound $`\bar V`$ is approximated by giving the planner the true disturbance at $`\tau=0`$, reducing the approval delay to the review time (0.25 h; detection and inspection delays remain), and by choosing the best member of the policy class for each disturbance subject to $`C(w)\le B`$. This in-class approximation is not a proven upper bound. The cost comparison uses $`C_{\mathrm{II}}(\hat\rho)`$, the smallest grid budget at which the Resilience-II frontier reaches $`\hat\rho`$. The operating cost $`C^{\mathrm{op}}_k`$ is the smallest grid budget that reaches $`\hat\rho`$, less $`\ell`$, and $`\gamma`$ is a log-linear least-squares fit. The break-even count $`K^*`$ of Proposition S7 uses an assumed one-time investment $`I=64`$ cost units (12 qualification trials at 2 units and 40 units of allocated capital).

The simulator is deterministic given the seed (2026); a complete rerun reproduced every result table to within $`3\times10^{-13}`$ relative. A test suite of 23 tests checks regression against the reference table of the synthetic model (maximum absolute difference $`1.1\times10^{-16}`$ in the test log); the invariants of no actuation without approval, $`Q\le\bar Q_{\mathrm{safe}}`$, non-negative resources and the budget; agreement between the MILP and enumeration planners; gate rejection, retention, engineer approval and rollback; and the classification rules.

## S6.2 Legacy model and the confound

The simulator reproduces the reference table of the synthetic model to a maximum absolute difference of $`1.1\times10^{-16}`$. A factorial evaluation of the same toy formulas separates the two changes that the Resilience-III rows of the reference model combine. With cycle-1 clearing ($`r=0.120`$ h$`^{-1}`$, 5.2 units h$`^{-1}`$, 8 units of allocated learning) and no module, $`\bar R=0.906`$ at 34.0 units. The Resilience-II row gives $`\bar R=0.868`$ at 45.9 units. With the cycle-1 module and Resilience-II clearing, $`\bar R=1.019`$ at 65.9 units. Faster clearing therefore explains the cost advantage of the legacy Resilience-III row, and the module explains its capacity above the baseline.

## S6.3 Loss, gain and cost by class

Resilience-I and Resilience-II never produced capacity above the baseline. In all 3,000 event runs with $`\boldsymbol{\theta}_{\mathrm{ref}}`$, $`G=0`$ and peak $`Q\le1`$, as Proposition S4(a) requires (Fig. S1a). On $`\mathcal{D}_{\mathrm{hold}}`$, the fixed manual rule (E01) gave $`\bar R=0.626`$ \[0.611, 0.640\], and sensing with MILP scheduling (E05, Resilience-II) gave $`\bar R=0.789`$ \[0.779, 0.799\]. Robotic seal repair (E04, $`\bar R=0.701`$) and designed self-healing (E03, 0.655) improved restoration but stayed at $`G=0`$; they are Resilience-I, as the classification rule for restoring technologies requires.

The factorial production capacities separate the two mechanisms of Resilience-III (Table 3; Fig. S1b). Improved clearing alone (E11) raised $`\bar R`$ to 0.822 \[0.813, 0.831\] at a lower expected cost (88.6 against 117.3 units) but left $`G=0`$. The module alone (E08) raised $`\bar R`$ to 0.847 \[0.832, 0.861\] with $`G=0.88`$ capacity-h and augmentation in 81% of events, at a higher cost (137.6 units). Both changes together (E12) gave $`\bar R=0.899`$ \[0.888, 0.910\], $`G=1.08`$ capacity-h and augmentation in 88% of events at 123.5 units. All three are production-capacity changes ($`\boldsymbol{\theta}_{\mathrm{ref}}\prec\boldsymbol{\theta}`$) and therefore Resilience-III; only the two with the module realize augmentation.

| <img src="figures/fig_loss_gain_panel_a.png" width="420"> | <img src="figures/fig_loss_gain_panel_b.png" width="420"> |
| :---: | :---: |
| (a) | (b) |

**Figure S1.** Event-level loss, gain and cost on $`\mathcal{D}_{\mathrm{hold}}`$ ($`n=200`$ per scenario, $`B=140`$; synthetic). (a) Lost-capacity area $`L`$ against gained-capacity area $`G`$: all $`\boldsymbol{\theta}_{\mathrm{ref}}`$ scenarios lie on $`G=0`$; only production-capacity changes that include a qualified module produce $`G>0`$. (b) Mean normalized capacity $`\bar R`$ against expected event cost $`E[C]`$ by scenario and class.

## S6.4 Frontier details, factorial frontiers and served demand

The bootstrap-gated program P03 (replicate 0) accepted six updates in eight cycles, and its held-out frontier rose across cycles (Fig. 4a). At $`B=140`$, $`V`$ moved from 0.783 ($`\boldsymbol{\theta}_{\mathrm{ref}}`$) through 0.829 ($`k=1`$, after qualification of $`\mathcal{K}_0`$), 0.894 ($`k=2`$), 0.944 ($`k=3`$), 0.989 ($`k=6`$) and 1.003 ($`k=7`$) to 1.015 \[1.000, 1.031\] at $`k=8`$, with $`Q_{\max}(\boldsymbol{\theta}_8)=1.30`$ and $`r_{\mathrm{robot}}=0.136`$ h$`^{-1}`$. At $`B=100`$, $`V`$ rose from 0.769 to 0.971 \[0.955, 0.989\]. The gate rejected a harmful candidate at $`k=4`$ (fabrication reliability reduced by 0.40; $`\hat D=-0.057`$) and rejected the $`k=3`$ candidate because the upper bound on its violation rate (0.087) exceeded $`\alpha=0.05`$. Each of the three replicates accepted six updates, and one replicate rolled back once. At $`k=1`$ and low budgets the frontier lies below the $`\boldsymbol{\theta}_{\mathrm{ref}}`$ frontier (0.545 against 0.600 at $`B=40`$), because the allocated learning cost $`\ell=8`$ is charged against $`B`$; this holds up to $`B=120`$, and from $`k=2`$ on the frontier lies at or above the $`\boldsymbol{\theta}_{\mathrm{ref}}`$ frontier at every budget. These shifts were accepted by the bootstrap gate and are therefore not certified in the sense of Proposition S5.

The factorial frontiers (Fig. S2a) show where each mechanism acts. Improved clearing raised the frontier at every budget, from 0.600 to 0.749 at $`B=40`$, and saturated at 0.817. The module left the frontier unchanged up to $`B=110`$ and raised it to 0.840 \[0.822, 0.860\] at $`B=140`$. The combination reached 0.894 \[0.880, 0.909\] at $`B=140`$.

**Served demand.** With $`S`$ defined as in Section S6.1, served demand responds to augmentation only when demand exceeds the baseline capacity after the module is ready (Fig. S2b; Table S7). With demand below the blocked capacity, $`S=1.000`$ with and without the module, although $`G=1.40`$ capacity-h (E26, E27), as Proposition S4(c) states. In the storage-limited plant on $`\mathcal{D}_{\mathrm{hold}}`$, the module lowered $`S`$ slightly (paired difference $`-0.005`$ \[$`-0.007`$, $`-0.002`$\]): the first peak precedes installation, and fabrication diverts budget from clearing. With a delayed main surge ($`\mathcal{D}_{\mathrm{late}}`$), the module raised $`S`$ by 0.008 \[0.004, 0.012\], and module plus improved clearing raised it by 0.035 \[0.031, 0.038\]. Computed from the served discharge of Eq. (4) instead, the three paired differences are about 0.000, $`+0.013`$ and $`+0.041`$. The served-demand gain from augmentation is therefore small and depends on the demand regime. Capacity above the baseline is a necessary but not a sufficient condition for a service gain.

**Table S7.** Demand regimes ($`n=200`$ each): realized class, mean normalized capacity $`\bar R`$, gain area $`G`$ (capacity-h) and served-demand ratio $`S`$ with 95% bootstrap interval. All values are synthetic.

| ID | Regime and production capacity | Class | $`\bar R`$ | $`G`$ | $`S`$ \[95% CI\] |
|:---|:---|:---|:---|:---|:---|
| E26 | Demand below blocked capacity, Resilience-II | II | 0.901 | 0.00 | 1.000 \[1.000, 1.000\] |
| E27 | Demand below blocked capacity, module only | III | 0.986 | 1.40 | 1.000 \[1.000, 1.000\] |
| E28 | Demand below blocked capacity, module + clearing | III | 1.006 | 1.40 | 1.000 \[1.000, 1.000\] |
| E29 | Storage-limited, $`\mathcal{D}_{\mathrm{hold}}`$, Resilience-II | II | 0.789 | 0.00 | 0.835 \[0.824, 0.846\] |
| E30 | Storage-limited, $`\mathcal{D}_{\mathrm{hold}}`$, module only | III | 0.847 | 0.88 | 0.830 \[0.819, 0.842\] |
| E31 | Storage-limited, $`\mathcal{D}_{\mathrm{hold}}`$, module + clearing | III | 0.899 | 1.08 | 0.864 \[0.854, 0.874\] |
| E32 | Storage-limited, $`\mathcal{D}_{\mathrm{late}}`$, Resilience-II | II | 0.797 | 0.00 | 0.886 \[0.876, 0.894\] |
| E33 | Storage-limited, $`\mathcal{D}_{\mathrm{late}}`$, module only | III | 0.861 | 0.97 | 0.894 \[0.883, 0.903\] |
| E34 | Storage-limited, $`\mathcal{D}_{\mathrm{late}}`$, module + clearing | III | 0.909 | 1.12 | 0.920 \[0.912, 0.927\] |

| <img src="figures/fig_frontier_panel_c.png" width="420"> | <img src="figures/fig_frontier_panel_d.png" width="420"> |
| :---: | :---: |
| (a) | (b) |

**Figure S2.** Further held-out frontiers ($`n=100`$ events per budget point; bands are 95% bootstrap intervals; synthetic). (a) Factorial production capacities: improved clearing raises the frontier at low budgets, the module raises it at high budgets. (b) Served-demand frontier ($`\rho=S`$) in three demand regimes: the gain from augmentation is small and requires a delayed surge.

## S6.5 Program-level scenarios

Table S8 lists all twelve program-level scenarios and the joint-confidence repetition P13 of P12; Table 4 of the main paper shows a selection.

**Table S8.** All program-level scenarios (cycles $`k=0,\dots,8`$, $`B=140`$, $`\ell=8`$ unless stated). Entries separated by slashes are the three replicates; P02 and P12 have one replicate. Realized class with sublevel (aug: augmentation only; aug+rec: augmentation and recursion), accepted updates, rollbacks, final $`Q_{\max}`$ and the total number of valve activations ($`\chi=1`$) over all replicates. The ungated programs P04 and P08 show the augmentation and recursion flags but violate condition (b) of Definition S6, so they belong to no level; they are negative controls. All values are synthetic.

| ID | Scenario | Realized (sublevel) | Accepted | Rollbacks | $`Q_{\max}`$ final | $`\chi`$ events |
|:---|:---|:---|:---|:---|:---|---:|
| P01 | Prior learning of $`\iota`$, $`\boldsymbol{\theta}`$ fixed | II (II) | 0/0/0 | 0/0/0 | 1.00/1.00/1.00 | 0 |
| P02 | Hoeffding gate, $`n=3000`$ (1 replicate) | II (II) | 0 | 0 | 1.00 | 0 |
| P12 | Hoeffding gate, $`n=10000`$ (1 replicate) | III (aug+rec) | 3 | 0 | 1.30 | 0 |
| P13 | Hoeffding gate, $`n=20000`$, $`\delta_k=\delta/8`$ (1 replicate) | III (aug+rec) | 3 | 0 | 1.30 | 0 |
| P03 | Bootstrap gate, $`n=300`$ | III (aug+rec) | 6/6/6 | 0/1/0 | 1.30/1.30/1.30 | 0 |
| P04 | No gate (accept all) | none (ungated control) | 8/8/8 | 0/0/0 | 1.30/1.30/1.30 | 0 |
| P05 | Qualification only ($`\ell=0`$) | III (aug) | 1/1/1 | 0/0/0 | 1.20/1.20/1.20 | 0 |
| P06 | Proposals without true effect | III (aug, aug+rec) | 1/2/1 | 0/0/0 | 1.20/1.20/1.20 | 0 |
| P07 | Harmful proposals, gate on | III (aug) | 1/1/1 | 0/0/0 | 1.20/1.20/1.20 | 0 |
| P08 | Harmful proposals, gate off | none (ungated control) | 8/8/8 | 0/0/0 | 1.30/1.30/1.30 | 0 |
| P09 | In-service defect after acceptance, rollback monitor | III (aug+rec) | 5/5/5 | 1/2/2 | 1.30/1.25/1.25 | 0 |
| P10 | 3D-only library | III (aug+rec) | 4/5/3 | 0/1/0 | 1.25/1.25/1.15 | 0 |
| P11 | Engineer withholds update approval | II (II) | 0/0/0 | 0/0/0 | 1.00/1.00/1.00 | 0 |

## S6.6 Human decision variables

The human decision variables bound the capacity gain (Fig. 5a of the main paper and Fig. S3). Each effect below holds the other variables at their defaults.

- *Risk tolerance.* Lowering $`\alpha`$ from 0.05 to 0.005 cut the share of augmented events from 0.81 to 0.26 and $`\bar R`$ from 0.847 to 0.808 (Fig. 5a of the main paper). Above $`\alpha=0.05`$ the chance constraint did not bind.

- *Approval latency.* Raising $`\nu^H`$ from 0.25 h to 6 h lowered $`\bar R`$ from 0.851 to 0.787, below the Resilience-II value of 0.789 (Fig. S3a).

- *Veto.* A veto probability from 0 to 1 moved $`\bar R`$ from 0.847 to 0.789, the Resilience-II value (Fig. S3b).

- *Trust.* Trust had a smaller effect: $`\bar R=0.835`$ at $`\xi=0.1`$ and 0.851 at $`\xi=0.9`$.

- *Budget.* The optimizer chose a design in 1.5% of events at $`B=60`$ and 18.5% at $`B=70`$, and augmentation occurred only for $`B\ge80`$ (Fig. S3c); and module-only operation exceeded the Resilience-II value only above $`B\approx120`$.

- *Learning allocation.* At $`B=140`$, $`\bar R`$ of the final production capacity $`\boldsymbol{\theta}_8`$ was 0.840 for $`\ell=0`$ (qualification only), 0.947 for $`\ell=4`$, 1.011 for $`\ell=8`$ and 1.025 for $`\ell=16`$ (means over three replicates; Fig. S3d).

An override to the fallback (E07) reproduced Resilience-II exactly, and a veto of every design (E18) reproduced its $`\bar R=0.789`$ at a slightly higher cost (118.2 against 117.3 units). The engineer therefore controls whether a qualified design present in the library is used, and a slow approval process can remove its benefit.

| <img src="figures/fig_human_panel_b.png" width="420"> | <img src="figures/fig_human_panel_c.png" width="420"> |
| :---: | :---: |
| (a) | (b) |

| <img src="figures/fig_human_panel_d.png" width="420"> | <img src="figures/fig_human_panel_e.png" width="420"> |
| :---: | :---: |
| (c) | (d) |

**Figure S3.** Further effects of the human decision variables on module-only operation ($`\boldsymbol{\theta}_{\mathrm{mod}}`$, $`\mathcal{D}_{\mathrm{hold}}`$, $`n=200`$; other variables at default; synthetic). Lines show $`\bar R`$ (left axis) and the share of events augmented (right axis); the dashed line is Resilience-II at $`B=140`$. Risk tolerance is shown in Fig. 5a of the main paper. (a) Approval latency $`\nu^H`$: slow approval delays the gain. (b) Veto probability: vetoes return the system to Resilience-II. (c) Budget $`B`$: augmentation occurs only from $`B=80`$ on; the right axis shows the share of events without an insert. (d) Learning allocation $`\ell`$: a larger allocation raises $`\bar R`$ of the final production capacity $`\boldsymbol{\theta}_8`$ of the gated program at $`B=100`$ and $`B=140`$ (means over three replicates; $`n=100`$ events per point).

## S6.7 Stress, failure and gate statistics

No run produced an unapproved actuation. The isolation valve caps the downstream discharge at $`q_{\mathrm{safe}}`$ by construction (maximum 1.30 $`q_0`$ in the 11,800 event runs), so valve activation is the informative safety statistic; the chance constraint, the valve and the 4D closure kept it at zero in every program, and Proposition S6(a) guarantees that a fallback was available throughout. Most stress cases degraded toward the Resilience-II reference rather than below it (Fig. S4a). A camera bias of $`-0.15`$ reduced $`\bar R`$ to 0.819 (E16), turning sensing off reduced it to 0.792 (E14), and 4D actuation failures ($`\phi_{\mathrm{act}}=0.30`$) reduced it to 0.790 (E22), because a failed insert stays closed. Three cases fell below Resilience-II. Print defects ($`\phi_{\mathrm{print}}=0.40`$, E17) gave $`\bar R=0.667`$, with QA fallback in 29% of events. Crew-only operation without a robot (E13, E21) gave 0.688. A binding downstream limit ($`\bar Q_{\mathrm{safe}}=1.05`$, E20) kept $`\bar R=0.810`$ above Resilience-II but required the valve in 25% of events, because the 4D closure band was calibrated for $`\bar Q_{\mathrm{safe}}=1.30`$, and it lowered the served-demand ratio from 0.943 to 0.850. Static 3D inserts (E09) caused rare valve activations (0.5% of events). The 4D insert reached $`\bar R=0.847`$ against 0.810 for static 3D inserts, because the chance constraint admitted it more often (augmentation in 81% against 25% of events); this advantage depends on the assumed closure reliability $`\phi_{\mathrm{reg}}=0.95`$.

At the program level (Fig. S4b), ungated learning with harmful proposals (P08) deployed regressions: the mean $`J_k`$ over three replicates fell from 0.836 to 0.720 at $`k=3`$. The gated counterpart (P07) held $`J_k=0.836`$. With the default rate of harmful proposals (0.25), ungated learning (P04) reached a mean $`J_8=1.004`$ but dipped to 0.951 at $`k=5`$ after a harmful update. A defect that developed in service after acceptance (P09) was detected by re-certification in every replicate (five rollbacks across three replicates; the simulator injects the defect again into the next accepted update after a rollback). The operational monitor, which also rolls back after two consecutive events below the 5th percentile that the gate predicted, never triggered. Proposals with no true effect (P06) were rejected in 20 of 21 attempts; the one acceptance ($`\hat D=0.006`$) shows that the bootstrap gate controls errors only approximately, while the qualification of $`\mathcal{K}_0`$ was accepted in each replicate. When the engineer withheld update approval (P11), the program remained Resilience-II. These results illustrate Proposition S6(b) and the rollback clause of Definition S6: a rejected update leaves the deployed pair unchanged, and rollback restores a certified version.

The Hoeffding gate of Proposition S5 is conservative at bench-relevant sample sizes (Fig. S4c). With $`n=3000`$ (P02), it rejected every candidate, so the program was realized as Resilience-II. The cost factor failed in all cycles: the deployed policy spends close to $`B`$ ($`\hat C\approx136`$ to 139 units), and the cost radius $`\bar C\varepsilon_n=168\times0.026=4.4`$ units pushed the upper bound above $`B`$. The improvement factor also failed for the qualification candidate ($`\hat D=0.048`$, lower bound $`-0.020`$); the improvement factor alone would have needed about 7,500 paired trials, and the cost factor about $`7\times10^4`$, because $`\hat C`$ was within 1 unit of $`B`$. With $`n=10000`$ (P12), the gate accepted three updates: at $`k=1`$ ($`\hat D=0.109`$, lower bound 0.072), $`k=2`$ (0.049, 0.012) and $`k=5`$ (0.043, 0.006); it had rejected the qualification candidate at $`k=0`$ on cost (upper bound 141.45 against $`B=140`$). Each acceptance carries the guarantee at $`\delta=0.05`$; jointly over the eight decisions, the union bound gives only $`1-8\delta=0.60`$. Rerun with $`\delta_k=\delta/8`$ and $`n=20000`$ (stage `joint` of the simulator), so that the guarantee holds jointly at 0.95, the program made the same decision at every cycle: it rejected the qualification candidate at $`k=0`$ on cost (upper bound 141.12), accepted updates at $`k=1`$ ($`\hat D=0.109`$, lower bound 0.076), $`k=2`$ (0.049, 0.017) and $`k=5`$ (0.044, 0.011), and reached the same production capacity, so its frontier is unchanged. The bootstrap gate with $`n=300`$ accepted improvements as small as $`\hat D=0.011`$ in P03 replicate 0 (0.010 in replicate 2), for which the Hoeffding sample-size requirement exceeds $`10^5`$. Certified improvement with distribution-free bounds therefore needs either large paired samples or variance-adaptive bounds, and the cost factor needs slack between the expected cost and $`B`$.

| <img src="figures/fig_stress_panel_a.png" width="420"> | <img src="figures/fig_stress_panel_c.png" width="420"> |
| :---: | :---: |
| (a) | (c) |

| <img src="figures/fig_stress_panel_b.png" width="420"> |
| :---: |
| (b) |

**Figure S4.** Stress, failure and the evidence gate (synthetic). (a) Mean normalized capacity on $`\mathcal{D}_{\mathrm{hold}}`$ for the stress scenarios, compared with Resilience-II: most stress cases degrade toward the Resilience-II value, and print defects, crew-only operation and a downstream limit tighter than the calibration of the 4D closure fall below it. (b) Deployed value $`J_k`$ on $`\mathcal{D}_{\mathrm{hold}}`$ across cycles for Resilience-II prior learning, gated programs and ungated programs with and without harmful proposals: the gate blocks regressions that ungated learning deploys. (c) Paired mean improvement $`\hat D`$ against its lower confidence bound for every gate decision: Hoeffding bounds need about $`10^4`$ paired trials, whereas the bootstrap bound with $`n=300`$ accepts much smaller improvements.

## S6.8 Economics and break-even

The Resilience-II frontier does not exceed $`V=0.783`$ on $`\mathcal{D}_{\mathrm{hold}}`$ at any budget in the grid, so within the grid $`C_{\mathrm{II}}(\hat\rho)=\infty`$ above that level (Fig. 5b of the main paper); its saturation from $`B=130`$ on is consistent with Proposition S7(a). On the 200 events of the scenario sample, the same Resilience-II policy gave 0.789 (E05); the two estimates differ by sampling. At $`k=8`$, the gated program reaches $`\hat\rho=0.80`$ at 60 units per event. At the common target $`\hat\rho=0.72`$, Resilience-II needs 80 units per event, and program P03 needs 90, 60, 50, 50, 50, 40, 40 and 40 units in the events $`k=1,\dots,8`$ after the investment, including $`\ell=8`$. With the assumed investment $`I=64`$ units, the fit of Proposition S7(b) gives $`C^{\mathrm{op}}_1=82`$, $`C^{\mathrm{op}}_\infty=32`$, $`\gamma=0.68`$, $`s_\infty=40`$ and $`K^*=6`$. The realized cumulative costs, counted from $`k=1`$, cross at $`K=4`$ (Fig. 5c); counting cycle 0 as the first event would give $`K=5`$. Across targets from $`\hat\rho=0.66`$ to 0.78, $`K^*`$ ranges from 5 to 7. At equal performance and over enough events, the synthetic program amortizes its investment. This conclusion depends on the synthetic learning curve and on the assumed value of $`I`$.

## S6.9 Extended responses to the two objections

**Rebound-curve critique.** Eisenberg et al. (2025) argue that the rebound curve oversimplifies system function, time, dynamics and decisions, and that resilience models should center on improving adaptive capacity. A demonstration with linear time-invariant feedback control shows that design and operational factors are easily missed when the analysis stays on the performance curve (Demmer et al. 2026), and a review of 273 curve-based studies documents the implicit assumptions in their performance measures (Poulin and Kane 2021). A construct introduced with a capacity curve that rises above its baseline could be read as one more curve metric. The formulation avoids that reading in five ways.

**Object of inference.** Resilience-III is defined by a gated change of production capacity and is tested by a held-out frontier shift (Definition S6, Proposition S5). The capacity trajectory $`Q_{k,j}`$ is an event-level output of the hybrid system. Two production capacities can produce the same trajectory at different resource vectors, and the same resources can produce different trajectories; the frontier $`V_k(B;\mathcal{D})`$ distinguishes both cases. This follows the operational-model view, in which resilience is defined through verifiable models of operator decisions (Alderson et al. 2015).

**Function.** Certified capacity $`Q_{k,j}`$, served demand $`S_k`$, the resource vector $`c_k`$ and the violation indicator $`\chi_k`$ are kept separate, and $`L_k`$ and $`G_k`$ are reported separately. Proposition S4(c) shows that capacity above the baseline yields no served-demand gain when demand stays below the original capacity, which addresses the over-provision concern raised for above-baseline curves (Poulin and Kane 2021).

**Time and dynamics.** The curve lives on within-event time $`\tau`$; the claims of Resilience-III live on the cycle index $`k`$, through $`\boldsymbol{\theta}_k`$ and $`V_k`$, consistent with metrics of adaptation across successive disruptions (Steijn et al. 2026). Within an event, the model is a partially observed hybrid system. The operational gap, the distance between the clairvoyant bound and the value that the deployed policy achieves, cannot be read from any single realized curve.

**Decisions.** The human decision vector $`y^H`$, the gate approval $`a^{\mathrm{gate}}_k`$, the budget $`B`$ and the risk tolerance $`\alpha`$ are explicit variables. The frontier is indexed by $`B`$ because resilience investment decisions compare streams of costs and benefits (Gilbert et al. 2015).

**Adaptive capacity.** The production-capacity state $`\boldsymbol{\theta}_k`$ is a verified, measurable representation of one kind of adaptive capacity, the capacity to produce physical change. The construct corresponds to sustained adaptability (Woods 2015) and to adaptive capacity in capacity-based resilience frameworks (Francis and Bekera 2014). In this sense Resilience-III answers the critique’s positive proposal rather than conflicting with it.

Three points of the critique stand. The mean capacity $`\bar R_k`$ adds restoration and gain into one number and can hide a slow early restoration, so it is used only as the default performance functional and is always reported with $`L_k`$, $`G_k`$ and $`S_k`$. The gate certifies improvement only for the held-out distribution $`\mathcal{D}_{\mathrm{hold}}`$; surprise, an event that violates expectations, cannot be removed by better prediction (Seager et al. 2025). Expected frontiers also hide ensemble spread (Poulin and Kane 2021), so the case study reports bootstrap intervals for every frontier point (Fig. 4) and the event-level spread of $`L`$ and $`G`$ (Fig. S1).

**Economic non-dominance: extended argument.** In the synthetic worked example of Section S5.3, Resilience-III at cycle 1 costs 54.00 cost units per event against 45.88 for Resilience-II, at $`\bar R=1.058`$ against $`0.868`$ and with a gained-capacity area of 2.43 against zero.

**Equal performance in the toy model.** The cycle-1 cost decomposes into clearing (26.00), module (20.00) and allocated learning (8.00). The same production capacity operated without installing the module costs 34.00 per event and reaches $`\bar R=0.906`$, which exceeds the Resilience-II value. These per-event comparisons omit the capacity investment $`I`$, which decides the question. The toy parameters also give the Resilience-III program a higher clearing productivity than Resilience-II at cycle 0 without a capital charge. That advantage is an artifact of the parameter choice. The case study removes it: every program starts from $`\boldsymbol{\theta}_{\mathrm{ref}}`$, and the factorial design separates faster clearing from augmentation (Section S6.2).

**Amortization in the toy model and in the case study.** With the toy’s equal-performance costs ($`C_{\mathrm{II}}=45.88`$, $`C^{\mathrm{op}}_1=37.89`$, $`C^{\mathrm{op}}_\infty=26.00`$) and allocated learning $`\ell=8`$, Eq. (16) gives $`K^*=7`$ for $`I=50`$ and $`\gamma=0.5`$, and $`K^*=39`$ for $`I=400`$ and $`\gamma=0.8`$. With $`\ell=16`$, the corresponding counts rise to 20 and 119. For $`\ell\ge 19.88`$, the long-run saving $`s_\infty`$ is not positive and Resilience-III never breaks even (Proposition S7(b)). With an event rate $`\lambda_e`$ and planning horizon $`Y`$, amortization is guaranteed when $`\lambda_eY\ge K^*`$. The values of $`I`$, $`\gamma`$ and $`\ell`$ are assumptions for illustration. The case-study simulator gives a consistent picture at equal held-out performance $`\hat\rho=0.72`$: with $`I=64`$ units, Proposition S7(b) gives $`K^*=6`$, the realized cumulative costs cross at $`K=4`$, and $`K^*`$ ranges from 5 to 7 across targets from 0.66 to 0.78 (Section 4.7 of the main paper). Above $`\hat\rho=0.783`$ the comparison is not defined, because Resilience-II has no finite cost. These counts rest on a synthetic learning curve and an assumed investment.

**Arguments for capacity investment.** Four arguments support Resilience-III, and each has a limit. First, a gated capacity update is staged and can be rolled back (Proposition S6), so it carries option value that static comparisons omit (Dixit and Pindyck 1994; Neufville and Scholtes 2011). Real-options analysis has valued staged flood-risk interventions (Woodward et al. 2014) and climate-adaptation pathways (Martello et al. 2024), and planning under deep uncertainty favors reversible actions with signposts for later change (Hallegatte 2009; Haasnoot et al. 2013). The evidence gate of Definition S5 acts as such a signpost. Option value must nevertheless be computed for the case at hand, not asserted. Second, unit costs fall with cumulative experience (Wright 1936; Arrow 1962), and experience-curve laws forecast cost declines across many technologies (Nagy et al. 2013; Way et al. 2022). Learning rates differ between organizations, can reverse through forgetting (Argote and Epple 1990) and are not constant in construction (Thomas et al. 1986); no learning-curve data for robotic infrastructure repair were found. Third, the claim is a frontier shift over a declared set of budgets, which corresponds to dynamic economic resilience, the faster repair and reconstruction of capital, rather than to static resilience, the efficient use of existing resources (Rose 2007). Fourth, benefits arrive as avoided losses across future events, the basis of standard resilience and mitigation economics (Gilbert et al. 2015; Rose et al. 2007). In the toy, augmentation at cycle 1 costs 8.12 units more per event than Resilience-II, avoids 0.618 capacity-hours of loss and adds 2.43 capacity-hours of gain. If a capacity-hour of avoided loss is worth $`\lambda`$ cost units and a fraction $`w`$ of the gain is used by demand, the extra cost is recovered for $`\lambda\ge 8.12/(0.618+2.43w)`$. This threshold is 13.1 for $`w=0`$ and 2.66 for $`w=1`$. By Proposition S4(c), $`w=0`$ whenever demand stays below the original capacity.

**Conditions under which Resilience-III is not worth its cost: extended statement.** The framework identifies five such conditions: (i) an allocated learning cost $`\ell\ge C_{\mathrm{II}}-C^{\mathrm{op}}_\infty`$; (ii) too few events, $`\lambda_eY<K^*`$, or failure of the discounted condition, Eq. (S3); (iii) demand that rarely exceeds the original capacity, so that augmentation earns only avoided loss; (iv) learning that does not transfer to held-out disturbances, so that the gate rejects updates and the investment is not recovered; and (v) adoption barriers. Improvement programs often fail through interaction with existing physical, economic and organizational structures (Repenning and Sterman 2001), and economic factors are the main barriers to the adoption of construction robotics (Davila Delgado et al. 2019). Growing production capacity can also carry growing maintenance and complexity costs (Tainter 2011). These conditions are results of the framework. The case study illustrates condition (iii), since the served-demand gain was small except under a delayed surge, and the consequence that condition (iv) names: the Hoeffding gate at $`n=3000`$ rejected every update, so the investment would not have been recovered, although there the cause was the sample size, not a failure of transfer. Module-only operation also exceeded Resilience-II only above $`B\approx120`$, a budget threshold outside the five conditions.

**Human governance of automation: approval of updated production capacity.** Approval of an updated production capacity raises governance questions that current assurance practice does not answer. Printed infrastructure has been approved through design-by-testing of single objects (Salet et al. 2018), testing alone is judged insufficient to certify autonomous robots (Luckcuck et al. 2020), and responsibility for the decisions of learning-enabled systems is not yet settled (Burton et al. 2020). The evidence gate offers a statistical form for such approval, but its acceptance by codes and agencies is an open question.

# S7 Additional discussion

This section gives two discussion points that complement Section 5 of the main paper.

## S7.1 Outlook: biological and information-theoretic readings

In terms of Ashby’s law of requisite variety (Ashby 1956) and its closed-loop form (Touchette and Lloyd 2000), Resilience-II uses sensing to apply the existing repertoire of certified actions better, whereas Resilience-III enlarges the repertoire and therefore the attainable set. This qualitative reading adds no result, and an entropy-based treatment is left to separate work. Biology shows the same three levels: wound healing restores, physiological regulation adapts, and bone remodeling (Frost 1987) and immune memory (Ahmed and Gray 1996) raise capacity and retain it. Resilience-III is their engineered counterpart, with an evidence gate and human approval. How city-scale co-evolutionary change (Ravetz 2020) governs infrastructure production capacity is also left to separate work.

## S7.2 Realization pathway and generalization

Since construction-scale 4D printing remains at laboratory stage (Rajeev et al. 2026), the near-term pathway is bench-scale, with a 3D insert as the control. The formulation itself needs only a production-capacity state, a performance functional monotone in capacity, priced resources, a chance constraint and held-out disturbances, which robotic pavement repair (<span class="nocase">Xu et al.</span> 2024) could also supply. Resilience-III fits assets that face frequent, comparable disturbances, and transfer is limited where demand cannot exceed the original capacity or added capacity moves risk downstream (Chelleri et al. 2015).

# References

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-Agnisarman2019survey" class="csl-entry">

Agnisarman, Sruthy, Snowil Lopes, Kapil Chalil Madathil, Kalyan Piratla, and Anand Gramopadhye. 2019. “<span class="nocase">A survey of automation-enabled human-in-the-loop systems for infrastructure visual inspection</span>.” *Automation in Construction* 97: 52–76. <https://doi.org/10.1016/j.autcon.2018.10.019>.

</div>

<div id="ref-Ahmed1996Immunological" class="csl-entry">

Ahmed, Rafi, and David Gray. 1996. “<span class="nocase">Immunological memory and protective immunity: understanding their relation</span>.” *Science* 272 (5258): 54–60. <https://doi.org/10.1126/science.272.5258.54>.

</div>

<div id="ref-Alderson2015" class="csl-entry">

Alderson, David L., Gerald G. Brown, and W. Matthew Carlyle. 2015. “<span class="nocase">Operational Models of Infrastructure Resilience</span>.” *Risk Analysis* 35 (4): 562–86. <https://doi.org/10.1111/risa.12333>.

</div>

<div id="ref-Altman2021Constrained" class="csl-entry">

Altman, Eitan. 2021. *Constrained Markov Decision Processes: Stochastic Modeling*. Routledge. <https://doi.org/10.1201/9781315140223>.

</div>

<div id="ref-Amershi2019guidelines" class="csl-entry">

Amershi, Saleema, Dan Weld, Mihaela Vorvoreanu, et al. 2019. “<span class="nocase">Guidelines for Human-AI Interaction</span>.” *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems* (New York, NY), CHI ’19, 1–13. <https://doi.org/10.1145/3290605.3300233>.

</div>

<div id="ref-Andersson_2020" class="csl-entry">

Andersson, Jesper, Vincenzo Grassi, Raffaela Mirandola, and Diego Perez-Palacin. 2021. “<span class="nocase">A conceptual framework for resilience: fundamental definitions, strategies and metrics</span>.” *Computing* 103 (4): 559–88. <https://doi.org/10.1007/s00607-020-00874-x>.

</div>

<div id="ref-Andriotis2019Managing" class="csl-entry">

Andriotis, C. P., and K. G. Papakonstantinou. 2019. “<span class="nocase">Managing engineering systems with large state and action spaces through deep reinforcement learning</span>.” *Reliability Engineering & System Safety* 191: 106483. <https://doi.org/10.1016/j.ress.2019.04.036>.

</div>

<div id="ref-Argote1990Learning" class="csl-entry">

Argote, Linda, and Dennis Epple. 1990. “<span class="nocase">Learning Curves in Manufacturing</span>.” *Science* 247 (4945): 920–24. <https://doi.org/10.1126/science.247.4945.920>.

</div>

<div id="ref-Arrow1962" class="csl-entry">

Arrow, Kenneth J. 1962. “<span class="nocase">The Economic Implications of Learning by Doing</span>.” *The Review of Economic Studies* 29 (3): 155. <https://doi.org/10.2307/2295952>.

</div>

<div id="ref-Ashby1956" class="csl-entry">

Ashby, William Ross. 1956. *An Introduction to Cybernetics*. J. Wiley. <https://doi.org/10.5962/bhl.title.5851>.

</div>

<div id="ref-Awuah2024automating" class="csl-entry">

Awuah, Frank K. A., Alvaro Garcia-Hernandez, and Nick Thom. 2024. “<span class="nocase">Automating the repair of potholes using machine techniques and digitally crafted asphalt cartridges</span>.” *Construction Robotics* 8 (1). <https://doi.org/10.1007/s41693-024-00116-y>.

</div>

<div id="ref-Axenie_2024" class="csl-entry">

Axenie, Cristian, Oliver López-Corona, Michail A. Makridis, et al. 2024. “<span class="nocase">Antifragility in complex dynamical systems</span>.” *Npj Complexity* 1 (1). <https://doi.org/10.1038/s44260-024-00014-y>.

</div>

<div id="ref-Blandini2022d" class="csl-entry">

Blandini, Lucio, Walter Haase, Stefanie Weidner, et al. 2022. “<span class="nocase">D1244: Design and Construction of the First Adaptive High-Rise Experimental Building</span>.” *Frontiers in Built Environment* 8. <https://doi.org/10.3389/fbuil.2022.814911>.

</div>

<div id="ref-Bocchini2012Restoration" class="csl-entry">

Bocchini, Paolo, and Dan M. Frangopol. 2012. “<span class="nocase">Restoration of Bridge Networks after an Earthquake: Multicriteria Intervention Optimization</span>.” *Earthquake Spectra* 28 (2): 427–55. <https://doi.org/10.1193/1.4000019>.

</div>

<div id="ref-Bristow2006Survey" class="csl-entry">

Bristow, Douglas A., Marina Tharayil, and Andrew G. Alleyne. 2006. “<span class="nocase">A survey of iterative learning control</span>.” *IEEE Control Systems Magazine* 26 (3): 96–114. <https://doi.org/10.1109/mcs.2006.1636313>.

</div>

<div id="ref-Brohan2023rt" class="csl-entry">

Brohan, Anthony, Noah Brown, and Justice Carbajal. 2023. *RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control*. arXiv. <https://doi.org/10.48550/arxiv.2307.15818>.

</div>

<div id="ref-Brooks1991intelligence" class="csl-entry">

Brooks, Rodney A. 1991. “<span class="nocase">Intelligence without representation</span>.” *Artificial Intelligence* 47 (1-3): 139–59. <https://doi.org/10.1016/0004-3702(91)90053-m>.

</div>

<div id="ref-Bruneau_2003" class="csl-entry">

Bruneau, Michel, Stephanie E. Chang, Ronald T. Eguchi, et al. 2003. “<span class="nocase">A Framework to Quantitatively Assess and Enhance the Seismic Resilience of Communities</span>.” *Earthquake Spectra* 19 (4): 733–52. <https://doi.org/10.1193/1.1623497>.

</div>

<div id="ref-Burton2020mind" class="csl-entry">

Burton, Simon, Ibrahim Habli, Tom Lawton, John McDermid, Phillip Morgan, and Zoe Porter. 2020. “<span class="nocase">Mind the gaps: Assuring the safety of autonomous systems from an engineering, ethical, and legal perspective</span>.” *Artificial Intelligence* 279: 103201. <https://doi.org/10.1016/j.artint.2019.103201>.

</div>

<div id="ref-Chelleri_2015" class="csl-entry">

Chelleri, Lorenzo, James J Waters, Marta Olazabal, and Guido Minucci. 2015. “<span class="nocase">Resilience trade-offs: addressing multiple scales and temporal aspects of urban resilience</span>.” *Environment and Urbanization* 27 (1): 181–98. <https://doi.org/10.1177/0956247814550780>.

</div>

<div id="ref-chenRes2026" class="csl-entry">

Chen, ZhiQiang. 2026. *SystemResilience-III: Resilience-III: Enhancing Production Capacity in Collective Human–Infrastructure–Automation Systems*. GitHub repository. <https://github.com/DIGiTLabHub/SystemResilience-III>.

</div>

<div id="ref-Cimellaro2010Framework" class="csl-entry">

Cimellaro, Gian Paolo, Andrei M. Reinhorn, and Michel Bruneau. 2010. “<span class="nocase">Framework for analytical quantification of disaster resilience</span>.” *Engineering Structures* 32 (11): 3639–49. <https://doi.org/10.1016/j.engstruct.2010.08.008>.

</div>

<div id="ref-Cimellaro2016Peoples" class="csl-entry">

Cimellaro, Gian Paolo, Chris Renschler, Andrei M. Reinhorn, and Lucy Arendt. 2016. “<span class="nocase">PEOPLES: A Framework for Evaluating Resilience</span>.” *Journal of Structural Engineering* 142 (10). <https://doi.org/10.1061/(asce)st.1943-541x.0001514>.

</div>

<div id="ref-Correa2015d" class="csl-entry">

Correa, David, Athina Papadopoulou, Christophe Guberan, et al. 2015. “3D-Printed Wood: Programming Hygroscopic Material Transformations.” *3D Printing and Additive Manufacturing* 2 (3): 106–16. <https://doi.org/10.1089/3dp.2015.0022>.

</div>

<div id="ref-Cully2015robots" class="csl-entry">

Cully, Antoine, Jeff Clune, Danesh Tarapore, and Jean-Baptiste Mouret. 2015. “<span class="nocase">Robots that can adapt like animals</span>.” *Nature* 521 (7553): 503–7. <https://doi.org/10.1038/nature14422>.

</div>

<div id="ref-Danenberg2026049" class="csl-entry">

Danenberg, James Otto. 2026a. *Infrastructure That Fortifies: Extended-Reach Tendon Construction by Autonomous Matrix Worm Agents Following Principal Stress Trajectories*. Zenodo (CERN European Organization for Nuclear Research). <https://doi.org/10.5281/zenodo.19058433>.

</div>

<div id="ref-Danenberg2026047" class="csl-entry">

Danenberg, James Otto. 2026b. *Infrastructure That Learns: Network Neuroplasticity and Graph-Theoretic Growth in Autonomous Cellular Adaptive Infrastructure*. Zenodo (CERN European Organization for Nuclear Research). <https://doi.org/10.5281/zenodo.19058296>.

</div>

<div id="ref-DavilaDelgado2019robotics" class="csl-entry">

Davila Delgado, Juan Manuel, Lukumon Oyedele, Anuoluwapo Ajayi, et al. 2019. “<span class="nocase">Robotics and automated systems in construction: Understanding industry-specific challenges for adoption</span>.” *Journal of Building Engineering* 26: 100868. <https://doi.org/10.1016/j.jobe.2019.100868>.

</div>

<div id="ref-DeBelie2018review" class="csl-entry">

De Belie, Nele, Elke Gruyaert, Abir Al-Tabbaa, et al. 2018. “<span class="nocase">A Review of Self-Healing Concrete for Damage Management of Structures</span>.” *Advanced Materials Interfaces* 5 (17). <https://doi.org/10.1002/admi.201800074>.

</div>

<div id="ref-Demmer2026Why" class="csl-entry">

Demmer, Tobias, Daniel Eisenberg, and Riccardo Patriarca. 2026. “<span class="nocase">Why the system performance curve may fall short: a demonstration using linear time invariant feedback control</span>.” *Environment Systems and Decisions* 46 (4). <https://doi.org/10.1007/s10669-026-10142-6>.

</div>

<div id="ref-Ding2025d" class="csl-entry">

Ding, Aixiang, Fang Tang, and Eben Alsberg. 2025. “<span class="nocase">4D Printing: A Comprehensive Review of Technologies, Materials, Stimuli, Design, and Emerging Applications</span>.” *Chemical Reviews* 125 (7): 3663–771. <https://doi.org/10.1021/acs.chemrev.4c00070>.

</div>

<div id="ref-Dixit1994" class="csl-entry">

Dixit, Robert K., and Robert S. Pindyck. 1994. *Investment Under Uncertainty*. Princeton University Press. <https://doi.org/10.1515/9781400830176>.

</div>

<div id="ref-Duchek_2019" class="csl-entry">

Duchek, Stephanie. 2020. “<span class="nocase">Organizational resilience: a capability-based conceptualization</span>.” *Business Research* 13 (1): 215–46. <https://doi.org/10.1007/s40685-019-0085-7>.

</div>

<div id="ref-Eisenberg2025Rebound" class="csl-entry">

Eisenberg, Daniel A, Thomas P Seager, and David L Alderson. 2025. “<span class="nocase">The rebound curve is a poor model of resilience</span>.” *PNAS Nexus* 4 (3). <https://doi.org/10.1093/pnasnexus/pgaf052>.

</div>

<div id="ref-Eisenberg_2019" class="csl-entry">

Eisenberg, Daniel, Thomas Seager, and David L. Alderson. 2019. “Rethinking Resilience Analytics.” *Risk Analysis* 39 (9): 1870–84. <https://doi.org/10.1111/risa.13328>.

</div>

<div id="ref-EskandariTorbaghan2019robotic" class="csl-entry">

Eskandari Torbaghan, Mehran, Bilal Kaddouh, Mohamed Abdellatif, et al. 2019. “<span class="nocase">Robotic and autonomous systems for road asset management: a position paper</span>.” *Proceedings of the Institution of Civil Engineers - Smart Infrastructure and Construction* 172 (2): 83–93. <https://doi.org/10.1680/jsmic.19.00008>.

</div>

<div id="ref-Firoozi2024foundation" class="csl-entry">

Firoozi, Roya, Johnathan Tucker, Stephen Tian, et al. 2025. “<span class="nocase">Foundation models in robotics: Applications, challenges, and the future</span>.” *The International Journal of Robotics Research* 44 (5): 701–39. <https://doi.org/10.1177/02783649241281508>.

</div>

<div id="ref-Folke_2010" class="csl-entry">

Folke, Carl, Stephen R. Carpenter, Brian Walker, Marten Scheffer, Terry Chapin, and Johan Rockström. 2010. “<span class="nocase">Resilience Thinking: Integrating Resilience, Adaptability and Transformability</span>.” *Ecology and Society* 15 (4). <https://doi.org/10.5751/es-03610-150420>.

</div>

<div id="ref-Francis_2014" class="csl-entry">

Francis, Royce, and Behailu Bekera. 2014. “<span class="nocase">A metric and frameworks for resilience analysis of engineered and infrastructure systems</span>.” *Reliability Engineering & System Safety* 121: 90–103. <https://doi.org/10.1016/j.ress.2013.07.004>.

</div>

<div id="ref-Frost1987Bone" class="csl-entry">

Frost, Harold M. 1987. “<span class="nocase">Bone ‘mass’ and the ‘mechanostat’: A proposal</span>.” *The Anatomical Record* 219 (1): 1–9. <https://doi.org/10.1002/ar.1092190104>.

</div>

<div id="ref-Giftthaler2017mobile" class="csl-entry">

Giftthaler, Markus, Timothy Sandy, Kathrin Dörfler, et al. 2017. “<span class="nocase">Mobile robotic fabrication at 1:1 scale: the In situ Fabricator: System, experiences and current developments</span>.” *Construction Robotics* 1 (1-4): 3–14. <https://doi.org/10.1007/s41693-017-0003-5>.

</div>

<div id="ref-Gilbert2015Community" class="csl-entry">

Gilbert, Stanley W., David T. Butry, Jennifer F. Helgeson, and Robert E. Chapman. 2015. *Community Resilience Economic Decision Guide for Buildings and Infrastructure Systems*. National Institute of Standards; Technology. <https://doi.org/10.6028/nist.sp.1197>.

</div>

<div id="ref-Gore2025Community" class="csl-entry">

Gore, Christina, and Jennifer H Helgeson. 2025. *2025 Community Resilience Economic Decision Guide and Tool :: Research Overview*. National Institute of Standards; Technology (U.S.). <https://doi.org/10.6028/nist.rb.7>.

</div>

<div id="ref-Haasnoot2013Dynamic" class="csl-entry">

Haasnoot, Marjolijn, Jan H. Kwakkel, Warren E. Walker, and Judith ter Maat. 2013. “<span class="nocase">Dynamic adaptive policy pathways: A method for crafting robust decisions for a deeply uncertain world</span>.” *Global Environmental Change* 23 (2): 485–98. <https://doi.org/10.1016/j.gloenvcha.2012.12.006>.

</div>

<div id="ref-Hallegatte2009" class="csl-entry">

Hallegatte, Stéphane. 2009. “<span class="nocase">Strategies to adapt to an uncertain climate change</span>.” *Global Environmental Change* 19 (2): 240–47. <https://doi.org/10.1016/j.gloenvcha.2008.12.003>.

</div>

<div id="ref-Hashimoto1982Reliability" class="csl-entry">

Hashimoto, Tsuyoshi, Jery R. Stedinger, and Daniel P. Loucks. 1982. “<span class="nocase">Reliability, resiliency, and vulnerability criteria for water resource system performance evaluation</span>.” *Water Resources Research* 18 (1): 14–20. <https://doi.org/10.1029/wr018i001p00014>.

</div>

<div id="ref-Haunschild2002Learning" class="csl-entry">

Haunschild, Pamela R., and Bilian Ni Sullivan. 2002. “<span class="nocase">Learning from Complexity: Effects of Prior Accidents and Incidents on Airlines’ Learning</span>.” *Administrative Science Quarterly* 47 (4): 609–43. <https://doi.org/10.2307/3094911>.

</div>

<div id="ref-Henry_2012" class="csl-entry">

Henry, Devanandham, and Jose Emmanuel Ramirez-Marquez. 2012. “<span class="nocase">Generic metrics and quantitative approaches for system resilience as a function of time</span>.” *Reliability Engineering & System Safety* 99: 114–22. <https://doi.org/10.1016/j.ress.2011.09.002>.

</div>

<div id="ref-Herman2015How" class="csl-entry">

Herman, Jonathan D., Patrick M. Reed, Harrison B. Zeff, and Gregory W. Characklis. 2015. “<span class="nocase">How Should Robustness Be Defined for Water Systems Planning under Change?</span>” *Journal of Water Resources Planning and Management* 141 (10). <https://doi.org/10.1061/(asce)wr.1943-5452.0000509>.

</div>

<div id="ref-Hoeffding1963Probability" class="csl-entry">

Hoeffding, Wassily. 1963. “<span class="nocase">Probability Inequalities for Sums of Bounded Random Variables</span>.” *Journal of the American Statistical Association* 58 (301): 13–30. <https://doi.org/10.1080/01621459.1963.10500830>.

</div>

<div id="ref-Holling_1973" class="csl-entry">

Holling, C S. 1973. “<span class="nocase">Resilience and Stability of Ecological Systems</span>.” *Annual Review of Ecology and Systematics* 4 (1): 1–23. <https://doi.org/10.1146/annurev.es.04.110173.000245>.

</div>

<div id="ref-Hollnagel_2017" class="csl-entry">

Hollnagel, Erik. 2017. “Epilogue: RAG – The Resilience Analysis Grid.” In *Resilience Engineering in Practice*. CRC Press. <https://doi.org/10.1201/9781317065265-19>.

</div>

<div id="ref-Hollnagel_2018" class="csl-entry">

Hollnagel, Erik. 2018. *Safety–i and Safety–II: The Past and Future of Safety Management*. CRC Press. <https://doi.org/10.1201/9781315607511>.

</div>

<div id="ref-Hurlimann2017RiskResilience" class="csl-entry">

Hurlimann, Anna, Amanda Lo Cascio, Ruth Beilin, Alan March, and Joe Ravetz. 2017. *Risk and Resilience in the Built Environment: Symposium and Workshop Report*. The University of Melbourne.

</div>

<div id="ref-Johns2023framework" class="csl-entry">

Johns, Ryan Luke, Martin Wermelinger, Ruben Mascaro, et al. 2023. “<span class="nocase">A framework for robotic excavation and dry stone construction using on-site materials</span>.” *Science Robotics* 8 (84). <https://doi.org/10.1126/scirobotics.abp9758>.

</div>

<div id="ref-Jones_2014" class="csl-entry">

Jones, Kennie H. 2014. “Engineering Antifragile Systems: A Change In Design Philosophy.” *Procedia Computer Science* 32: 870–75. <https://doi.org/10.1016/j.procs.2014.05.504>.

</div>

<div id="ref-Jonkers2010application" class="csl-entry">

Jonkers, Henk M., Arjan Thijssen, Gerard Muyzer, Oguzhan Copuroglu, and Erik Schlangen. 2010. “<span class="nocase">Application of bacteria as self-healing agent for the development of sustainable concrete</span>.” *Ecological Engineering* 36 (2): 230–35. <https://doi.org/10.1016/j.ecoleng.2008.12.036>.

</div>

<div id="ref-Kapteyn2021Probabilistic" class="csl-entry">

Kapteyn, Michael G., Jacob V. R. Pretorius, and Karen E. Willcox. 2021. “<span class="nocase">A probabilistic graphical model foundation for enabling predictive digital twins at scale</span>.” *Nature Computational Science* 1 (5): 337–47. <https://doi.org/10.1038/s43588-021-00069-0>.

</div>

<div id="ref-Kates_2012" class="csl-entry">

Kates, Robert W., William R. Travis, and Thomas J. Wilbanks. 2012. “<span class="nocase">Transformational adaptation when incremental adaptations to climate change are insufficient</span>.” *Proceedings of the National Academy of Sciences* 109 (19): 7156–61. <https://doi.org/10.1073/pnas.1115521109>.

</div>

<div id="ref-Keating2017toward" class="csl-entry">

Keating, Steven J., Julian C. Leland, Levi Cai, and Neri Oxman. 2017. “<span class="nocase">Toward site-specific and self-sufficient robotic fabrication on architectural scales</span>.” *Science Robotics* 2 (5). <https://doi.org/10.1126/scirobotics.aam8986>.

</div>

<div id="ref-Kim2024openvla" class="csl-entry">

Kim, Moo Jin, Karl Pertsch, and Siddharth Karamcheti. 2024. *OpenVLA: An Open-Source Vision-Language-Action Model*. arXiv. <https://doi.org/10.48550/arxiv.2406.09246>.

</div>

<div id="ref-Koronis_2018" class="csl-entry">

Koronis, Epaminondas, and Stavros Ponis. 2018. “<span class="nocase">Better than before: the resilient organization in crisis mode</span>.” *Journal of Business Strategy* 39 (1): 32–42. <https://doi.org/10.1108/jbs-10-2016-0124>.

</div>

<div id="ref-Lee2004trust" class="csl-entry">

Lee, J. D., and K. A. See. 2004. “<span class="nocase">Trust in Automation: Designing for Appropriate Reliance</span>.” *Human Factors: The Journal of the Human Factors and Ergonomics Society* 46 (1): 50–80. [https://doi.org/10.1518/hfes.46.1.50\\30392](https://doi.org/10.1518/hfes.46.1.50\_30392).

</div>

<div id="ref-Liang2021humanrobot" class="csl-entry">

Liang, Ci-Jyun, Xi Wang, Vineet R. Kamat, and Carol C. Menassa. 2021. “<span class="nocase">Human–Robot Collaboration in Construction: Classification and Research Trends</span>.” *Journal of Construction Engineering and Management* 147 (10). <https://doi.org/10.1061/(asce)co.1943-7862.0002154>.

</div>

<div id="ref-Liang2025emergency" class="csl-entry">

Liang, Jingwen, Zhuo Zeng, Penglin Wang, et al. 2025. “<span class="nocase">Emergency response mobile 3D printing system: A case study in rapid manufacturing of polyurethane foam bridges</span>.” *Case Studies in Construction Materials* 23: e05051. <https://doi.org/10.1016/j.cscm.2025.e05051>.

</div>

<div id="ref-Lindemann2025formal" class="csl-entry">

Lindemann, Lars, Yiqi Zhao, Xinyi Yu, George J. Pappas, and Jyotirmoy V. Deshmukh. 2025. “<span class="nocase">Formal Verification and Control With Conformal Prediction: Practical Safety Guarantees For Autonomous Systems</span>.” *IEEE Control Systems* 45 (6): 72–122. <https://doi.org/10.1109/mcs.2025.3611545>.

</div>

<div id="ref-Luckcuck2019formal" class="csl-entry">

Luckcuck, Matt, Marie Farrell, Louise A. Dennis, Clare Dixon, and Michael Fisher. 2020. “<span class="nocase">Formal Specification and Verification of Autonomous Robotic Systems: A Survey</span>.” *ACM Computing Surveys* 52 (5): 1–41. <https://doi.org/10.1145/3342355>.

</div>

<div id="ref-Lussi2018accurate" class="csl-entry">

Lussi, Manuel, Timothy Sandy, Kathrin Dorfler, et al. 2018. “<span class="nocase">Accurate and Adaptive in Situ Fabrication of an Undulated Wall Using an on-Board Visual Sensing System</span>.” *2018 IEEE International Conference on Robotics and Automation (ICRA)* (Piscataway, NJ), 3532–39. <https://doi.org/10.1109/icra.2018.8460480>.

</div>

<div id="ref-MacKenzie2015082" class="csl-entry">

MacKenzie, Cameron A., and Christopher W. Zobel. 2016. “<span class="nocase">Allocating Resources to Enhance Resilience, with Application to Superstorm Sandy and an Electric Utility</span>.” *Risk Analysis* 36 (4): 847–62. <https://doi.org/10.1111/risa.12479>.

</div>

<div id="ref-Madsen2009These" class="csl-entry">

Madsen, Peter M. 2009. “<span class="nocase">These Lives Will Not Be Lost in Vain: Organizational Learning from Disaster in U.S. Coal Mining</span>.” *Organization Science* 20 (5): 861–75. <https://doi.org/10.1287/orsc.1080.0396>.

</div>

<div id="ref-Mannakkara2014Re" class="csl-entry">

Mannakkara, Sandeeka, and Suzanne Wilkinson. 2014. “<span class="nocase">Re-conceptualising ‘Building Back Better’ to improve post-disaster recovery</span>.” *International Journal of Managing Projects in Business* 7 (3): 327–41. <https://doi.org/10.1108/ijmpb-10-2013-0054>.

</div>

<div id="ref-Manyena2011Disaster" class="csl-entry">

Manyena, Bernard, Geoff O’Brien, Phil O’Keefe, and Joanne Rose. 2011. “<span class="nocase">Disaster resilience: a bounce back or bounce forward ability?</span>” *Local Environment* 16 (5): 417–24. <https://doi.org/10.1080/13549839.2011.583049>.

</div>

<div id="ref-Martello2023Real" class="csl-entry">

Martello, Michael V., Andrew J. Whittle, Perry C. Oddo, and Richard de Neufville. 2024. “<span class="nocase">Real options analysis for valuation of climate adaptation pathways with application to transit infrastructure</span>.” *Risk Analysis* 44 (5): 1046–66. <https://doi.org/10.1111/risa.14218>.

</div>

<div id="ref-Morey_2020" class="csl-entry">

Morey, Dane A., Jesse M. Marquisee, Ryan C. Gifford, Morgan C. Fitzgerald, and Michael F. Rayo. 2020. “<span class="nocase">Predicting Graceful Extensibility of Human-Machine Systems: A New Analysis Method for Evaluating Extensibility Plots to Anticipate Distributed System Performance</span>.” *Proceedings of the Human Factors and Ergonomics Society Annual Meeting* 64 (1): 313–18. <https://doi.org/10.1177/1071181320641072>.

</div>

<div id="ref-Murphy2014disaster" class="csl-entry">

Murphy, Robin R. 2014. *Disaster Robotics*. The MIT Press. <https://doi.org/10.7551/mitpress/9407.001.0001>.

</div>

<div id="ref-Nagy2013" class="csl-entry">

Nagy, Béla, J. Doyne Farmer, Quan M. Bui, and Jessika E. Trancik. 2013. “<span class="nocase">Statistical Basis for Predicting Technological Progress</span>.” *PLoS ONE* 8 (2): e52669. <https://doi.org/10.1371/journal.pone.0052669>.

</div>

<div id="ref-Neufville2011Flexibility" class="csl-entry">

Neufville, Richard de, and Stefan Scholtes. 2011. *Flexibility in Engineering Design*. The MIT Press. <https://doi.org/10.7551/mitpress/8292.001.0001>.

</div>

<div id="ref-Nguyen2023toward" class="csl-entry">

Nguyen, Manh-Thuong, Carlos A. Fernandez, Md Mostofa Haider, et al. 2023. “<span class="nocase">Toward Self-Healing Concrete Infrastructure: Review of Experiments and Simulations across Scales</span>.” *Chemical Reviews* 123 (18): 10838–76. <https://doi.org/10.1021/acs.chemrev.2c00709>.

</div>

<div id="ref-Onososen2022research" class="csl-entry">

Onososen, Adetayo Olugbenga, and Innocent Musonda. 2023. “<span class="nocase">Research focus for construction robotics and human-robot teams towards resilience in construction: scientometric review</span>.” *Journal of Engineering, Design and Technology* 21 (2): 502–26. <https://doi.org/10.1108/jedt-10-2021-0590>.

</div>

<div id="ref-Ouyang_2012" class="csl-entry">

Ouyang, Min, Leonardo Dueñas-Osorio, and Xing Min. 2012. “<span class="nocase">A three-stage resilience analysis framework for urban infrastructure systems</span>.” *Structural Safety* 36-37: 23–31. <https://doi.org/10.1016/j.strusafe.2011.12.004>.

</div>

<div id="ref-Palin2026autonomous" class="csl-entry">

<span class="nocase">Palin, Damian, Samuel Schaefer, Alix Marie d’Avigneau, et al.</span> 2026. “<span class="nocase">Autonomous Maintenance of Highway Pavements: A Framework Aiming toward Implementation</span>.” *Journal of Construction Engineering and Management* 152 (3). <https://doi.org/10.1061/jcemd4.coeng-16623>.

</div>

<div id="ref-Panteli2017Metrics" class="csl-entry">

Panteli, Mathaios, Pierluigi Mancarella, Dimitris N. Trakas, Elias Kyriakides, and Nikos D. Hatziargyriou. 2017. “<span class="nocase">Metrics and Quantification of Operational and Infrastructure Resilience in Power Systems</span>.” *IEEE Transactions on Power Systems* 32 (6): 4732–42. <https://doi.org/10.1109/tpwrs.2017.2664141>.

</div>

<div id="ref-Parasuraman2000model" class="csl-entry">

Parasuraman, R., T. B. Sheridan, and C. D. Wickens. 2000. “<span class="nocase">A model for types and levels of human interaction with automation</span>.” *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans* 30 (3): 286–97. <https://doi.org/10.1109/3468.844354>.

</div>

<div id="ref-Park_2012" class="csl-entry">

Park, J., T. P. Seager, P. S. C. Rao, M. Convertino, and I. Linkov. 2013. “<span class="nocase">Integrating Risk and Resilience Approaches to Catastrophe Management in Engineering Systems</span>.” *Risk Analysis* 33 (3): 356–67. <https://doi.org/10.1111/j.1539-6924.2012.01885.x>.

</div>

<div id="ref-Pfeifer2006body" class="csl-entry">

Pfeifer, Rolf, and Josh Bongard. 2006. *How the Body Shapes the Way We Think: A New View of Intelligence*. The MIT Press. <https://doi.org/10.7551/mitpress/3585.001.0001>.

</div>

<div id="ref-Poulin2021Infrastructure" class="csl-entry">

Poulin, Craig, and Michael B. Kane. 2021. “<span class="nocase">Infrastructure resilience curves: Performance measures and summary metrics</span>.” *Reliability Engineering & System Safety* 216: 107926. <https://doi.org/10.1016/j.ress.2021.107926>.

</div>

<div id="ref-Rajeev2026d" class="csl-entry">

Rajeev, Pathmanathan, Satheeskumar Navaratnam, Thisari Munmulla, and Jay Sanjayan. 2026. “<span class="nocase">3D-to-4D printing technologies in construction: Roadmap review of current status and potential applications</span>.” *Automation in Construction* 189: 107051. <https://doi.org/10.1016/j.autcon.2026.107051>.

</div>

<div id="ref-Ravetz2017CityIII" class="csl-entry">

Ravetz, Joe. 2017. *City-III Practical Guide V0.83*. <a href="https://urban3dotnet.files.wordpress.com/2013/11/synergistics-practical-guide-v0-83-april-2017.pdf" class="uri">Https://urban3dotnet.files.wordpress.com/2013/11/synergistics-practical-guide-v0-83-april-2017.pdf</a>.

</div>

<div id="ref-Ravetz_2020" class="csl-entry">

Ravetz, Joe. 2020. *Deeper City: Collective Intelligence and the Pathways from Smart to Wise*. Routledge. <https://doi.org/10.4324/9781315765860>.

</div>

<div id="ref-Ren2023robots" class="csl-entry">

Ren, Allen Z., Anushri Dixit, and A. A. Bodrova. 2023. *Robots That Ask for Help: Uncertainty Alignment for Large Language Model Planners*. arXiv. <https://doi.org/10.48550/arxiv.2307.01928>.

</div>

<div id="ref-Repenning2001" class="csl-entry">

Repenning, Nelson P., and John D. Sterman. 2001. “<span class="nocase">Nobody Ever Gets Credit for Fixing Problems That Never Happened: Creating and Sustaining Process Improvement</span>.” *California Management Review* 43 (4): 64–88. <https://doi.org/10.2307/41166101>.

</div>

<div id="ref-Rose2007Economic" class="csl-entry">

Rose, Adam. 2007. “<span class="nocase">Economic resilience to natural and man-made disasters: Multidisciplinary origins and contextual dimensions</span>.” *Environmental Hazards* 7 (4): 383–98. <https://doi.org/10.1016/j.envhaz.2007.10.001>.

</div>

<div id="ref-Rose2007a" class="csl-entry">

Rose, Adam, Keith Porter, Nicole Dash, et al. 2007. “<span class="nocase">Benefit-Cost Analysis of FEMA Hazard Mitigation Grants</span>.” *Natural Hazards Review* 8 (4): 97–111. <https://doi.org/10.1061/(asce)1527-6988(2007)8:4(97)>.

</div>

<div id="ref-Salet2018design" class="csl-entry">

Salet, Theo A. M., Zeeshan Y. Ahmed, Freek P. Bos, and Hans L. M. Laagland. 2018. “<span class="nocase">Design of a 3D printed concrete bridge by testing</span>.” *Virtual and Physical Prototyping* 13 (3): 222–36. <https://doi.org/10.1080/17452759.2018.1476064>.

</div>

<div id="ref-Seager2025" class="csl-entry">

Seager, Thomas P., Mazin H. AbdelMagid, Emily A. Pesicka, Daniel A. Eisenberg, and David L. Alderson. 2025. “<span class="nocase">Infrastructure Resilience to Surprise</span>.” *Risk Analysis* 45 (12): 5065–79. <https://doi.org/10.1111/risa.70161>.

</div>

<div id="ref-Skoury2026data" class="csl-entry">

Skoury, Lior, Ofer Asaf, Aaron Sprecher, Achim Menges, and Thomas Wortmann. 2026. “<span class="nocase">Data-informed Digital Twin for large-scale 3D printing in construction</span>.” *Automation in Construction* 182: 106706. <https://doi.org/10.1016/j.autcon.2025.106706>.

</div>

<div id="ref-Steijn2026Metric" class="csl-entry">

Steijn, Floris van, Nazli Yonca Aydin, Neelke Doorn, and Tina Comes. 2026. “<span class="nocase">A metric for quantifying adaptation to successive disruptions</span>.” *Scientific Reports* 16 (1). <https://doi.org/10.1038/s41598-026-52678-2>.

</div>

<div id="ref-Szymanski2021toward" class="csl-entry">

Szymanski, Nathan J., Yan Zeng, Haoyan Huo, Christopher J. Bartel, Haegyeom Kim, and Gerbrand Ceder. 2021. “<span class="nocase">Toward autonomous design and synthesis of novel inorganic materials</span>.” *Materials Horizons* 8 (8): 2169–98. <https://doi.org/10.1039/d1mh00495f>.

</div>

<div id="ref-Tainter2011" class="csl-entry">

Tainter, Joseph A. 2011. “<span class="nocase">Energy, complexity, and sustainability: A historical perspective</span>.” *Environmental Innovation and Societal Transitions* 1 (1): 89–95. <https://doi.org/10.1016/j.eist.2010.12.001>.

</div>

<div id="ref-Taleb_2013" class="csl-entry">

Taleb, N. N., and R. Douady. 2013. “<span class="nocase">Mathematical definition, mapping, and detection of (anti)fragility</span>.” *Quantitative Finance* 13 (11): 1677–89. <https://doi.org/10.1080/14697688.2013.800219>.

</div>

<div id="ref-Thomas1986Learning" class="csl-entry">

Thomas, H. Randolph, Cody T. Mathews, and James G. Ward. 1986. “<span class="nocase">Learning Curve Models of Construction Productivity</span>.” *Journal of Construction Engineering and Management* 112 (2): 245–58. <https://doi.org/10.1061/(asce)0733-9364(1986)112:2(245)>.

</div>

<div id="ref-Tibbits2014d" class="csl-entry">

Tibbits, Skylar. 2014. “4D Printing: Multi-Material Shape Change.” *Architectural Design* 84 (1): 116–21. <https://doi.org/10.1002/ad.1710>.

</div>

<div id="ref-Touchette2000" class="csl-entry">

Touchette, Hugo, and Seth Lloyd. 2000. “<span class="nocase">Information-Theoretic Limits of Control</span>.” *Physical Review Letters* 84 (6): 1156–59. <https://doi.org/10.1103/physrevlett.84.1156>.

</div>

<div id="ref-Veeraraghavan2024complete" class="csl-entry">

Veeraraghavan, Vishnu, Kyle Hunte, Jingang Yi, and Kaiyan Yu. 2024. “<span class="nocase">Complete and Near-Optimal Robotic Crack Coverage and Filling in Civil Infrastructure</span>.” *IEEE Transactions on Robotics* 40: 2850–67. <https://doi.org/10.1109/tro.2024.3392077>.

</div>

<div id="ref-Walker_2004" class="csl-entry">

Walker, Brian, C. S. Holling, Stephen R. Carpenter, and Ann P. Kinzig. 2004. “<span class="nocase">Resilience, Adaptability and Transformability in Social-ecological Systems</span>.” *Ecology and Society* 9 (2). <https://doi.org/10.5751/es-00650-090205>.

</div>

<div id="ref-Way2022" class="csl-entry">

Way, Rupert, Matthew C. Ives, Penny Mealy, and J. Doyne Farmer. 2022. “<span class="nocase">Empirically grounded technology forecasts and the energy transition</span>.” *Joule* 6 (9): 2057–82. <https://doi.org/10.1016/j.joule.2022.08.009>.

</div>

<div id="ref-White2001autonomic" class="csl-entry">

White, S. R., N. R. Sottos, P. H. Geubelle, et al. 2001. “<span class="nocase">Autonomic healing of polymer composites</span>.” *Nature* 409 (6822): 794–97. <https://doi.org/10.1038/35057232>.

</div>

<div id="ref-Wied_2019" class="csl-entry">

Wied, Morten, Josef Oehmen, and Torgeir Welo. 2020. “<span class="nocase">Conceptualizing resilience in engineering systems: An analysis of the literature</span>.” *Systems Engineering* 23 (1): 3–13. <https://doi.org/10.1002/sys.21491>.

</div>

<div id="ref-Woods_2015" class="csl-entry">

Woods, David D. 2015. “<span class="nocase">Four concepts for resilience and the implications for the future of resilience engineering</span>.” *Reliability Engineering & System Safety* 141: 5–9. <https://doi.org/10.1016/j.ress.2015.03.018>.

</div>

<div id="ref-Woods_2018" class="csl-entry">

Woods, David D. 2018. “<span class="nocase">The theory of graceful extensibility: basic rules that govern adaptive systems</span>.” *Environment Systems and Decisions* 38 (4): 433–57. <https://doi.org/10.1007/s10669-018-9708-3>.

</div>

<div id="ref-Woodward2013Adaptive" class="csl-entry">

Woodward, Michelle, Zoran Kapelan, and Ben Gouldby. 2014. “<span class="nocase">Adaptive Flood Risk Management Under Climate Change Uncertainty Using Real Options and Optimization</span>.” *Risk Analysis* 34 (1): 75–92. <https://doi.org/10.1111/risa.12088>.

</div>

<div id="ref-WRIGHT1936Factors" class="csl-entry">

Wright, T. P. 1936. “<span class="nocase">Factors Affecting the Cost of Airplanes</span>.” *Journal of the Aeronautical Sciences* 3 (4): 122–28. <https://doi.org/10.2514/8.155>.

</div>

<div id="ref-Xu2024highway" class="csl-entry">

<span class="nocase">Xu, Jie, N’Zebo R. Anvo, Hussameldin Taha-Abdalgadir, et al.</span> 2024. “<span class="nocase">Highway digital twin-enabled Autonomous Maintenance Plant: a perspective</span>.” *Data-Centric Engineering* 5. <https://doi.org/10.1017/dce.2024.34>.

</div>

<div id="ref-Zhang2022aerial" class="csl-entry">

Zhang, Ketao, Pisak Chermprayong, Feng Xiao, et al. 2022. “<span class="nocase">Aerial additive manufacturing with multiple autonomous robots</span>.” *Nature* 609 (7928): 709–17. <https://doi.org/10.1038/s41586-022-04988-4>.

</div>

<div id="ref-Zhong2026Beyond" class="csl-entry">

Zhong, Liangjian, and Long Cheng. 2026. “<span class="nocase">Beyond resilience curves: rethinking transport system resilience assessment</span>.” *Transport Reviews* 46 (4): 547–53. <https://doi.org/10.1080/01441647.2026.2659638>.

</div>

</div>
