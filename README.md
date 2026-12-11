# SystemResilience-III

**Resilience-III: Enhancing Production Capacity in Collective Human–Infrastructure–Automation Systems**

This repository accompanies the paper of the same title (ZhiQiang Chen, University of Missouri–Kansas City; manuscript in preparation for journal submission). It contains the paper's case-study simulator and results, and the Supplementary Information as a PDF and as a Markdown document that renders on GitHub.

<p align="center">
  <img src="figures/fig1_resilience_levels.png" width="900" alt="Resilience-I, -II and -III: a designed critical facility under extreme hazards, recovery profiles and successive events, and how each level is realized">
</p>

**Figure 1.** Resilience-I, -II and -III (colour version of Fig. 1 of the paper; illustrative shapes, not case-study data). (a) A critical facility, such as a hospital or a school, is designed for a baseline function ($`Q=1`$) and a safety goal ($`q^{\mathrm{down}}\le q_{\mathrm{safe}}`$) and meets extreme hazards (disturbance $`w_k`$). (b) Recovery profiles and successive events: Resilience-I restores slowly and only partially (three design and repair variants); Resilience-II adapts and recovers faster (linear, quadratic and adaptive profiles), still at or below the baseline; Resilience-III, over three successive events $`k`$, rises above the baseline after updates admitted by the evidence gate $`v_k`$. Shading marks the loss area $`L`$ and the gain area $`G`$. (c) How each level is realized in a collective human–infrastructure–automation system: what changes, the means and the evidence. The paper prints a black-and-white version of panels (a) and (b). Vector file: [`figures/fig1_resilience_levels.pdf`](figures/fig1_resilience_levels.pdf).

## Basic idea

Infrastructure resilience is usually assessed as the loss and recovery of function after a disturbance. Automation, chiefly artificial intelligence (AI) and robotics, together with on-site additive fabrication and stimulus-responsive materials, can now raise infrastructure capacity above its design level. Existing resilience constructs represent neither this augmentation nor how people, infrastructure and automation produce it. The paper proposes **Resilience-III** as an engineering construct for a *collective human–infrastructure–automation system*: the infrastructure asset, the people and organizations that operate and approve changes to it, and the automation that senses, plans, fabricates and acts on it.

The three levels are nested, not exclusive:

| Level | What it changes | Effect on capacity |
|---|---|---|
| **Resilience-I** | nothing; a fixed design and a fixed restoration procedure | restores designed function, at best to the pre-event baseline |
| **Resilience-II** | the operational policy and the information structure (sensing, scheduling, learned decision rules) | adapts how the system uses its existing physical capacity; still capped at the baseline |
| **Resilience-III** | the verified *production capacity* $`\boldsymbol{\theta}_k`$ of the collective system, through an evidence gate | retains the protection of Resilience-I and the adaptation of Resilience-II, and enhances the production capacity itself |

Resilience-III enhances production capacity by two routes:

1. **Verified physical augmentation** of infrastructure capacity above the pre-event baseline, for example a qualified robot-installed insert.
2. **Evidence-gated improvement of the production loop** across events: how fast, how reliably, at what cost and with which qualified designs the system can clear, fabricate and install.

It is tested as a **held-out shift of the safe resilience–resource frontier**, $`V_{k+1}(B;\mathcal{D}_{\mathrm{hold}})>V_k(B;\mathcal{D}_{\mathrm{hold}})`$, on disturbances that were not used to produce the update.

## Main results

- **Literature.** A review finds full or partial precedents for every component of the construct except the held-out frontier-shift test, and no work that combines them.
- **Formulation.** A two-capacity life-cycle formulation proves five results; two are central here. Infrastructure capacity $`Q`$ is the outcome of an event, recorded over the within-event time $`\tau=t-t_k\in[0,T]`$ ($`t`$: life-cycle time of the asset; $`t_k`$: onset of event $`k`$); production capacity $`\boldsymbol{\theta}_k`$ is the state that a gated update changes between events $`k=0,\dots,K-1`$. The area under the recovery curve remains the event-level measure; its part above the baseline is the augmented resilience measure. Adaptation within a fixed production capacity leaves the attainable set and the frontier unchanged. A paired held-out evidence gate bounds the probability of accepting a non-improving update.
- **Case study (synthetic).** A stormwater inlet sized for a laboratory (bench-scale) test was simulated:
  - The adaptive (Resilience-II) frontier saturated at a mean normalized capacity of 0.783.
  - A bootstrap-gated Resilience-III program raised the held-out frontier to 1.015 over eight update decisions; under the finite-sample Hoeffding gate, also at joint 95 % confidence over the eight decisions, it reached 0.989.
  - Its assumed capacity investment broke even after four events at equal performance.
  - The Hoeffding gate needed 10,000 paired trials per decision (20,000 for joint 95 % confidence), and the served-demand gain was small.

**All case-study parameters and results are synthetic simulation output; no bench measurements exist yet.**

## Repository contents

| Path | Content |
|---|---|
| [`CaseStudy/`](CaseStudy/) | Python simulator `resilience_iii_sim`, tests, scenario definitions, parameters, all result tables (`results/`), figure scripts and vector figure panels. See [`CaseStudy/README.md`](CaseStudy/README.md). |
| [`supplementary/Resilience-III_Supplementary_Information.pdf`](supplementary/Resilience-III_Supplementary_Information.pdf) | Supplementary Information (typeset PDF, reference version) |
| [`supplementary/supplementary.md`](supplementary/supplementary.md) | The same Supplementary Information as Markdown, with equations rendered by GitHub |
| [`figures/`](figures/) | Figure 1 of the paper (PDF; PNG preview) |
| [`literature/reviewed_publications.csv`](literature/reviewed_publications.csv) | The 355 publications examined in the literature review: authors, year, title, venue, DOI, review track, theme and relation to Resilience-III |

## Running the case study

Requirements: Python ≥ 3.10, numpy ≥ 2, scipy (HiGHS MILP), pandas, matplotlib, pytest.

```bash
cd CaseStudy
python -m pytest -q tests                      # 23 tests
python run_case_study.py legacy events programmes frontiers J human highdem opgap economics joint
cd figures/scripts && for f in fig_*.py; do python "$f"; done
```

Run each simulation stage in its own process, as above. A full run takes about 25 minutes on 10 cores. The stored tables in `CaseStudy/results/` are the ones reported in the paper; the figure scripts read them directly.

## Citation

The paper is in preparation. Until it is published, please cite this repository:

> Chen, Z. (2026). *SystemResilience-III: Resilience-III: Enhancing Production Capacity in Collective Human–Infrastructure–Automation Systems* [Software and data]. GitHub. https://github.com/DIGiTLabHub/SystemResilience-III

## Acknowledgement

The original concept in this work is partially based on work supported by the National Science Foundation (NSF) under Award No. IIA-1355406. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author and do not necessarily reflect the views of NSF.
