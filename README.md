# Q-CoTrust

<picture>
  <source media="(max-width: 760px)" srcset="docs/media/q-cotrust-hero-mobile.svg">
  <img src="docs/media/q-cotrust-hero.svg" width="100%" alt="Two sites share a quantum pair. The simulated gain is 0.076 points per task against a team without safeguards. With equal safeguards the estimate is −0.003 and the interval includes zero.">
</picture>

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University · NeurIPS 2026 SaTQuML

[![Read the workshop paper](docs/media/button-paper.png)](https://openreview.net/forum?id=meGaGboi1G)
[![Check one result](docs/media/button-check.png)](#first-result)
[![Figures and poster](docs/media/button-figures.png)](figures_camera_ready/README.md)

[Working paper](docs/working-paper/README.md) · [Nine-minute talk](docs/talks/satquml/README.md) · [Interactive tutorials](docs/tutorials/README.md) · [Replication guide](docs/WALKTHROUGH.md) · [Citation](#cite)

## Can two robots meet before a message arrives?

Each robot knows its own starting room. Both must move once. They succeed if they arrive in the same room. A supervisor can agree on a plan in advance, but cannot tell either robot where the other one starts.

[![Watch two humanoid robots attempt a handoff, followed by the comparison with equal review rights.](media/highlight/Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)

[Watch with sound · 30 seconds](media/highlight/Q-CoTrust-30s.mp4) · [English captions](media/highlight/narration.srt) · [Run the robot example](docs/tutorials/robot-101/README.md)

The best local plan succeeds **5 times in 9**. Sharing an ideal entangled pair raises that probability to **7 in 12**. The robots gain one extra meeting per 36 attempts on average. Neither learns the other’s location. What would that extra meeting be worth?

<a id="route"></a>

## What does each discipline contribute?

| Starting point | Question | Open the lab |
| --- | --- | --- |
| [Economics](docs/tutorials/econ-101.md#history) | Which plans can two people agree on before they separate? | [Nashpy and PyGambit](docs/tutorials/notebooks/econ-101.ipynb) |
| [Distributed AI](docs/tutorials/ai-101.md#distributed-first) | Who sees the evidence, takes action and reviews a decision? | [Mesa](docs/tutorials/notebooks/ai-101.ipynb) |
| [Quantum information](docs/tutorials/quantum-101.md#qubit) | How can two local readings be correlated without a message? | [PennyLane](docs/tutorials/notebooks/quantum-101.ipynb) |
| [Robotics](docs/tutorials/robot-101/README.md) | Which pairs of moves bring both robots to the same room? | [QuantEcon and MuJoCo](docs/tutorials/robot-101/rendezvous.py) |

[Compare the equations, algorithms and figures](docs/talks/satquml/Q-CoTrust-Comparison-Tables.pdf) · [Beginner glossary](docs/GLOSSARY.md)

<a id="results"></a>

## What changes when both teams can request review?

In three simulated settings, two sites coordinate work authorization, payment checks or public response. The benchmark separates three functions. **A** chooses a measurement policy. **I** supplies pairs of varying quality. **T** checks whether to use a pair, fall back to local action or request expert review.

At the default prices, the choice of comparison team changes the conclusion. Each estimate below is the full system’s score minus the comparison team’s score, after costs.

| Comparison team | Net points per task | 95% interval |
| --- | ---: | ---: |
| Classical team without the additional safeguards | +0.076 | +0.070 to +0.083 |
| Classical team with the same safeguards | −0.003 | −0.009 to +0.003 |

**With equal safeguards, the evidence leaves the winner uncertain.** The estimates average three tasks within each of 30 paired simulation runs. They describe simulated teams and supplies. Field performance remains an open question.

[Follow a decision from planning to review](docs/talks/satquml/README.md#decision) · [Read the theorem](docs/tutorials/adoption-theory.md#region) · [Inspect all 90 settings](results/adoption_validation/README.md) · [Download the estimates](results/camera_ready_sensitivity/matched_role_contrasts.csv)

<a id="first-result"></a>

## Reproduce your first result

From the repository root, run the following command with Python 3.12. It uses only the standard library.

~~~bash
python scripts/check_first_result.py
~~~

The script reads the individual simulation runs and checks both means against the archived estimates. To verify the robot probabilities, adoption thresholds and 90 matched settings as well, run <code>python scripts/check_talk.py</code>.

<a id="folders"></a>
<a id="glossary-at-a-glance"></a>

<details>
<summary><strong>Explore the code, data and figures</strong></summary>

| Resource | What you can do |
| --- | --- |
| [Walkthrough](docs/WALKTHROUGH.md#directory-index) and [glossary](docs/GLOSSARY.md) | Find a directory or decode the three role switches. |
| [Configurations](configs/) and [source code](src/qcotrust/) | Inspect the [robot model](src/qcotrust/rendezvous.py), [experiments](src/qcotrust/experiment.py) and [statistics](src/qcotrust/stats.py). |
| [Simulation records](results/reference_v2/) and [validation](results/adoption_validation/README.md) | Compare paired runs and trace published quantities. |
| [Figure index](docs/replication-map.csv) and [gallery](figures_camera_ready/README.md) | Match each chart to its source and reproduction command. |
| [Tests](tests/) and [workflow](.github/workflows/ci.yml) | Inspect the automatic checks. |
| [Data card](docs/DATA_CARD.md), [method card](docs/METHOD_CARD.md) and [limitations](docs/CLAIMS_AND_LIMITATIONS.md) | Check what the simulations can establish. |

</details>

<a id="cite"></a>

## Citation and reuse

Luyao Zhang. *Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark*. NeurIPS 2026 SaTQuML. [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Software citation](CITATION.cff) · [Original replication archive](https://anonymous.4open.science/r/Q-CoTrust-11CE/)

[MIT code license](LICENSE) · [Data and figure terms](LICENSE-DATA.md) · [AI use statement](docs/AI_USE.md)
