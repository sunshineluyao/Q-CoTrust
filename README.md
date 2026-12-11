# Q-CoTrust

[![Check one result](docs/media/button-check.png)](#reproduce-your-first-result)
[![Beginner glossary](docs/media/button-glossary.png)](docs/GLOSSARY.md)
[![Figures and poster](docs/media/button-figures.png)](figures_camera_ready/README.md)
[![Watch the 30-second highlight](docs/media/button-watch.png)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)
[![Read the workshop paper](docs/media/button-paper.png)](https://openreview.net/forum?id=meGaGboi1G)

**Can two robots meet in one move?**

[![A human starts the triangle game. Two humanoid robots move, then charts show how a message and access to a human reviewer change the results. Select the animation for the film with sound.](media/highlight/Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)

[Full MP4 with sound (0:30)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4) · [English captions](media/highlight/narration.srt) · [Speaker script and animation source](media/highlight/README.md)

**When does sharing a quantum pair help two sites make a better decision before a deadline?** Imagine two offices checking a claim. Each sees a different clue. They can act on local evidence, use a conventional message if it arrives in time, or use measurements on a pair of particles shared in advance. The last option can link their choices. Sending a clue from one office to the other still requires a message. The simulation charges each option for the resources it uses. [How the study works](figures_camera_ready/README.md#fig-1) · [Phone-size figure](docs/media/q-cotrust-hero-mobile.svg)

<picture>
  <source media="(max-width: 760px)" srcset="docs/media/q-cotrust-hero-mobile.svg">
  <img src="docs/media/q-cotrust-hero.svg" width="100%" alt="Two simulated sites share a quantum pair. The full system gains 0.076 per task over a classical team without safeguards. With equal safeguards the estimate is −0.003 and the interval includes zero.">
</picture>

At the study’s default prices, the complete system gains **+0.076** units of net value per task (value after costs) over a conventional team without the extra safeguards. Give that team the same checks, backup decision rule and access to review, and the difference is **−0.003**. Its 95% interval runs from **−0.009 to +0.003**, so the simulation leaves open which system leads. The teams, workers and pair supply were simulated on an ordinary computer. [Read the comparison](docs/GLOSSARY.md#how-to-read-the-results) · [Paired estimates](results/camera_ready_sensitivity/matched_role_contrasts.csv)

**New to the subject?** Start with [four economic laureates and their decision problems](docs/tutorials/econ-101.md#history) and [what makes a human–AI team distributed](docs/tutorials/ai-101.md#distributed-first). Work through the [bilingual 101 tutorials](docs/tutorials/README.md) in order: [economic coordination](docs/tutorials/econ-101.md), [qubits and entanglement](docs/tutorials/quantum-101.md), and [distributed human–AI decisions](docs/tutorials/ai-101.md). Each lesson includes a worked example and a runnable Python lab. [SaTQuML slides, bilingual speaker script and films](docs/talks/satquml/README.md). 中英双语，含公式推导、图解与可运行实验。 [One claim with a human and an AI](docs/tutorials/ai-101.md#human-ai) · [When a pair beats a late message / 纠缠何时胜过延迟的消息](docs/tutorials/ai-101.md#when-quantum-helps)。

[How to solve the team game](docs/tutorials/adoption-theory.md#team101) · [Compare fairness, expert workload and net value with and without a pair](docs/tutorials/adoption-theory.md#welfare) · [Follow the same claim through three game trees](docs/tutorials/one-claim.md)

[Paper and editable Overleaf source](docs/working-paper/README.md) · [Adoption region and three conditional theorems](docs/tutorials/adoption-theory.md#region) · [90 matched price–quality experiments](results/adoption_validation/README.md)

**Contents** · [101 tutorials](docs/tutorials/README.md) · [First result](#first-result) · [Glossary at a glance](#glossary-at-a-glance) · [Suggested order](#route) · [Folder-to-asset map](#folders) · [Results](#results) · [Figures and poster](figures_camera_ready/README.md) · [Citation and reuse](#cite)

<a id="first-result"></a>
## Reproduce your first result

Use Python 3.12. Download and unzip the repository using **Code → Download ZIP**, or clone it with Git. Open a terminal in the folder containing this README and run this command.

```bash
python3 scripts/check_first_result.py
```

On Windows, `py -3.12` can replace `python3`. The command uses only Python’s standard library. It recalculates both differences from individual simulation runs and checks them against the saved estimates. A *seed* identifies the random conditions shared by the compared systems. The three scenarios are averaged within each of 30 seeds. Look for `+0.076`, `-0.003` and `Both recomputed means match the archived estimates.` The intervals printed beside them come from the archive. [Inputs](results/reference_v2/seed_metrics.csv) · [Standalone check](scripts/check_first_result.py) · [Install the simulation environment](docs/WALKTHROUGH.md#setup)

## Glossary at a glance

| Term | What it means in this study |
| --- | --- |
| Entangled pair | Two quantum systems prepared together. Each site measures its share. Their outcomes can be correlated even when the sites cannot exchange a message before the deadline. |
| Classical baseline | The conventional strategy used for comparison. Which safeguards this team receives changes the question the comparison answers. |
| Safeguards | Rules that check whether a pair is usable, provide a conventional backup and allow eligible cases to go to review. |
| Net value per task | The task’s payoff after modeled costs. The unit is a point on the simulation’s scale. |
| Paired seed | The same set of random conditions is used for both teams. The study first compares the teams within each seed. |
| 95% interval | A range that shows how much the estimated average difference varies when the 30 seeds are resampled. If the range includes zero, either team could have the higher average. |

[Full beginner glossary](docs/GLOSSARY.md) · [Decode the three switches in `111` and `001`](docs/GLOSSARY.md#the-three-switches) · [Read a row of the results](docs/GLOSSARY.md#how-to-read-the-results)

<a id="route"></a>
## Suggested order

```mermaid
flowchart TD
  A["See the framework and poster"] --> B["Recalculate the two default-price means"]
  B --> C["Install the simulation tools and verify the archive"]
  C --> D["Run a small new simulation"]
  C --> E["Rebuild the eight figures"]
  D --> F["Rerun the study or change one assumption"]
  E --> F
```

[Open the poster](figures_camera_ready/README.md#poster) · [Follow the commands in order](docs/WALKTHROUGH.md) · [Browse the eight figures](figures_camera_ready/README.md)

<a id="folders"></a>
## Which folder contains what?

| Folder | When to open it | Reproducible asset or checkpoint |
| --- | --- | --- |
| [configs/](configs/) | Choose the size and rules of a run | [Small run](configs/smoke_v2.json), [30-seed study](configs/paper_v2.json) and [robot pilot](configs/robot_pilot_v1.json) |
| [src/qcotrust/](src/qcotrust/) | Trace how observations are generated | [Experiment runner](src/qcotrust/experiment.py), [two-robot model](src/qcotrust/rendezvous.py) and [statistical routines](src/qcotrust/stats.py) |
| [results/](results/) | Inspect the frozen evidence | [Original simulation](results/reference_v2/), [robot outcomes](results/robot_pilot_v1/), [price and review study](results/camera_ready_sensitivity/) and [seed-zero check](results/reproduction_seed0_20261003/) |
| [scripts/](scripts/) | Recalculate a result or rebuild an exhibit | [First estimate](scripts/check_first_result.py), [gallery builder](scripts/rebuild_gallery.py) and [price study](scripts/run_camera_ready_sensitivity.py) |
| [figures_camera_ready/](figures_camera_ready/README.md) | Find the figure in the paper or on the poster | [Eight final figures, their inputs and the workshop poster](figures_camera_ready/README.md) |
| [media/highlight/](media/highlight/README.md) | See two robots play one round, then compare the evidence | [30-second MP4](media/highlight/Q-CoTrust-30s.mp4), [English captions](media/highlight/narration.srt) and [instructions to regenerate the animation](media/highlight/README.md#rebuild-the-film) |
| [figures_v7/](figures_v7/README.md) | Trace the earlier figure set | [Original plot mapping](figures_v7/source_data_mapping_v7.json) and [concept drawings](figures_v7/concept/) |
| [artifacts/](artifacts/) | Check how an exhibit was made or validated | [Validation receipts](artifacts/camera_ready_validation/), [editable drawing inputs](artifacts/camera_ready_layout/input_vectors/) and [robot source map](artifacts/robot_pilot_v1/source_data_mapping_robot_pilot_v1.json) |
| [docs/](docs/) | Follow a recipe or look up a term | [Beginner glossary](docs/GLOSSARY.md), [replication guide](docs/WALKTHROUGH.md), [machine-readable figure index](docs/replication-map.csv), [data card](docs/DATA_CARD.md) and [method card](docs/METHOD_CARD.md) |
| [tests/](tests/) | Check model behavior and exact probabilities | [Robot protocol checks](tests/test_rendezvous.py) and [matched comparison tests](tests/test_camera_ready.py) |
| [.github/workflows/](.github/workflows/) | Inspect what GitHub runs on a change | [Continuous-integration workflow](.github/workflows/ci.yml) |

[Directory-by-directory index, including nested folders](docs/WALKTHROUGH.md#directory-index) · [Dependency versions](requirements.txt) · [Available Make commands](Makefile)

<a id="results"></a>
## Results and how to reproduce them

[![Replication guide](docs/media/button-walk.png)](docs/WALKTHROUGH.md)
[![Open the seed-level data](docs/media/button-data.png)](results/reference_v2/seed_metrics.csv)
[![Open the result index](docs/media/button-index.png)](docs/replication-map.csv)
[![MIT code license](docs/media/button-license.png)](LICENSE)

| Question | What the evidence says | Where to start |
| --- | --- | --- |
| What changes when oversight is equal? | The default-price estimate is −0.003 net value per task. The paired interval includes zero. | [Recalculate the estimate](#first-result) · [All eight role settings](figures_camera_ready/README.md#fig-3) |
| Can two robots meet in one move? | In the triangle game the exact chances are 5/9 with no message, 7/12 with an ideal pair and 2/3 with one timely yes-or-no message. | [Robot figure and source data](figures_camera_ready/README.md#fig-5) · [Rerun the pilot](docs/WALKTHROUGH.md#robots) |
| When do prices change the choice? | Of 18 tested pair and review price combinations, five intervals favor the full system, six include zero and seven favor the conventional system. | [Sensitivity figure](figures_camera_ready/README.md#fig-7) · [Rerun the price study](docs/WALKTHROUGH.md#prices) |
| How do learning, reliability and pair quality affect performance? | The benchmark follows training episodes and varies worker reliability and pair quality across specified conditions. | [Learning curves](figures_camera_ready/README.md#fig-2) · [Stress tests](figures_camera_ready/README.md#fig-4) |

The three application scenarios model work authorization, claim verification and public response. Their outcomes use normalized units. Applying the results to an investment or public review decision would require measured prices, delivery times and evidence from affected people. [Study design](docs/METHOD_CARD.md) · [Claim boundaries](docs/CLAIMS_AND_LIMITATIONS.md) · [Detailed benchmark comparisons](docs/RESULTS_SUMMARY.md)

<a id="cite"></a>
## Citation and reuse

Luyao Zhang, Duke Kunshan University. *Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark*. The workshop poster links to the original benchmark and robot archive. This repository also contains the later price and review sensitivity analysis. [Software citation](CITATION.cff) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Original replication archive](https://anonymous.4open.science/r/Q-CoTrust-11CE/)

[MIT code license](LICENSE) · [Data and original figure terms](LICENSE-DATA.md) · [AI use statement](docs/AI_USE.md)
