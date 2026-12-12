# Q-CoTrust | The rendezvous demonstration

[Reading path](../../../README.md#route) · [3 · Scenarios](../../../README.md#scenarios) · [Next → 4 · Method](../../../README.md#method)

This teaching extension runs the same two-agent meeting task in Mesa, PennyLane and MuJoCo. It follows the one-step, no-wait, check-later protocol in Tucker et al. (2024), [Quantum-assisted rendezvous on graphs](https://doi.org/10.1088/1367-2630/ad78f8), and the human-supervised robot pilot in the Q-CoTrust working paper. The station labels run from 1 to 3. The supervisor sets a policy before the move and observes the outcome afterward.

## Why are there two files called rendezvous.py?

*Rendezvous* means meeting at the same place. These are two Python files written for Q-CoTrust.

| Goal | Open this file | What it does |
| --- | --- | --- |
| See the decision | [Teaching program](rendezvous.py) | Mesa assigns destinations. PennyLane computes four possible pairs of readings for each start. MuJoCo shows the two humanoids following one successful branch. |
| Reproduce the study | [Research module](../../../src/qcotrust/rendezvous.py) | [Enumerate classical strategies](../../../src/qcotrust/rendezvous.py#L98-L165), [compute exact quantum probabilities](../../../src/qcotrust/rendezvous.py#L47-L84) and [simulate limited stock and charges](../../../src/qcotrust/rendezvous.py#L271-L365) with Python, NumPy and pandas. |

[Why each tool fits](../../TOOLS.md) · [Research pilot instructions](../../WALKTHROUGH.md#robots) · [Counterexample at 96% visibility](../../RESEARCH_MAP.md#rq2)

## Reproduce the live example

Use Python 3.12. Install the packages with `python -m pip install -r requirements.txt`. From this folder, run `python rendezvous.py`. The rendering step expects FFmpeg and EGL on Linux. For just the calculations run `SKIP_RENDER=1 python rendezvous.py`. A pre-rendered replay is included. On machines with a graphical desktop, setting MUJOCO_GL to glfw is also possible.

- Slide 7 uses the first nine state evaluations in mesa-trace.csv. In all-64-plans.csv the row and column order is 000 through 111. Each triple lists decisions at 1, 2 and 3. Zero selects the lower-numbered neighbor. Nashpy and QuantEcon verify a pure equilibrium.
- Slides 9–11 use the two-qubit model in the supplied Quantum 101 notebook. bell-actions.csv contains conditional branch probabilities for each starting pair. Each group of four sums to one. The probability of a meeting is the sum of probabilities on winning branches.
- replay.mp4 uses a selected successful branch from rooms 1 and 2, with readings 11. The dots count the room labels. The XML scene and trace describe a kinematic replay with two articulated humanoids. Joint angles are prescribed. The replay does not test walking stability. Motion does not determine the success estimates.
- Slides 15–17 use exact averages over nine equally probable starts and model costs. adoption.csv shows the change in expected points at a fixed pair quality. Paper Figure 9c instead averages over a changing inventory.

The 90-condition study used the paper's separate research implementation. These teaching files do not retrain those policies or claim real-world deployment. [Paper code and tutorials](https://github.com/sunshineluyao/Q-CoTrust).


## Room numbers

The slides and this tutorial label the rooms 1, 2 and 3. In the [research module](../../../src/qcotrust/rendezvous.py) the same rooms are numbered 0, 1 and 2. A tutorial call on rooms 1 and 2 therefore corresponds to research inputs 0 and 1. The local action bits never change.

[Watch the replay](replay.mp4) | [Inspect the branch probabilities](bell-actions.csv) | [Return to the interdisciplinary table](../../talks/satquml/Q-CoTrust-Comparison-Tables.pdf)

[Reading path](../../../README.md#route) · [3 · Scenarios](../../../README.md#scenarios) · [Next → 4 · Method](../../../README.md#method)
