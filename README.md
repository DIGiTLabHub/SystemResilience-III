# SystemResilience-III

**Resilience-III: Enhancing Infrastructure Capacity in Collective Human–Infrastructure–Automation Systems**

This repository accompanies the paper of the same title (ZhiQiang Chen, University of Missouri–Kansas City; manuscript in preparation for journal submission). It contains the paper's case-study simulator and results, and the Supplementary Information as a PDF and as a Markdown document that renders on GitHub.

<p align="center">
  <img src="figures/fig1_resilience_levels.png" width="900" alt="Resilience-I, -II and -III for a designed critical facility">
</p>

**Figure 1.** Resilience-I, -II and -III for a designed critical facility in an urban setting. Left: a critical facility, such as a hospital or a school, is designed for a baseline function ($`Q=1`$) and a safety goal ($`q^{\mathrm{down}}\le q_{\mathrm{safe}}`$) and is exposed to hazards such as earthquake, windstorm, flood and wildfire. Right: normalized capacity $`Q`$ after a hazard (illustrative shapes, not case-study data). Resilience-I and Resilience-II recover toward the baseline and are capped at it ($`Q\le1`$). Resilience-III behaves as Resilience-II before the first gated update and adds capacity above the baseline (hatched gain area $`G`$) after updates admitted by the evidence gate. Vector file: [`figures/fig1_resilience_levels.pdf`](figures/fig1_resilience_levels.pdf).

## Basic idea

Infrastructure resilience is usually assessed as the loss and recovery of function after a disturbance. Automation, chiefly artificial intelligence (AI) and robotics, together with on-site additive fabrication and stimulus-responsive materials, can now *enhance* infrastructure capacity. Existing resilience constructs do not separate such enhancement from adaptation. The paper proposes **Resilience-III** as an engineering construct for a *collective human–infrastructure–automation system*: the infrastructure asset, the people and organizations that operate and approve changes to it, and the automation that senses, plans, fabricates and acts on it.

The three levels are nested, not exclusive:

| Level | What it changes | Effect on capacity |
|---|---|---|
| **Resilience-I** | nothing; a fixed design and a fixed restoration procedure | restores designed function, at best to the pre-event baseline |
| **Resilience-II** | the operational policy and the information structure (sensing, scheduling, learned decision rules) | adapts how the system uses its existing physical capacity; still capped at the baseline |
| **Resilience-III** | the verified *production capacity* $`\theta_k`$ of the collective system, through an evidence gate | retains the protection of Resilience-I and the adaptation of Resilience-II, and enhances the capacity itself |

Resilience-III enhances capacity by two routes:

1. **Verified physical augmentation** of infrastructure capacity above the pre-event baseline, for example a qualified robot-installed insert.
2. **Evidence-gated improvement of the production loop** across events: how fast, how reliably, at what cost and with which qualified designs the system can clear, fabricate and install.

It is tested as a **held-out shift of the safe resilience–resource frontier**, $`V_{k+1}(B;\mathcal{D}_{\mathrm{hold}})>V_k(B;\mathcal{D}_{\mathrm{hold}})`$, on disturbances that were not used to produce the update.

## Main results

- **Literature.** A review finds every component of the construct in prior work, but none combining them.
- **Formulation.** A two-timescale formulation (within-event time $`t`$, cycle index $`k`$) proves two results. Adaptation within a fixed production capacity leaves the attainable set and the frontier unchanged. A paired held-out evidence gate bounds the probability of accepting a non-improving update.
- **Case study (synthetic).** A bench-scale stormwater inlet was simulated:
  - The adaptive (Resilience-II) frontier saturated at a mean normalized capacity of 0.783.
  - A gated Resilience-III program raised the held-out frontier to 1.015 over eight cycles.
  - Its assumed capacity investment broke even after four events at equal performance.
  - The exact (Hoeffding) gate was too conservative at bench sample sizes, and the served-demand gain was small.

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
python run_case_study.py legacy events programmes frontiers J human highdem economics
cd figures/scripts && for f in fig_*.py; do python "$f"; done
```

Run each simulation stage in its own process, as above. A full run takes about 25 minutes on 10 cores. The stored tables in `CaseStudy/results/` are the ones reported in the paper; the figure scripts read them directly.

## Citation

The paper is in preparation. Until it is published, please cite this repository:

> Chen, Z. (2026). *SystemResilience-III: Resilience-III: Enhancing Infrastructure Capacity in Collective Human–Infrastructure–Automation Systems* [Software and data]. GitHub. https://github.com/DIGiTLabHub/SystemResilience-III

## Acknowledgement

The original concept in this work is partially based on work supported by the National Science Foundation (NSF) under Award No. IIA-1355406. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author and do not necessarily reflect the views of NSF.
