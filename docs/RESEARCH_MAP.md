# Q-CoTrust · Research questions, methods and findings

[Visual guide](../README.md#route) · [23-slide PDF](talks/satquml/Q-CoTrust-Interdisciplinary.pdf) · [Working paper](working-paper/README.md) · [Verify the proof steps](#verification)

**Integrated question.** When does an entangled pair improve a distributed human–AI team's decisions enough to justify its cost, and how can a role-separated benchmark test that claim?

| Phrase in the title | Meaning in the study |
| --- | --- |
| Distributed human–AI systems | Two sites see different clues. Each assigns a local human or AI executor before a shared deadline. The team bears the joint outcome and its costs. |
| Responsible quantum adoption | Compare using one pre-distributed pair with the best feasible alternative under equal oversight. The outcome is expected net points per task. |
| A role-separated benchmark | Switch the analytical rule (A), pair infrastructure (I) and trust controls (T) independently. Test all eight combinations under matched conditions. |

## Two questions answer the integrated question

| Research question | Method and scientific reasoning | Open-source implementation | Finding |
| --- | --- | --- | --- |
| [**RQ1**](#rq1) · Under what conditions does a pair strictly improve the best feasible decision? | **Method 1 · Deduction.** Compare expected payoffs, derive necessary and sufficient conditions, and test the boundaries. | Algebra, Python, NumPy and exact fractions. [Lean and Z3 verification](#verification) added after the paper. | **Finding 1.** A pair must cover its cost against every feasible alternative. Lower review fees or better experts can reverse the decision. |
| [**RQ2**](#rq2) · Do trained teams achieve that gain when both receive the same safeguards? | **Method 2 · Controlled computational experiment.** Vary roles and prices, pair simulation runs and estimate uncertainty. | [Python benchmark](../src/qcotrust/), NumPy, pandas and Matplotlib | **Finding 2.** At default prices the matched estimate is −0.003 with a 95% interval of [−0.009, +0.003]. Across 90 settings, 9 favor the full system, 24 favor the classical team and 57 are inconclusive. |

This is a **theoretical and computational study**. RQ1 describes an optimum. RQ2 measures what learned policies achieve. An optimal team can decline the pair, while a trained policy can overpay. The two labels organize the working paper for readers. All benchmark workers, pairs and outcomes were simulated on conventional computers.

<a id="rq1"></a>

## RQ1 → Method 1 → Finding 1 · Derive the adoption rule

Each row is a component of RQ1. References use the [working paper](working-paper/Q-CoTrust-Singapore-Working-Paper.pdf) numbering. The teaching tools illustrate the games separately from the study implementation.

| Subquestion | Method and reasoning | Open tools and evidence | Finding |
| --- | --- | --- | --- |
| **1.1** What can local plans achieve? | Constructive proof and exhaustive enumeration of a published three-room game, §3 | [Research solver](../src/qcotrust/rendezvous.py) · [Nashpy, QuantEcon and Mesa teaching lab](tutorials/robot-101/README.md) | The best of 64 deterministic plan pairs meets in 5 of 9 starts. Mixing plans cannot improve the maximum. |
| **1.2** What changes with entanglement? | Derive the joint measurement probabilities and sum winning branches, §3 | [PennyLane demonstration](tutorials/robot-101/bell-actions.csv) · [MuJoCo replay](tutorials/robot-101/replay.mp4) | The ideal protocol meets with probability 7/12, a gain of 1/36. The replay shows one branch. |
| **1.3** How does execution change the gain? | Condition on independent worker errors, §3 | [Python execution model](../scripts/coordination_101.py#L92-L118) · [AI lab](tutorials/notebooks/ai-101.ipynb) | At reliabilities 0.9 and 0.8, a 10-point intended success gain becomes 4.8 percentage points. The separate staffing example breaks even at a fee of 0.049. |
| **1.4** When is optional access valuable? | Deduction over finite policy menus, Theorem 1 | [Proof](tutorials/adoption-theory.md#region) · [Lean 4 + Mathlib](../formal/QCoTrust/Menus.lean#L89) · [Z3 comparison](../scripts/check_adoption.smt2) | Some pair-consuming policy must beat every conventional policy. Compare all alternatives for each candidate, then combine the winning regions. |
| **1.5** How expensive can the pair be? | Hold review fee and expert success fixed, Theorem 1a | [Conditional ranges](tutorials/figures/conditional-adoption-slices.png) · [Code](../scripts/conditional_adoption_regions.py) | In the solved case, the pair price must stay below about 0.06357. |
| **1.6** When does expert review win? | Hold pair price and expert success fixed, Theorem 1b | [Decision timeline](talks/satquml/README.md#decision) | The pair needs a review fee above roughly 0.49143. A cut from 0.50 to 0.30 makes review optimal. |
| **1.7** How good can the expert be? | Hold both prices fixed, Theorem 1c | [Three comparisons](tutorials/adoption-theory.md#slices) · [All cutoffs](../results/adoption_validation/conditional_slices.csv) | Pair use wins below about 96.21% conditional expert accuracy. At 97%, review wins. |
| **1.8** Must a single review cutoff exist? | Construct a counterexample with different referral rates, §2 | [Exact fraction checks](../scripts/conditional_adoption_regions.py) | One finite menu gives two winning ranges, [0, 0.80) and (1.05, ∞). |
| **1.9** Do the formulas agree with direct scoring? | Independent enumeration and Monte Carlo validation, §7.1 | [Python itertools and NumPy](../scripts/verify_adoption_theorem.py) · [Results](../results/adoption_validation/theory_checks.json) | All 525 settings agree. The largest absolute simulation error in expected gain is 0.00413 points. |

**Reference case for 1.5–1.7.** Pair price 0.055, review fee 0.50, expert accuracy 96%, local success 75%, ideal pair success about 85.36%. Vary one input at a time. Ties give no strict gain. This example assumes an eligible case, a ready pair and no timely message.

[![Decision timing and two choices](talks/satquml/Q-CoTrust-Decision-Timeline.png)](talks/satquml/README.md#decision)

<a id="rq2"></a>

## RQ2 → Method 2 → Finding 2 · Test realized value

Both teams see the same simulated task streams. Each condition averages three workflows within 30 paired seeds. The default experiment uses a 0.95 review fee. The role order is A, I, T.

| Subquestion | Method and reasoning | Open tools and evidence | Finding |
| --- | --- | --- | --- |
| **2.1** Does the complete system improve on the basic team? | Controlled baseline comparison, §7.3 | [Python training](../src/qcotrust/experiment.py) · [Learning curves](../figures_camera_ready/README.md#fig-2) | The full system scores 0.389 versus 0.313. The paired difference is +0.076. The full team uses pairs on 19.6% of tasks. |
| **2.2** Which task constraints matter? | Factorial intervention on information, payoff coupling and communication, §7.4 | [Eight conditions](RESULTS_SUMMARY.md) · [Python configuration](../configs/paper_v2.json) | The +0.076 difference under local information, joint rewards and restricted communication falls to +0.004 with one timely bit. |
| **2.3** Which roles contribute? | Switch A, I and T in all eight combinations, §7.4 | [NumPy policies](../src/qcotrust/policies.py) · [Figure 3](../figures_camera_ready/README.md#fig-3) | Alone against 000, A adds 0.091, I adds 0.006 and T adds 0.080. These effects depend on the other switches. |
| **2.4** Does a gain survive equal oversight? | Matched comparison of 111 and 001 with a paired bootstrap, §§7.2–7.4 | [Python check](../scripts/check_first_result.py) · [Contrasts](../results/camera_ready_sensitivity/matched_role_contrasts.csv) | −0.003 [−0.009, +0.003]. The interval includes zero. This comparison changes A and I together. |
| **2.5** Does the answer change across prices and expert accuracy? | Six pair prices × three review fees × five expert accuracies. Simultaneous 95% intervals, §7.2 | [Training](../scripts/validate_adoption_grid.py) · [NumPy and pandas bootstrap](../scripts/summarize_adoption_grid.py) | All 9 full-system leads occur at prices of 0 or 0.01. All 24 classical leads occur at 0.10 or 0.20. |
| **2.6** Does the review-fee effect follow a U shape? | Test both endpoint contrasts jointly across 30 slices, §7.2 | [Paired shape tests](../results/adoption_validation/review_shape.csv) | No slice has both endpoint contrasts simultaneously above zero. The constructed example in RQ1 establishes possibility only. |
| **2.7** Do reliability and pair quality affect usage and value alike? | Controlled stress tests, §7.5 | [Stress plots](../figures_camera_ready/README.md#fig-4) · [Reproduction](../scripts/check_talk.py) | Raising visibility from 0.72 to 0.96 changes pair use from 0% to 23.4%, while gain against 000 moves from +0.032 to +0.036. |
| **2.8** Does higher task success cover robot costs? | Independent game structure and resource sensitivity, §7.6 | [Python pilot](../src/qcotrust/rendezvous.py) · [Figure 5](../figures_camera_ready/README.md#fig-5) | Visibility above 88.89% improves success. Covering the 0.085 charge takes more than 97.18% visibility. |
| **2.9** What carries over to practice? | External validity assessment, §8 and Appendices D and G | [Field questions](../figures_camera_ready/README.md#fig-6) · [Workload and fairness](tutorials/adoption-theory.md#welfare) | Field evidence is still needed on deadlines, reliability, supply cost, burdens and appeals. The trial designs are proposals. |

[![Simultaneous intervals across the 90 matched settings](tutorials/figures/trained-price-quality-grid.png)](../results/adoption_validation/README.md)

<a id="verification"></a>

## Proof and counterexample checks

The [paper's proof](tutorials/adoption-theory.md#region) subtracts the best conventional scores from the score of a candidate policy. For one eligible case, let $B$ be the value of turning a failure into success. Let $p_C,p_Q,h$ be classical, pair and expert success probabilities and $c_P,c_R$ the pair price and review fee. The pair wins exactly when

$$
c_P < \min\{B(p_Q-p_C),\ c_R+B(p_Q-h)\}.
$$

[Z3](https://github.com/Z3Prover/z3) is an additional repository check introduced after the paper. We ask it to find a real-valued assignment where a derived rule disagrees with direct payoff comparison. Four `unsat` responses verify the encoded equivalences over the stated domains. The fourth checks the policy-by-policy inequality. Lean additionally checks the quantifiers over finite policies and the maxima. The model assumptions still need scientific justification.

| Verification | Input | Expected response |
| --- | --- | --- |
| [Lean 4 + Mathlib](../formal/README.md) · Theorem 1, its price ceiling, 1a–1c and the execution lemma | [Proof sources](../formal/QCoTrust/) · [Axiom audit](../formal/Audit.lean) | 22 declarations including supporting lemmas, with only the three standard axioms used. |
| Theorems 1a, 1b and 1c, followed by the general pairwise inequality | [Four disagreement tests](../scripts/check_adoption.smt2) | `unsat` four times |
| Deliberately allow an equality at the pair-price ceiling | [Counterexample](../scripts/counterexample_tie.smt2) | `sat` at a pair price of 1/4. Local scores 2 and both other routes score 9/4. The weaker rule incorrectly accepts a tie. |
| Finite numerical cross-check | [Enumeration](../scripts/verify_adoption_theorem.py) · [Thresholds](../scripts/conditional_adoption_regions.py) | 525 rows agree across all three cutoffs. Python `Fraction` checks exact ties. Matplotlib draws the ranges. |

Run from the repository root with the Z3 command-line program on your path. The checks were tested with Z3 4.13.3. The second file should find a counterexample. An `unknown` response settles neither question.

~~~sh
z3 scripts/check_adoption.smt2
z3 scripts/counterexample_tie.smt2
~~~

For the independent numerical check, install the [study dependencies](../requirements.txt). The commands write to a new directory so the archived evidence is preserved.

~~~sh
python scripts/verify_adoption_theorem.py --out build/checks
python scripts/conditional_adoption_regions.py --data build/checks --figures build/figures
~~~

**Lean verification.** The [finite-menu proof](../formal/QCoTrust/Menus.lean), [three cutoffs](../formal/QCoTrust/Cutoffs.lean) and [execution identity](../formal/QCoTrust/Execution.lean) passed Lean 4.19.0 with Mathlib. [Reproduce the check and inspect its assumptions](../formal/README.md#reproduce). The simulation estimates and field assumptions require independent evaluation.

[Research guide](../README.md#route) · [Full replication instructions](WALKTHROUGH.md) · [Tools by discipline](tutorials/README.md#compare)
