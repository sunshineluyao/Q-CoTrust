# Coordination 101

[Q-CoTrust](../../README.md) · [Nine-minute talk](../talks/satquml/README.md) · [Glossary](../GLOSSARY.md) · [Run the lab](#lab)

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
