# What does Q-CoTrust contribute?

[Install and run](QUICKSTART.md) · [Inspect one episode](SIMULATOR.md) · [Research questions](RESEARCH_MAP.md) · [Tool map](TOOLS.md)

**When does paying for a shared pair improve a team's expected net payoff under the same deadline and review rights?** Q-CoTrust makes this question testable by separating a coordination policy, a consumable resource and the organization that decides when to use them.

[![Original mechanism and three independent switches](talks/satquml/slide-12.jpg)](talks/satquml/Q-CoTrust-Interdisciplinary.pdf#page=12)

## Three disciplines share one decision

| Prior question | What enters this benchmark | What to hold fixed or measure |
| --- | --- | --- |
| Economics · [Bayesian games and Bell correlations](https://doi.org/10.1038/ncomms3057) | A common payoff, private clues and feasible alternatives | Same information deadline, reward, loss, pair price, expert fee and accuracy |
| AI · [Human–AI delegation](https://doi.org/10.1287/mnsc.2024.05684) and [learning entangled policies](https://arxiv.org/abs/2602.08965) | Local decisions, executor selection, noisy execution and delayed audits | Same case streams, error and cost assumptions, access to review and fallback |
| Quantum physics · [Graph rendezvous](https://doi.org/10.1088/1367-2630/ad78f8) and [binary teams](https://arxiv.org/abs/2307.01762) | Local measurements on a shared pair, finite storage, arrivals and decay | Record availability, visibility, use, certification and the conventional policy ceiling |

The contribution is the joint evaluation design. A policy can coordinate successfully yet fail to pay for its inputs. Oversight can create an apparent advantage even if no pair is used. The references illustrate the intellectual starting points. They do not establish an exhaustive priority claim.

## Where does learning happen?

| Layer | Implementation | Output |
| --- | --- | --- |
| Original environment | [Python loop](../src/qcotrust/benchmark.py) and [case generator](../src/qcotrust/adapters.py) | Two sites choose under local information. The environment evaluates the task target, charges costs and schedules audits over 12 decisions. |
| A · Analytical policy | [QuantumCorrelationPolicy](../src/qcotrust/policies.py) | Gradient ascent adjusts local angles using the analytical expected success. A can run without consuming a stored pair. |
| I · Infrastructure | [PairStock](../src/qcotrust/network.py) | State transitions track arrivals, decay and consumption. This part does not learn. |
| T · Trust and oversight | [ContextualGate and TrustTracker](../src/qcotrust/policies.py) | A contextual table learns from net reward. Beta estimates update with delayed evidence. Eligibility rules restrict expert use. |
| Learning baselines | [TabularMAPPO](../src/qcotrust/policies.py), following the [MAPPO approach](https://papers.nips.cc/paper_files/paper/2022/hash/9c1535a02f0ce079433344e14d910597-Abstract.html) | Local action tables and a centralized critic for comparison methods. The full team's conventional fallback uses a rule. |
| Robot teaching model | [Nashpy, QuantEcon, PennyLane, Mesa and MuJoCo](tutorials/robot-101/rendezvous.py) | Check best responses, calculate probabilities, trace moves and replay one successful trajectory. |
| Added environment interface | [PettingZoo ParallelEnv](../extensions/rendezvous_env.py) with [Gymnasium spaces](https://gymnasium.farama.org/api/spaces/fundamental/) | Simultaneous actions for the one-step robot task. The original organizational runs used a custom environment and training loop without OpenAI Gym. |

All eight switch combinations face matched cases. The 111 minus 000 comparison measures the package. Holding T on for both teams, 111 minus 001 estimates the joint addition of A and I. In the reference setting the two estimates are +0.076 and −0.00315 points per case. The latter interval includes zero. The 001 routing table can attempt certification and pay for a failed attempt. A useful future sensitivity analysis would remove this unavailable action and retrain. The implemented comparator cannot establish the globally optimal classical policy.

## Separate three kinds of evidence

| Exercise | Question | Outcome |
| --- | --- | --- |
| Solved eligible case | Does one pair policy beat both local handling and review? | [Lean and Mathlib](../formal/README.md) check the finite-menu rule. Subsequent HiGHS optimization matches all 525 option values. 219 show strict gains. |
| Robot pilot | Can more success still mean lower net payoff? | [Z3 witness](../scripts/counterexample_success.smt2). At 96% visibility the fixed pair earns 0.01211 fewer points than local handling. |
| Trained organizational policies | When do trained teams outperform the equally supervised comparison? | [90 settings](../results/adoption_validation/README.md). The full team leads in 9, the conventional team in 24 and 57 remain unresolved. |

## Additional optimization checks

[CVXPY](https://www.cvxpy.org/tutorial/solvers/index.html) formulates two different optimization problems in [solve_bounds.py](../extensions/solve_bounds.py). [HiGHS](https://highs.dev/) maximizes mean success over mixtures of 64 fixed joint plans. [Clarabel](https://clarabel.org/stable/) solves a positive semidefinite relaxation for the two sets of three binary measurements. Both checks concern the no-message pilot with uniform independent starts.

In the pilot the single-party terms cancel after averaging over starts. With unit measurement vectors, the constant term is 1/3 and the correlation coefficient matrix is C = (3I − vvᵀ)/36, where v = (1, −1, 1). Its largest singular value is 1/12. Stacking the three vectors on each side gives squared Frobenius norms of 3 on both sides. Cauchy–Schwarz therefore bounds the correlation contribution by 3/12. The [PennyLane probabilities](tutorials/robot-101/bell-actions.csv) attain 1/3 + 1/4 = 7/12. The best classical plan reaches 5/9.

**Price at a tie** = 4.10 × (pair success − 5/9) − 0.018 − 0.012. The pair earns a strict gain below this price. At a quote of 0.055, visibility must exceed approximately 97.18% for this specified Bell strategy. [Try another price](QUICKSTART.md#2-change-one-price-or-quality).

These post-study checks add an interoperable pilot and independent numerical comparisons. The original trained results, synthetic data and policy definitions remain unchanged.
