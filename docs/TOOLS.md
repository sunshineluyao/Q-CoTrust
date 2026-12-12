# Which tool answers which question?

[Install and run](QUICKSTART.md) · [Architecture and contribution](ARCHITECTURE.md) · [Optimization results](../extensions/bounds.json)

[Research map](RESEARCH_MAP.md) · [Run the labs](tutorials/README.md#lab) · [Study environment](WALKTHROUGH.md#setup) · [Proof environment](../formal/README.md#reproduce)

The same study uses different kinds of evidence. A game solver can check a strategy, a proof assistant can certify an implication, and a simulation can estimate how a learned policy performs. The choice below depends on what each step has to establish.

## Shared application scenario · Build the benchmark

A human sets the goal. Two sites act using different local information. A supervisor can authorize fallback or expert review. All methods use the same task and scoring rule within each comparison.

| Tool and established use | Capability that matters here | Q-CoTrust output |
| --- | --- | --- |
| [Nashpy](https://nashpy.readthedocs.io/en/stable/) · Two-player games | Best-response checks ask whether either robot could do better by changing its plan alone. | [Equilibrium check](tutorials/robot-101/rendezvous.py#L35-L46) on the 8 × 8 matrix. Enumeration separately finds the team maximum. |
| [QuantEcon](https://quanteconpy.readthedocs.io/en/latest/game_theory/normal_form_game.html) · Computational economics | A normal-form game packages both players' utilities. A second implementation can check the same candidate equilibrium. | [QuantEcon check](tutorials/robot-101/rendezvous.py#L39-L45) of the all-lower-exit plan. |
| [PyGambit](https://gambitproject.readthedocs.io/en/latest/pygambit.html) · Extensive-form games | Information sets keep histories indistinguishable when a player cannot observe the other site's record. | [Economics notebook](tutorials/notebooks/econ-101.ipynb) compares two information structures and enumerates pure equilibria. |
| [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) with HiGHS · Linear programming | Optimize a lottery over 16 rules subject to one guarantee for each private-signal pair. This distinguishes average performance from worst-case protection. | [Economics notebook](tutorials/notebooks/econ-101.ipynb) finds a 75% guarantee for the least favorable signal pair. |
| [Mesa](https://mesa.readthedocs.io/stable/) · Agent-based modeling | Separate agent objects let the reader inspect exactly which private observation each rule uses. | [Nine simulated starts](tutorials/robot-101/mesa-trace.csv) and [64 joint plans](tutorials/robot-101/all-64-plans.csv). |
| [PennyLane](https://docs.pennylane.ai/en/stable/code/api/pennylane.probs.html) · Quantum circuit simulation | A Bell-state circuit with local rotations returns the complete probability vector. Summing winning branches avoids judging a strategy from one draw. | [36 circuit outcomes](tutorials/robot-101/bell-actions.csv). At rooms 1 and 2, only outcome 11 meets in room 3. |
| [MuJoCo](https://mujoco.readthedocs.io/en/stable/overview.html) · Articulated robotics | A body model and joint coordinates turn one pair of actions into a visible handoff. The joints follow prescribed trajectories. | [Six-second replay](tutorials/robot-101/replay.mp4) and [trajectory](tutorials/robot-101/replay-trace.csv). Motion illustrates one branch. It supplies no estimate of success or walking stability. |
| [toqito](https://toqito.readthedocs.io/en/latest/) · Quantum information, optional extension | Optimizing an XOR game asks how well any allowed strategy can perform. Simulating a specified circuit answers a different question. | [Independent bound exercise](tutorials/one-claim.md#labs), outside the trained study. |

### Which rendezvous file should I open?

| Purpose | Implementation | What it produces |
| --- | --- | --- |
| Learn the robot game | [Teaching program](tutorials/robot-101/rendezvous.py) | Mesa traces, PennyLane probabilities and a MuJoCo replay. Rooms 1, 2 and 3. |
| Reproduce the research pilot | [Research module](../src/qcotrust/rendezvous.py) · [Experiment runner](../scripts/run_robot_pilot_v1.py) | Python enumerates protocols. NumPy implements joint probabilities and resource draws. pandas summarizes utility and pair use. Rooms 0, 1 and 2 label the same triangle. |
| Reproduce the three organizational tasks | [Task definitions](../src/qcotrust/adapters.py) · [Benchmark](../src/qcotrust/benchmark.py) · [Price grid](../scripts/validate_adoption_grid.py) | Simulations of work authorization, claim verification and public response. These runs generate the 90 matched settings. |

<a id="proof"></a>

## RQ1 · Deduction and mathematical proof

| Tool and established use | Why it fits | Inspect |
| --- | --- | --- |
| [Lean 4](https://lean-lang.org/doc/reference/latest/) · Interactive theorem proving | The kernel checks a proof for arbitrary finite menus. This is important because one candidate policy must beat every conventional policy simultaneously. | [Quantifiers and maxima](../formal/QCoTrust/Menus.lean) · [Axiom audit](../formal/Audit.lean) |
| [Mathlib](https://lean-lang.org/use-cases/mathlib/) · Formalized mathematics | Finite sets and attained maxima model the menus. Ordered-field lemmas justify division by a positive quantity. The `linarith` and `ring` tactics discharge algebraic steps. | [Three cutoffs](../formal/QCoTrust/Cutoffs.lean) · [Execution lemma](../formal/QCoTrust/Execution.lean) |

<a id="counterexamples"></a>

## RQ2 · Try to refute a stronger claim

| Tool and established use | Why it fits | Inspect |
| --- | --- | --- |
| [Z3](https://microsoft.github.io/z3guide/docs/logic/basiccommands/) · Satisfiability modulo theories | Ask whether a proposed rule can disagree with the actual scores. A satisfying assignment supplies a witness. An unsatisfiable query rules one out in the encoded domain. | [Higher success but lower value](../scripts/counterexample_success.smt2) · [Incorrect tie rule](../scripts/counterexample_tie.smt2) · [Four algebraic checks](../scripts/check_adoption.smt2) |
| [Python Fraction](https://docs.python.org/3/library/fractions.html) · Rational arithmetic | Exact numerators and denominators keep equality separate from a tiny positive gain. | [Boundary cases and separated price intervals](../scripts/conditional_adoption_regions.py#L46-L64) |

<a id="experiments"></a>

## RQ3 · Controlled computational experiments

[**Q-CoTrust**](SIMULATOR.md) runs the multi-agent experiment. Its [policy classes](../src/qcotrust/policies.py), [stock model](../src/qcotrust/network.py) and [episode loop](../src/qcotrust/benchmark.py) let the same cases test different combinations of policy, supply and oversight.

| Additional validation after the study | Scope |
| --- | --- |
| [Reference run](../scripts/recheck_reference.py) | Retrain 180 fits at the default setting and compare net scores. |
| [SimPy, arch and rliable](SIMULATOR.md#reproduce) | Reconstruct stock by age, resample matched seed vectors, and check the effect of trimming extreme runs. [Output](../results/adoption_validation/audit_rq3.json) |

| Tool and established use | Why it fits | Inspect |
| --- | --- | --- |
| [Python itertools](https://docs.python.org/3/library/itertools.html) · Combinatorial enumeration | The small strategy spaces can be exhausted. A direct search provides an independent check on the analytic rule. | [16 classical plans and 525 settings](../scripts/verify_adoption_theorem.py) |
| [NumPy](https://numpy.org/doc/stable/) · Numerical computing | Array operations, reproducible random streams and shared draws put competing policies on identical task sequences. | [Policy learning](../src/qcotrust/policies.py) · [Sampling](../src/qcotrust/quantum.py) · [Paired uncertainty](../src/qcotrust/stats.py) |
| [pandas](https://pandas.pydata.org/docs/) · Tabular analysis | Matching by scenario, prices and seed preserves the unit of comparison. Average within seed before resampling. | [Paired grid summary](../scripts/summarize_adoption_grid.py) and [90 rows](../results/adoption_validation/trained_grid.csv). |
| [Matplotlib](https://matplotlib.org/stable/) · Scientific visualization | Common axes, thresholds and interval classifications make it possible to distinguish a theoretical boundary from a learned result. | [Conditional ranges](tutorials/figures/conditional-adoption-slices.png) · [Matched results](tutorials/figures/trained-price-quality-grid.png) |

## Reproduce and communicate the evidence

| Tool | Purpose and limit |
| --- | --- |
| [Jupyter](https://jupyter.org/) and [ipywidgets](https://ipywidgets.readthedocs.io/en/stable/) | [Interactive notebooks](tutorials/README.md) keep assumptions, calculations and outputs together. Move one slider at a time to see what changes. |
| [Pycairo](https://pycairo.readthedocs.io/en/latest/) and [FFmpeg](https://ffmpeg.org/documentation.html) | The [film builder](../media/highlight/build_film.py) draws score bars, assembles the original robot replay, and encodes the video with captions. These tools communicate the results. |

The paper uses mathematical reasoning and computational experiments. The interactive lessons illustrate the mechanisms. Lean and Z3 are later verification additions. See the [pinned research packages](../requirements.txt), [robot lab packages](tutorials/robot-101/requirements.txt) and [Lean dependencies](../formal/lake-manifest.json).
