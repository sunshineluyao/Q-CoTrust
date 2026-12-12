# Q-CoTrust

[![Play the 30-second film with sound](docs/media/button-watch.png)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)
[![Browse 18 animations](docs/media/button-gallery.png)](media/tutorials/README.md)
[![Start the seven-step reading path](docs/media/button-guide.png)](#route)
[![Read the workshop paper](docs/media/button-paper.png)](https://openreview.net/forum?id=meGaGboi1G)
[![Open the 23 slides](docs/media/button-slides.png)](docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf)
[![Check one result](docs/media/button-check.png)](#first-result)

[![Watch two humanoid robots attempt a handoff, followed by the comparison with equal review rights.](media/highlight/Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)

[Captions](media/highlight/narration.srt) · [Source](media/highlight/README.md) · [9-minute script](docs/talks/satquml/nine-minute-talk.md)

### [Animation gallery · 18 films →](media/tutorials/README.md)

| [![Two workers choose actions using private clues](media/tutorials/previews/econ.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/econ.mp4) | [![The measurement axis changes the probabilities on the Bloch sphere](media/tutorials/previews/qubit.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/qubit.mp4) | [![Two humanoids walk to room 3 in a MuJoCo replay](media/tutorials/previews/replay.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/docs/tutorials/robot-101/replay.mp4) |
| :---: | :---: | :---: |
| [Econ 101](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/econ.mp4) | [Qubits](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/media/tutorials/qubit.mp4) | [Robots](https://github.com/sunshineluyao/Q-CoTrust/raw/5720cea235100b21a252b0ee2054147770ec291b/docs/tutorials/robot-101/replay.mp4) |

<a id="route"></a>

## Read the study in seven steps

| Read in order | Follow the evidence |
| --- | --- |
| [**1 · Background and motivation**](#background) | Why can people with the same goal miss each other? [Econ 101](docs/tutorials/econ-101.md#history) |
| [**2 · Research questions**](#questions) | What changes when humans delegate decisions? [AI 101](docs/tutorials/ai-101.md#distributed-first) · [Quantum 101](docs/tutorials/quantum-101.md#qubit) |
| [**3 · Application scenarios**](#scenarios) | Which moves earn a point? [Robot 101](docs/tutorials/robot-101/README.md) · [One claim](docs/tutorials/one-claim.md) |
| [**4 · Method**](#method) | Who chooses the rule, supplies the pair and authorizes its use? [Timeline](#timeline) · [Theorem](#theorem) |
| [**5 · Results**](#results) | Does the gain survive equal review rights? [Figures](figures_camera_ready/README.md) · [90 experiments](results/adoption_validation/README.md) |
| [**6 · Intellectual merits**](#merits) | How does the benchmark extend earlier work? [Literature map](figures_camera_ready/README.md#fig-8) |
| [**7 · Practical impacts**](#impacts) | What should a team measure before adoption? [Workload and fairness](docs/tutorials/adoption-theory.md#welfare) |

[Working paper and source](docs/working-paper/README.md) · [Run the labs](docs/tutorials/README.md) · [Repository map](#folders) · [Glossary](#glossary-at-a-glance)

<a id="background"></a>

## 1 · Background and motivation

### Where would you wait for a friend?

A station has a clock and a gate. You both want to meet. Each cell gives your score first and your friend’s second.

| You ↓ / Friend → | Clock | Gate |
| --- | :---: | :---: |
| **Clock** | **1, 1** | 0, 0 |
| **Gate** | 0, 0 | **1, 1** |

Both diagonal cells are **Nash equilibria**. Once you agree on either place, moving alone costs you the meeting. **Thomas Schelling** asked how people select the same place without an agreement. A prominent clock might draw both of you.

Now give each traveler a different view of the station. **John Harsanyi** showed how to model private information. **Robert Aumann** asked when each person would follow a recommendation from a mediator. These four economics laureates give us distinct questions about incentives, expectations, information and advice. [Read the original works and explore the game tree](docs/tutorials/econ-101.md#history).

### What changes when a human delegates the meeting?

A supervisor assigns a handoff to two robots. Each robot sees only its starting room and must move once. Robot A starts in room 1. If B starts in 2, the only meeting place is 3. If B starts in 3, they must meet in 2. **A sees exactly the same thing in both cases.**

A timely location update can change that choice. In this game even one well-chosen bit raises the best success rate from $5/9$ to $2/3$. When delivery is costly or too late, the team must decide how much coordination it can arrange in advance. [Test a delivery deadline](docs/tutorials/ai-101.md#when-quantum-helps).

[Next → 2 · What can be shared in advance?](#questions) · [Reading path ↑](#route)

<a id="questions"></a>

## 2 · Research questions

**Who knows what, and who acts?** In a **distributed human–AI system**, people define the goal and assign authority. Local workers or AI controllers act on different evidence. Later audits can inform the next assignment. They arrive too late to correct the current one. [Follow the workers in Mesa](docs/tutorials/notebooks/ai-101.ipynb).

**Can a shared resource change the odds?** A qubit yields one bit when measured. The team can distribute two entangled qubits in advance, one per site. Each site chooses how to measure its qubit using only its own observation. Each reading looks random, yet the two readings together can make useful combinations more likely. Neither site can learn the other’s clue this way. [Explore a qubit, a Bell pair and the circuit](docs/tutorials/quantum-101.md#pair).

**When is adoption responsible?** Here, adoption means using a prepared pair for a decision. The test is **expected net points per task** against the best feasible conventional alternative with the same oversight. Success, execution errors, resource costs and access to review all enter that comparison.

[Next → 3 · Work out which actions win](#scenarios) · [Reading path ↑](#route)

<a id="scenarios"></a>

## 3 · Application scenarios

### Robot handoff · Count destinations

In [Tucker and colleagues’ rendezvous game](docs/tutorials/robot-101/README.md), each robot starts independently in one of three equally likely rooms. Both must leave. A zero selects the lower-numbered exit and a one selects the higher. From rooms 1 and 2, the four possibilities are easy to check.

| A starts in 1 ↓ / B starts in 2 → | 0 → room 1 | 1 → room 3 |
| --- | --- | --- |
| **0 → room 2** | Swap rooms · 0 | Apart · 0 |
| **1 → room 3** | Apart · 0 | **Meet in 3 · 1** |

The team scores once, on arrival. With an ideal entangled pair, the two readings agree with probability $3/4$, but only **11** wins here. Its probability is $3/8$. The [MuJoCo replay](docs/tutorials/robot-101/replay.mp4) shows this successful branch.

<details>
<summary><strong>Derive the gain across all nine starts with Mesa and PennyLane</strong></summary>

Each robot needs one binary action for each of three rooms. That gives eight local plans per robot. [Enumerating all 64 plan pairs](docs/tutorials/robot-101/all-64-plans.csv) yields at most five meetings in nine starts. A shared lottery independent of the rooms only averages these plans.

The [PennyLane circuit](docs/tutorials/robot-101/rendezvous.py#L53-L70) uses angles of 0°, 60° and 120° for rooms 1, 2 and 3. For the first two rooms the probability of two ones is $(1+\cos 60^\circ)/4=3/8$. All three equal starts succeed with certainty. Each of the six distinct starts succeeds with probability $3/8$, although the winning bits depend on the rooms.

$$
p_Q=\frac{3+6(3/8)}{9}=\frac{7}{12},\qquad p_Q-p_C=\frac{7}{12}-\frac59=\frac1{36}.
$$

[Inspect the game tree](docs/tutorials/figures/triangle-tree.svg) · [Check the nine Mesa outcomes](docs/tutorials/robot-101/mesa-trace.csv) · [Sum the circuit branches](docs/tutorials/robot-101/bell-actions.csv)

</details>

### Three simulated workflows · Score a joint report

The same coordination problem arises when two sites hold different records. In the benchmark, the sites submit one bit each. An evaluator later combines the bits and checks the result against a target computed from both private signals. The **organization** earns the joint payoff and pays the costs.

| Workflow | What determines the target? | When do the submitted bits score as correct? |
| --- | --- | --- |
| Work authorization | Both sites authorize | Different bits if both authorize, equal bits otherwise |
| Claim verification | Either record has a warning | Different bits if either flags a warning, equal bits otherwise |
| Public response | Either site signals a need | Different bits if either signals a need, equal bits otherwise |

For a claim with one warning, **01** and **10** both encode a positive report. Neither bit alone says whether to approve the claim. This encoding lets the experiment compare policies under identical constraints. Whether a real workflow needs separate reporting is a question for field research.

[Inspect all four signal pairs](docs/tutorials/one-claim.md#decode) · [Read the scoring code](src/qcotrust/adapters.py) · [Compare the teaching tools](docs/tutorials/README.md#compare)

[Next → 4 · Decide whether to use the pair](#method) · [Reading path ↑](#route)

<a id="method"></a>

## 4 · Method

### What does a role-separated benchmark separate?

We switch three functions on and off independently. The eight combinations face the same tasks and random conditions. Read the digits of `111` in **A, I, T** order.

| Role | When it enters | What changes |
| --- | --- | --- |
| [**A · Analytical policy**](src/qcotrust/policies.py) | During training and before local measurement | Learns how each private signal selects a measurement angle. |
| [**I · Infrastructure**](src/qcotrust/network.py) | Before the decision and at consumption | Pairs arrive, wait, lose quality and cost resources when used. |
| [**T · Trust controls**](src/qcotrust/benchmark.py) | Before action, given current availability and eligibility | Checks quality, allows local fallback and permits expert review on eligible cases. |

The classical team `001` has the same safeguards as `111`. Comparing them tests the combined contribution of the learned rule and the supply system under equal oversight. [See the original framework](figures_camera_ready/README.md#fig-1) · [Decode the switches](docs/GLOSSARY.md#the-three-switches).

<a id="timeline"></a>

### Follow one eligible case through two possible decisions

[![A sets a policy. I supplies a pair. T compares local action, pair use and review. Cutting the review fee from 0.50 to 0.30 changes the best route.](docs/talks/satquml/Q-CoTrust-Decision-Timeline.png)](docs/talks/satquml/README.md#decision)

In this **solved office example**, a correct report earns $V=2$ points and an error loses $L=2.10$. For a route with success probability $p$ and cost $c$, the expected score is

$$
J(p,c)=pV-(1-p)L-c=(V+L)p-L-c.
$$

Local success is 75%. A ready pair gives about 85.36% success and costs 0.055. An expert succeeds on 96% of referrals. Compare all three expected scores before choosing and pay only for the chosen route.

| Review fee | Local | Pair | Expert | Best choice |
| ---: | ---: | ---: | ---: | --- |
| 0.50 | 0.975 | **1.34457** | 1.336 | Use the pair |
| 0.30 | 0.975 | 1.34457 | **1.536** | Request review |

<a id="theorem"></a>

### Theorem · When does the pair strictly improve the score?

For one eligible case, assume a ready pair, no timely message and equal other costs. Let $p_C$ and $p_Q$ be local classical and pair success, $h$ expert accuracy on referrals, $c_P$ the pair price and $c_R$ the review fee. Write $B=V+L$ and $D=B(p_Q-p_C)$.

$$
J_Q > \max(J_C,J_R)\quad\Longleftrightarrow\quad c_P < \min\{D,\ c_R+B(p_Q-h)\}.
$$

**Proof intuition.** A success in place of a failure is worth $B$. Subtract each alternative’s score from the pair score. The common loss cancels. The pair must cover its cost against both alternatives. Rearranging gives three ways to find the point at which the decision changes.

| Change one input at a time | Strict condition | Cutoff in the first row above |
| --- | --- | --- |
| Pair price | $c_P<\min\{D,c_R+B(p_Q-h)\}$ | Below 0.06357 |
| Review fee | $c_R>c_P+B(h-p_Q)$ and $c_P<D$ | Above 0.49143 |
| Expert accuracy | $h<p_Q+(c_R-c_P)/B$ and $c_P<D$ | Below 96.21% |

Cutoffs are rounded. Equality at a binding threshold gives a tie. If no pair is usable, choose the best feasible conventional route.

<details>
<summary><strong>From a single case to the general theorem in Section 2 of the working paper</strong></summary>

For fixed conditions and finite policy menus, let $b_\pi$ be the expected score of policy $\pi$ after other costs, and $n_{\pi P},n_{\pi R}$ its expected pair and review counts per case. Hold each policy’s outcomes and usage fixed when changing unit prices. Both menus retain the same conventional options.

Optional access strictly improves the optimum exactly when **some** feasible policy $\pi$ using a positive number of pairs in expectation beats **every** conventional policy $\rho$.

$$
n_{\pi P}c_P+(n_{\pi R}-n_{\rho R})c_R < b_\pi-b_\rho.
$$

Each comparison defines one side of a line in the price plane. Keep the overlap for each candidate, then combine the winning regions across candidates. Different referral patterns can produce more than one interval of review fees.

[Full proof](docs/tutorials/adoption-theory.md#region) · [Three conditional results](docs/tutorials/adoption-theory.md#slices) · [Plot the boundaries](docs/tutorials/figures/conditional-adoption-slices.png) · [Working paper and LaTeX](docs/working-paper/README.md)

</details>

[Next → 5 · Compare the predictions with trained teams](#results) · [Reading path ↑](#route)

<a id="results"></a>

## 5 · Results

<picture>
  <source media="(max-width: 760px)" srcset="docs/media/q-cotrust-hero-mobile.svg">
  <img src="docs/media/q-cotrust-hero.svg" width="100%" alt="Two sites share a quantum pair. The simulated gain is 0.076 points per task against a team without safeguards. With equal safeguards the estimate is −0.003 and the interval includes zero.">
</picture>

[![Figures and poster](docs/media/button-figures.png)](figures_camera_ready/README.md)

### When does better coordination pay?

**Robot handoff.** An ideal pair raises success from $5/9$ to $7/12$, adding one meeting per 36 attempts. The gain is worth $4.10/36$ points per attempt. After 0.085 points for computation, the pair and quality checks, **0.02889 points remain**. At 96% visibility, the robots still meet more often, yet the margin falls to **−0.01211**. [Check the robot costs](docs/tutorials/robot-101/adoption.csv) · [See the inventory experiment](figures_camera_ready/README.md#fig-5).

**Solved office cases.** The threshold rule agrees with exhaustive comparison in **525 of 525** combinations of prices, expert accuracy and pair visibility. The largest absolute difference between the held-out simulation and exact expected gain is 0.00413 points. [Validation code](scripts/verify_adoption_theorem.py) · [Exact cases](results/adoption_validation/theory_grid.csv).

### How much did trained teams gain?

The full study simulates workers, errors and limited supply. At the default pair price of 0.055, review fee of 0.95 and expert accuracy of 96%, the choice of baseline changes the answer. Each estimate averages three workflows within each of 30 paired simulation runs.

| Full system minus comparison team | Net points per task | Paired 95% interval |
| --- | ---: | ---: |
| `111 − 000` · Basic classical team | **+0.076** | +0.070 to +0.083 |
| `111 − 001` · Classical team with equal safeguards | **−0.003** | −0.009 to +0.003 |

**With equal safeguards the interval crosses zero.** These runs leave the winner uncertain. [Inspect the eight combinations](figures_camera_ready/README.md#fig-3) · [Download the paired estimates](results/camera_ready_sensitivity/matched_role_contrasts.csv).

### How robust is that conclusion?

![Across 90 price and accuracy combinations, simultaneous intervals favor the full system in 9 cells, the classical team in 24, and neither in 57.](docs/tutorials/figures/trained-price-quality-grid.png)

The extended study crosses six pair prices, three review fees and five expert accuracies. Using simultaneous 95% intervals across all 90 comparisons, **9 favor the full system, 24 favor the classical team and 57 are inconclusive**. All nine wins occur at pair prices of 0 or 0.01. These counts describe the selected grid. They cannot tell us how common profitable deployments are.

[Learning curves](figures_camera_ready/README.md#fig-2) · [Worker and pair quality](figures_camera_ready/README.md#fig-4) · [Original 18 price settings](figures_camera_ready/README.md#fig-7) · [Extended 90 settings](results/adoption_validation/README.md) · [Pointwise and simultaneous intervals](docs/tutorials/adoption-theory.md#trained90)

[Next → 6 · What did separating the roles reveal?](#merits) · [Reading path ↑](#route)

<a id="merits"></a>

## 6 · Intellectual merits

[Brunner and Linden](https://doi.org/10.1038/ncomms3057) connected quantum correlations to games with private information. Q-CoTrust asks when the change in attainable joint actions is worth purchasing once a team can also delegate work, decline a pair or seek review.

The distinction between **access and use** explains why the theory and experiment can differ. An optimal team can always ignore an optional resource. A trained policy can spend too much, use a weak pair or pass up review. Separating A, I and T also exposes how much of a measured gain could come from oversight available to classical teams.

[Original literature map · slide 21](figures_camera_ready/README.md#fig-8) · [Team decision theory](docs/tutorials/adoption-theory.md#team101) · [Compare literature, equations, algorithms and tools](docs/talks/satquml/Q-CoTrust-Comparison-Tables.pdf)

[Next → 7 · What would justify a field test?](#impacts) · [Reading path ↑](#route)

<a id="impacts"></a>

## 7 · Practical impacts

| Setting | What to measure before a trial |
| --- | --- |
| Warehouse handoffs | How often do location updates miss the deadline? What does a missed transfer cost? |
| Payment review | Which records can be combined directly? How accurate are reviewers on the cases they actually receive? |
| Remote robotics | How often can a controller obtain a usable resource before it must act? What local fallback remains available? |

These are candidate applications. The study uses simulated evidence. A field test would need measured delays, error costs, review workload and a check on who bears mistakes. If the records can already be pooled in time, include that option in the baseline.

[Workload and fairness](docs/tutorials/adoption-theory.md#welfare) · [Open research questions](figures_camera_ready/README.md#fig-6) · [Threat model](docs/THREAT_MODEL.md) · [Limits of the evidence](docs/CLAIMS_AND_LIMITATIONS.md)

[Next → Reproduce the results](#first-result) · [Reading path ↑](#route)

<a id="first-result"></a>

## Reproduce your first result

Open a terminal in the repository root with Python 3.12. These two checks use only the standard library.

~~~bash
python scripts/check_first_result.py
python scripts/check_talk.py
~~~

The first command recomputes **+0.076** and **−0.003** from the [paired seed records](results/reference_v2/seed_metrics.csv) and reads the intervals from the archive. The second checks the decision branches, robot probabilities, 525 solved cases, 90 trained settings and quality stress test.

### From the archive to a new experiment

~~~mermaid
flowchart TD
  A["Verify the archived means"] --> B["Set up the Python environment"]
  B --> C["Run a small simulation"]
  B --> D["Rebuild eight figures"]
  B --> E["Recheck the theorem"]
  C --> F["Rerun the paired study"]
  D --> G["Trace estimates to figures"]
  F --> G
  E --> H["Compare predicted and learned decisions"]
  G --> H
~~~

[1 · Install](docs/WALKTHROUGH.md#setup) · [2 · Small run](docs/WALKTHROUGH.md#small) · [3 · Rebuild figures](docs/WALKTHROUGH.md#gallery) · [4 · Full simulation](docs/WALKTHROUGH.md#full) · [5 · Robots](docs/WALKTHROUGH.md#robots) · [6 · Prices and review](docs/WALKTHROUGH.md#prices) · [7 · Extended validation](results/adoption_validation/README.md)

<a id="folders"></a>

## Repository map

[![Replication guide](docs/media/button-walk.png)](docs/WALKTHROUGH.md)
[![Open the seed-level data](docs/media/button-data.png)](results/reference_v2/seed_metrics.csv)
[![Open the result index](docs/media/button-index.png)](docs/replication-map.csv)

<details>
<summary><strong>Browse all top-level folders and trace their outputs</strong></summary>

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

</details>

<a id="glossary-at-a-glance"></a>

<details>
<summary><strong>Glossary at a glance</strong></summary>

| Term | What it means in this study |
| --- | --- |
| Entangled pair | Two quantum systems prepared together. Each site measures its share. Their outcomes can be correlated even when the sites cannot exchange a message before the deadline. |
| Classical baseline | The conventional strategy used for comparison. Which safeguards this team receives changes the question the comparison answers. |
| Safeguards | Rules that check whether a pair is usable, provide a conventional backup and allow eligible cases to go to review. |
| Net value per task | The task’s payoff after modeled costs. The unit is a point on the simulation’s scale. |
| Paired seed | The same set of random conditions is used for both teams. The study first compares the teams within each seed. |
| 95% interval | A range that shows how much the estimated average difference varies when the 30 seeds are resampled. If the range includes zero, either team could have the higher average. |

[Full beginner glossary](docs/GLOSSARY.md) · [Decode the three switches in `111` and `001`](docs/GLOSSARY.md#the-three-switches) · [Read a row of the results](docs/GLOSSARY.md#how-to-read-the-results)

</details>

[Method card](docs/METHOD_CARD.md) · [Data card](docs/DATA_CARD.md) · [Study results](docs/RESULTS_SUMMARY.md) · [Revision audit](docs/REVISION_AUDIT.md) · [Evidence record](docs/CAMERA_READY_EVIDENCE.md) · [Reproducibility](docs/REPRODUCIBILITY.md)

[Original replication archive](https://anonymous.4open.science/r/Q-CoTrust-11CE/) · [MIT code license](LICENSE) · [Data and figure terms](LICENSE-DATA.md) · [AI use statement](docs/AI_USE.md)

[Back to the films ↑](#q-cotrust) · [Seven-step reading path](#route)
