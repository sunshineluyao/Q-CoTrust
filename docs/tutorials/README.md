# Coordination 101

[Seven-step reading path](../../README.md#route) · [Comparison tables](#compare) · [Nine-minute talk](../talks/satquml/README.md) · [Glossary](../GLOSSARY.md) · [Run the lab](#lab)

Start with two people trying to meet. Then give each person private information and a deadline. The same questions carry over to robots choosing a destination and offices deciding whether a claim needs review.

## Choose a lesson

| Lesson | What you will work out | Python example |
| --- | --- | --- |
| [1. Economics](econ-101.md) | Why two equilibria can exist even if everyone wants to meet | [Payoff matrices and trees](notebooks/econ-101.ipynb) |
| [2. Distributed AI](ai-101.md) | How local evidence, delegation and review affect the team | [Mesa agents](notebooks/ai-101.ipynb) |
| [3. Quantum information](quantum-101.md) | How a Bell pair changes the odds of two actions | [PennyLane circuit](notebooks/quantum-101.ipynb) |
| [4. Robotics](robot-101/README.md) | Which of 64 joint plans work across nine starting pairs | [Robot replay](robot-101/replay.mp4) |
| [5. Adoption](adoption-theory.md) | When a pair beats local action and expert review | [Threshold checks](../../scripts/verify_adoption_theorem.py) |

[Compare classic papers, formulas, pseudocode and visuals](../talks/satquml/Q-CoTrust-Comparison-Tables.pdf)

## Follow one decision

**The robot game** asks whether two agents finish in the same room. Start at rooms 1 and 2. Both must take their higher exit to meet in room 3. The [nine starting pairs](figures/triangle-tree.svg) show why one successful replay cannot establish the expected success rate.

**The office game** asks whether a shared report is correct under a specified reporting rule. Its four private-signal pairs and paid review option produce different thresholds. [Follow the three game trees](one-claim.md) or [compare the two decision paths](../talks/satquml/README.md#decision).

<a id="compare"></a>

## Compare the disciplines

[Why each tool was chosen](../TOOLS.md) · [Formal proof](../RESEARCH_MAP.md#rq1) · [Counterexample testing](../RESEARCH_MAP.md#rq2) · [Computational experiments](../RESEARCH_MAP.md#rq3)

Read down the tables to follow the same problem from a meeting place to an adoption decision. Read across each row to see which assumption the corresponding code checks.

| Field and reading | Mathematical idea | Visual explanation |
| --- | --- | --- |
| [Economics · Nash, Schelling, Harsanyi and Aumann](econ-101.md#history) | Each player chooses an action given what they know. A local strategy maps a private observation $x$ to an action $a=f(x)$. | [Meeting matrix](../../README.md#background) · [Game tree](figures/gate-tree.svg) |
| [Team decisions · Marschak and Radner](adoption-theory.md#team101) · [Newell and Simon’s Turing lecture](https://doi.org/10.1145/360018.360022) | Choose local workers and rules in advance to maximize expected team payoff under limits on information and time. | [Two local records](figures/distributed-claim.svg) · [Human and AI actions](ai-101.md#human-ai) |
| [Quantum information · Bell, CHSH and the 2022 physics Nobel](quantum-101.md#references) | Measure a qubit with amplitudes $\alpha,\beta$. The probabilities are $\lvert\alpha\rvert^2$ and $\lvert\beta\rvert^2$. Two local measurements give a joint distribution. | [Bloch sphere and circuit](figures/bloch-and-pair.svg) · [Measurement branches](quantum-101.md#triangle-rooms) |
| [Robotics · Tucker et al. (2024)](robot-101/README.md) | Score the final locations $u,v$ with $\mathbf{1}\{u=v\}$. Average over all nine starts. | [Room tree](figures/triangle-tree.svg) · [Humanoid replay](robot-101/replay.mp4) |
| [Adoption · Working paper §2](../working-paper/README.md) | Compare $J_Q$ with the best available conventional score. | [Use or decline](../talks/satquml/README.md#decision) · [Three cutoffs](figures/conditional-adoption-slices.png) |
| [Evaluation · Working paper §7](adoption-theory.md#trained90) | Compare systems on the same random conditions, then quantify uncertainty across seeds. | [90 comparisons](figures/trained-price-quality-grid.png) · [Review workload](figures/review-workload-frontier.png) |

### From pseudocode to a reproducible output

| Python tool or implementation | Algorithm in words | Inspect the output |
| --- | --- | --- |
| [Nashpy and QuantEcon](robot-101/rendezvous.py#L35-L45) | Enumerate the plans, build a payoff matrix, then check whether one robot can gain by switching alone. | [8 × 8 joint plans](robot-101/all-64-plans.csv) |
| [Mesa](robot-101/rendezvous.py#L17-L34) | Give each agent its own start, apply its local rule and compare destinations. | [Nine starts](robot-101/mesa-trace.csv) |
| [PennyLane](robot-101/rendezvous.py#L53-L70) | Prepare a Bell pair, rotate each qubit by its room angle and sum the probabilities of the winning outcomes. | [36 branches](robot-101/bell-actions.csv) |
| [MuJoCo](robot-101/rendezvous.py#L144) | Replay a selected branch with prescribed joint positions. The motion illustrates what a win looks like. | [Scene](robot-101/scene.xml) · [Motion trace](robot-101/replay-trace.csv) |
| [Python threshold check](../../scripts/verify_adoption_theorem.py) | Find the best conventional plan, then compare its score with the pair route across prices and accuracies. | [525 cases](../../results/adoption_validation/theory_grid.csv) |
| [Research simulation](../../src/qcotrust/experiment.py) | Train each team, evaluate the policies under matched conditions and aggregate by seed. | [Default contrasts](../../results/camera_ready_sensitivity/matched_role_contrasts.csv) · [Extended grid](../../results/adoption_validation/trained_grid.csv) |

### Try the two branches of the decision timeline

This example uses standard Python. The three feasible routes share the same other costs. Change one input in each call and watch which route wins. On a tie the team keeps a conventional option.

~~~python
from math import sqrt

def choose(pair_price=0.055, review_fee=0.50, expert=0.96):
    local = 4.10 * 0.75 - 2.10
    review = 4.10 * expert - 2.10 - review_fee
    pair = 4.10 * (0.5 + sqrt(2) / 4) - 2.10 - pair_price
    if pair > max(local, review):
        return "Pair"
    return "Review" if review > local else "Local"

assert choose() == "Pair"
assert choose(review_fee=0.30) == "Review"
assert choose(pair_price=0.20) == "Review"
assert choose(expert=0.97) == "Review"
assert choose(expert=0.50, pair_price=0.50) == "Local"
~~~

The [full check](../../scripts/check_talk.py) also handles unavailable pairs and ineligible referrals. [Return to the theorem](../../README.md#theorem) or [compare the trained systems](../../README.md#results).

## Use a notebook

Choose a CPU runtime and run the cells in order. Each notebook includes its own teaching inputs. For a private checkout, open the downloaded notebook in Colab or authorize GitHub access.

[Economics in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Quantum in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [AI in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="lab"></a>

## Run the open-source lab

Use Python 3.12 and a terminal in the folder containing the project’s main README. A virtual environment is a folder that keeps the lab’s Python packages together. Run the first command once, then use the activation command for your system.

```bash
python3.12 -m venv .venv
```

On macOS/Linux

```bash
source .venv/bin/activate
```

On Windows PowerShell, create it with `py -3.12 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt
python scripts/coordination_101.py all
```

The install reads the project’s pinned packages. The labs then run offline on a CPU. Python searches finite strategy spaces, NumPy projects a Bell-state vector onto pairs of local measurement axes, and the repository’s stochastic sampler reproduces a finite run. A **seed** lets you repeat a set of random draws.

| Try | Command | Check |
| --- | --- | --- |
| Late messages | `python scripts/coordination_101.py econ --on-time 0.25` | Message and ideal pair both give $7/12$ for the triangle under equal costs. |
| Realizations versus the mean | `python scripts/coordination_101.py quantum --trials 3600 --seed 17` | Four binary clue types, two fair marginals, and sampled versus exact triangle success. |
| Cost of the pair | `python scripts/coordination_101.py ai --pair-fee 0.049` | The two best staffing choices tie in the teaching example. |
| Recompute study results | `python scripts/check_first_result.py` | Uses the 30 paired seed records to recover +0.076 and −0.003. Only standard Python is needed for this command. |

[Teaching code](../../scripts/coordination_101.py) · [Study implementation](../../src/qcotrust/) · [Full study walkthrough](../WALKTHROUGH.md) · [MIT license](../../LICENSE)

<a id="slides"></a>

## Presentation materials

[Current talk and decision timeline](../talks/satquml/README.md) · [Earlier presentation by slide](../talks/satquml/README.md#legacy) · [Teaching films](../../media/tutorials/README.md)

[Continue → 4 · Method and decision timeline](../../README.md#method) · [All seven questions](../../README.md#route)
