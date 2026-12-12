# Q-CoTrust

[![Zenodo DOI for NeurIPS 2026 SaTQuML v2](https://zenodo.org/badge/DOI/10.5281/zenodo.25125907.svg)](https://doi.org/10.5281/zenodo.25125907)

**When does better coordination justify the cost of entanglement?** Q-CoTrust compares simulated human–AI teams on the same cases with equal access to expert review. It separates the policy that guides a decision, the supply of usable entangled pairs and the rules for seeking help.

**NeurIPS 2026 · SaTQuML** &nbsp; [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [PDF slides](docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf) · [Animated PowerPoint](docs/talks/satquml/Q-CoTrust-NeurIPS-2026.pptx) · [Reading guide](docs/talks/satquml/Q-CoTrust-Reading-Guide.md) · [GitHub releases](https://github.com/sunshineluyao/Q-CoTrust/releases) · [Evidence by slide](docs/talks/satquml/nine-minute-talk.md) · [Open questions](docs/talks/satquml/README.md#future)

[**Install and run**](#install) · [**Inputs and outputs**](docs/QUICKSTART.md) · [**Benchmark architecture**](docs/ARCHITECTURE.md) · [**Try your own policy**](docs/QUICKSTART.md#4-call-python-or-supply-a-new-robot-policy)

[![Play the 30-second film with sound](docs/media/button-watch.png)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/highlight/Q-CoTrust-30s.mp4)
[![Browse 18 animations](docs/media/button-gallery.png)](media/tutorials/README.md)
[![Start the seven-step reading path](docs/media/button-guide.png)](#route)
[![Read the workshop paper](docs/media/button-paper.png)](https://openreview.net/forum?id=meGaGboi1G)
[![Open the 23 slides](docs/media/button-slides.png)](docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf)
[![Check one result](docs/media/button-check.png)](#first-result)

[![Is an entangled pair worth the price? See a handoff, the three research methods and 90 matched settings.](media/highlight/Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/highlight/Q-CoTrust-30s.mp4)

[Station clock animation](media/highlight/Q-CoTrust-Clock.mp4) · [Inside the simulator](docs/SIMULATOR.md) · [Captions](media/highlight/narration.srt) · [Source](media/highlight/README.md) · [Research map](docs/RESEARCH_MAP.md) · [23-slide PDF](docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf)

<a id="install"></a>

## Price one pair with Python 3.12

In a three-room simulation, a supervisor decides whether to pay for a shared pair. The robots each see only their own starting room. Both must move before a message can arrive.

~~~bash
git clone https://github.com/sunshineluyao/Q-CoTrust.git
cd Q-CoTrust
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install .
qcotrust price --visibility 0.96 --pair-price 0.055
~~~

The command prints JSON. Change `--visibility` to `1.00` to compare with an ideal pair. The table shows the change in expected points per attempt relative to the best local plan.

| Visibility | Pair price | Net change if used | Decision |
| ---: | ---: | ---: | --- |
| 0.96 | 0.055 | −0.01211 | Keep the local plan |
| 1.00 | 0.055 | +0.02889 | Use the pair |

The benchmark uses synthetic cases and modeled costs. It cannot establish a hardware or field benefit. [What the evidence supports](docs/CLAIMS_AND_LIMITATIONS.md)

[Windows installation and JSON fields](docs/QUICKSTART.md) · [Train eight teams](docs/QUICKSTART.md#3-run-all-eight-configurations-on-two-seeds) · [Check the optimization bounds](extensions/solve_bounds.py)

### [Animation gallery · 18 films →](media/tutorials/README.md)

| [![Two workers choose actions using private clues](media/tutorials/previews/econ.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/econ.mp4) | [![The measurement axis changes the probabilities on the Bloch sphere](media/tutorials/previews/qubit.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/qubit.mp4) | [![Two humanoids walk to room 3 in a MuJoCo replay](media/tutorials/previews/replay.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/docs/tutorials/robot-101/replay.mp4) |
| :---: | :---: | :---: |
| [Econ 101](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/econ.mp4) | [Qubits](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/qubit.mp4) | [Robots](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/docs/tutorials/robot-101/replay.mp4) |

<a id="route"></a>

## When should a distributed human–AI team use an entangled pair?

<picture>
  <source media="(max-width: 760px)" srcset="docs/media/q-cotrust-hero-mobile.svg">
  <img src="docs/media/q-cotrust-hero.svg" width="100%" alt="AI, economics and quantum physics meet in a decision about net value. Proof, a counterexample and 90 controlled simulations test that decision.">
</picture>

[**Three disciplines**](docs/talks/satquml/README.md#fields) · [**Application scenario**](docs/RESEARCH_MAP.md#scenario) · [Build the role-separated benchmark](docs/TOOLS.md) · [Why two rendezvous files?](docs/TOOLS.md#which-rendezvous-file-should-i-open)

| Question | Method | Finding |
| --- | --- | --- |
| [**RQ1** · When is a pair worth its price?](docs/RESEARCH_MAP.md#rq1) | [**M1** · Proof with Lean and Mathlib](formal/README.md) | **F1** · One pair policy must beat every feasible conventional option after costs. |
| [**RQ2** · Does higher success suffice?](docs/RESEARCH_MAP.md#rq2) | [**M2** · Counterexamples with Z3](scripts/counterexample_success.smt2) | **F2** · At 96% visibility, success rises but net value falls by 0.01211 points. |
| [**RQ3** · Do trained teams gain?](docs/RESEARCH_MAP.md#rq3) | [**M3** · Q-CoTrust simulations](docs/SIMULATOR.md) · [Checks](docs/SIMULATOR.md#reproduce) | **F3** · 9 full wins, 24 classical wins and 57 inconclusive settings under equal oversight. |

[**Research map →**](docs/RESEARCH_MAP.md) · [**Tools by purpose →**](docs/TOOLS.md)

## Explore the repository

| Visual guide | Follow the seven steps |
| :---: | :--- |
| [![Clock and gate payoff matrix](docs/media/coordination-matrix.svg)](docs/tutorials/econ-101.md#history) | <a id="background"></a>**1 · Background and motivation**<br>Where would two strangers meet?<br>[Econ 101](docs/tutorials/econ-101.md#history) · [Game tree](docs/tutorials/figures/gate-tree.svg) |
| [![Two local measurements of a shared pair](media/tutorials/previews/bell.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/tutorials/bell.mp4) | <a id="questions"></a>**2 · Research questions**<br>When does better coordination justify the cost of a pair?<br>[AI 101](docs/tutorials/ai-101.md#distributed-first) · [Quantum 101](docs/tutorials/quantum-101.md#pair) |
| [![The four possible outcomes for rooms 1 and 2](media/tutorials/previews/triangle.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/tutorials/triangle.mp4) | <a id="scenarios"></a>**3 · Application scenarios**<br>Which actions earn the team a point?<br>[Robot 101](docs/tutorials/robot-101/README.md) · [One claim](docs/tutorials/one-claim.md) · [Three tasks](src/qcotrust/adapters.py) |
| [![A sets the rule, I supplies a pair and T checks the choices](docs/media/role-order.svg)](docs/talks/satquml/README.md#decision) | <a id="method"></a><a id="timeline"></a><a id="theorem"></a>**4 · Method**<br>Who decides whether to use the pair?<br>[Timeline](docs/talks/satquml/README.md#decision) · [Theorem](docs/tutorials/adoption-theory.md#region) · [Lean proofs](formal/README.md) · [Checks](docs/RESEARCH_MAP.md#verification) |
| [![Ninety simulated comparisons by outcome](media/tutorials/previews/adoption-results.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/tutorials/adoption-results.mp4) | <a id="results"></a>**5 · Results**<br>Which prices and expert accuracies change the decision?<br>[525 solved cases](results/adoption_validation/theory_grid.csv) · [90 matched settings](results/adoption_validation/README.md) · [Stress tests](figures_camera_ready/README.md#fig-4) |
| [![Both teams have the same T safeguards](docs/media/matched-roles.svg)](figures_camera_ready/README.md#fig-3) | <a id="merits"></a>**6 · Intellectual merits**<br>How much of the gain comes from oversight?<br>[Literature map](figures_camera_ready/README.md#fig-8) · [Intersections](docs/talks/satquml/README.md#merit) · [Eight role combinations](figures_camera_ready/README.md#fig-3) |
| [<img src="docs/media/industry-examples.png" width="348" alt="Warehousing, payments and space exploration">](docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf#page=22) | <a id="impacts"></a>**7 · Practical impacts**<br>What would a field trial need to measure?<br>[Workload and fairness](docs/tutorials/adoption-theory.md#welfare) · [Evidence gaps](figures_camera_ready/README.md#fig-6) |

[Interactive labs](docs/tutorials/README.md#compare) · [Comparison tables](docs/talks/satquml/Q-CoTrust-Comparison-Tables.pdf)

<a id="first-result"></a>

## Reproduce your first result

[![Replication guide](docs/media/button-walk.png)](docs/WALKTHROUGH.md)
[![Open the seed-level data](docs/media/button-data.png)](results/reference_v2/seed_metrics.csv)
[![Open the result index](docs/media/button-index.png)](docs/replication-map.csv)
[![Figures and poster](docs/media/button-figures.png)](figures_camera_ready/README.md)

~~~bash
python scripts/check_first_result.py
~~~

| Default comparison · 30 paired runs | Net points per task | 95% interval |
| --- | ---: | ---: |
| Basic classical team · 111 − 000 | +0.076 | +0.070 to +0.083 |
| Equal safeguards · 111 − 001 | −0.003 | −0.009 to +0.003 |

<a id="folders"></a>
<a id="glossary-at-a-glance"></a>

## Cite the workshop paper

Luyao Zhang. *[Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark](https://openreview.net/forum?id=meGaGboi1G)*. NeurIPS 2026 SaTQuML Workshop.

[Machine-readable citation](CITATION.cff) · [SaTQuML v2 archive](https://doi.org/10.5281/zenodo.25125907) · [All versions on Zenodo](https://doi.org/10.5281/zenodo.25125906) · [Presentation and checksums](docs/talks/satquml/README.md) · [Replication map](docs/replication-map.csv)

[Folder index](docs/WALKTHROUGH.md#directory-index) · [Glossary](docs/GLOSSARY.md) · [Configuration](configs/) · [Code](src/qcotrust/) · [Tests](tests/) · [Data card](docs/DATA_CARD.md) · [Limits](docs/CLAIMS_AND_LIMITATIONS.md) · [Code license](LICENSE) · [Data license](LICENSE-DATA.md) · [AI use](docs/AI_USE.md)
