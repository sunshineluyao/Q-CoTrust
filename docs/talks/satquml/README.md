# Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

Luyao Zhang · Duke Kunshan University · NeurIPS 2026 SaTQuML

[**Open the 23 slides**](Q-CoTrust-Interdisciplinary.pdf) · [**Download animated PowerPoint**](Q-CoTrust-NeurIPS-2026.pptx) · [File checksums](SHA256SUMS) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G)

The PowerPoint opens with the main talk and includes hidden slides for discussion. The PDF contains the projected slides. To check the numerical examples and matched comparisons, run `python scripts/check_talk.py` from the repository root with Python 3.12.

[30-second film](../../../media/highlight/Q-CoTrust-30s.mp4) · [Closing film](../../../media/highlight/Q-CoTrust-Clock.mp4) · [Reading guide](Q-CoTrust-Reading-Guide.md) · [GitHub releases](https://github.com/sunshineluyao/Q-CoTrust/releases) · [Evidence by slide](nine-minute-talk.md) · [Comparison tables](Q-CoTrust-Comparison-Tables.pdf) · [Research map](../../RESEARCH_MAP.md) · [Earlier PDFs](#legacy)

<a id="fields"></a>

[![Three disciplines meet in a supervisor’s decision about a shared pair](slide-01.jpg)](Q-CoTrust-Interdisciplinary.pdf#page=1)

| Slides | Question | Explore the evidence |
| --- | --- | --- |
| 2–3 · Background and motivation | Why can a team with a shared goal miss a meeting? | [Coordination game](../../tutorials/econ-101.md#history) |
| 4 · Research questions | When does coordination pay after costs? | [Three research questions](../../RESEARCH_MAP.md) |
| 5–6 · Application scenarios | Who delegates, acts and checks the outcome? | [Robot task](../../tutorials/robot-101/README.md) and [AI 101](../../tutorials/ai-101.md) |
| 7–14 · Method | What changes when policy, supply and oversight vary separately? | [Tools](../../TOOLS.md), [decision timeline](#decision) and [Lean proofs](../../../formal/README.md) |
| 15–20 · Results | What survives equal oversight? | [Simulator checks](../../SIMULATOR.md) · [Counterexample](../../../scripts/counterexample_success.smt2) and [90 comparisons](../../../results/adoption_validation/README.md) |
| 21 · Intellectual merits | Where do the disciplines meet? | [Literature](#merit) |
| 22 · Practical impacts | What could an organization measure before a pilot? | [Candidate trials](#trial) |
| 23 · Looking ahead | Whose time could better coordination give back? | [Future research](#future) |

## How the three roles fit together

[![Roles, learning rules and the equal-oversight comparison](slide-12.jpg)](../../ARCHITECTURE.md)

[Install and run](../../QUICKSTART.md) · [Pilot API](../../../extensions/rendezvous_env.py) · [Optimization bounds](../../../extensions/bounds.json)

<a id="merit"></a>

## What the three fields contribute

[![Original literature figure and the three disciplinary intersections](slide-21.jpg)](Q-CoTrust-Interdisciplinary.pdf#page=21)

| Intersection | Related work | What Q-CoTrust tests |
| --- | --- | --- |
| AI and economics | [Fügener, Walzner and Gupta (2026)](https://doi.org/10.1287/mnsc.2024.05684) on human and AI work allocation | How much of an intended gain remains after execution errors? |
| AI and quantum physics | [DeRieux and Saad (2025)](https://openreview.net/forum?id=cR5GTis5II) on entangled multi-agent learning | What does a learned policy achieve with finite, noisy supply? |
| Economics and quantum physics | [Brunner and Linden (2013)](https://doi.org/10.1038/ncomms3057) on Bayesian games and Bell correlations | Is the gain worth paying for when expert review is also available? |
| All three | [Q-CoTrust](../../RESEARCH_MAP.md) | What is the incremental team payoff after costs under equal oversight? |

<a id="trial"></a>

## What would a field trial measure?

[![Prospective measures for warehouse handoffs, payment review and rover navigation](slide-22.jpg)](Q-CoTrust-Interdisciplinary.pdf#page=22)

[Warehouse handoffs](https://www.aboutamazon.com/news/operations/how-amazon-deploys-robots-in-its-operations-facilities), [payment reviews](https://docs.stripe.com/radar/transaction-reviews) and [rover navigation](https://www.nasa.gov/solar-system/nasas-self-driving-perseverance-mars-rover-takes-the-wheel/) illustrate local decisions. The study tests simulated teams. Quantum adoption in each industry remains an open empirical question.

<a id="decision"></a>

## When does the decision change?

![A sets the rule, I supplies a pair and T compares alternatives. The team chooses a pair at a review fee of 0.50 and review at 0.30.](Q-CoTrust-Decision-Timeline.png)

Hold expert accuracy at 96% and the pair price at 0.055. With a review fee of 0.50, the pair earns **1.34457** points after costs, ahead of review at **1.336**. At a fee of 0.30, review earns **1.536** and wins. The team pays only for the chosen route. Local action earns **0.975** in both cases.

[See all three cutoffs](../../tutorials/adoption-theory.md#slices) · [Reproduce the two branches](../../../scripts/check_talk.py) · [Edit the diagram](decision.tex)

### Find the original figures

| Talk | Subject | Working paper | Workshop gallery |
| --- | --- | ---: | --- |
| 12 | Policy, supply and trust control | 2 | [Figure 1](../../../figures_camera_ready/README.md#fig-1) |
| 17 | Robot pilot | 9c | [Figure 5](../../../figures_camera_ready/README.md#fig-5) |
| 19 | Matched comparisons | 7b | [Figure 3](../../../figures_camera_ready/README.md#fig-3) |
| 20 | Quality stress test | 8 | [Figure 4](../../../figures_camera_ready/README.md#fig-4) |
| 21 | Literature map | 1 | [Figure 8](../../../figures_camera_ready/README.md#fig-8) |

<a id="future"></a>

## Whose time could better coordination give back?

[![People and robots meet under a station clock beside questions for economics, AI and quantum physics](slide-23.jpg)](../../../media/highlight/Q-CoTrust-Clock.mp4)

Imagine a warehouse cart missing a departing truck. A faster handoff could save the driver a trip while leaving a worker less time to check the load. A field study could start by asking who benefits and who absorbs the extra risk.

| Field | A question to test next |
| --- | --- |
| Economics | Whose waiting time counts, and how should a team value the cost of a missed handoff? |
| Artificial intelligence | When should an agent act on local evidence, and when would a person’s judgment justify a delay? |
| Quantum physics | For which tasks could shared entanglement help before a message arrives, once we account for noise and supply? |

**In your field, which handoff would you redesign, and whose time would it save?**

[Closing animation](../../../media/highlight/Q-CoTrust-Clock.mp4) · [Robot calculation](../../../src/qcotrust/rendezvous.py) · [Limits](../../CLAIMS_AND_LIMITATIONS.md)

<a id="legacy"></a>

## Earlier presentation

The earlier presentation uses an office case and a 13-slide route through a 33-slide deck. Its slide numbers apply only to the material below.

[Short PDF](Q-CoTrust-SaTQuML-10min.pdf) · [Full PDF](Q-CoTrust-SaTQuML-Slides.pdf) · [Earlier slide index](speaker-script.md)

<details>
<summary><strong>Earlier slides, examples and films</strong></summary>

### Slide guide

| Page | Talk | Reproduce | Watch |
| ---: | --- | --- | --- |
| 1 | [Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark](speaker-script.md#slide-1) | [How economic coordination developed](../../tutorials/econ-101.md#history) | — |
| 2 | [Four Nobel laureates in economics on coordination](speaker-script.md#slide-2) | [How economic coordination developed](../../tutorials/econ-101.md#history) | — |
| 3 | [If both people want to meet, why can they still miss?](speaker-script.md#slide-3) | [How economic coordination developed](../../tutorials/econ-101.md#history) | — |
| 4 | [Why can a team with one goal still fail?](speaker-script.md#slide-4) | [How economic coordination developed](../../tutorials/econ-101.md#history) | — |
| 5 | [What is a distributed human–AI decision system?](speaker-script.md#slide-5) | [Distributed information and authority](../../tutorials/ai-101.md#distributed-first) | [Human and Unitree G1](../../../media/tutorials/humanoid-handoff.mp4) |
| 6 | [Can the platform just combine the two warnings?](speaker-script.md#slide-6) | [Econ 101](../../tutorials/econ-101.md#private-clues) | [Timely raw flags and OR](../../../media/tutorials/opening.mp4) |
| 7 | [Can we win by matching, just as at the station?](speaker-script.md#slide-7) | [Econ 101](../../tutorials/econ-101.md#private-clues) | [Same-answer diagonal](../../../media/tutorials/claim-round.mp4) |
| 8 | [What can each office know when it chooses?](speaker-script.md#slide-8) | [AI 101](../../tutorials/ai-101.md#system) | — |
| 9 | [What does measuring one qubit tell us?](speaker-script.md#slide-9) | [Quantum 101](../../tutorials/quantum-101.md#qubit) | [One qubit](../../../media/tutorials/qubit.mp4) |
| 10 | [What do two desks read from one Bell pair?](speaker-script.md#slide-10) | [Quantum 101](../../tutorials/quantum-101.md#pair) | [Prepare a Bell pair](../../../media/tutorials/bell.mp4) |
| 11 | [What happens in 100 repeats of one warning case?](speaker-script.md#slide-11) | [Quantum 101](../../tutorials/quantum-101.md#games) | [Choose the local axes](../../../media/tutorials/measurement.mp4) |
| 12 | [What can the offices coordinate without a call?](speaker-script.md#slide-12) | [Econ 101](../../tutorials/econ-101.md#advice) | — |
| 13 | [What does it mean to separate the three roles?](speaker-script.md#slide-13) | [AI 101](../../tutorials/ai-101.md#system) | [Three roles in one claim](../../../media/tutorials/ai.mp4) |
| 14 | [Where does a pair strictly improve team value?](speaker-script.md#slide-14) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | [Play price comparison](../../../media/tutorials/adoption-price.mp4) |
| 15 | [Which values of one parameter favor the pair?](speaker-script.md#slide-15) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |
| 16 | [When does a better expert change the decision?](speaker-script.md#slide-16) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |
| 17 | [Who gains, and how much expert work is saved?](speaker-script.md#slide-17) | [Theory and derivation](../../tutorials/adoption-theory.md#welfare) | — |
| 18 | [When did the full system earn more?](speaker-script.md#slide-18) | [90 experiments and direct shape tests](../../../results/adoption_validation/README.md) | [Play 90 conditions](../../../media/tutorials/adoption-results.mp4) |
| 19 | [Why is the middle review price uncertain?](speaker-script.md#slide-19) | [90 experiments and direct shape tests](../../../results/adoption_validation/README.md) | — |
| 20 | [What does this benchmark add to coordination research?](speaker-script.md#slide-20) | [Working paper, Figure 1](../../working-paper/Q-CoTrust-Singapore-Working-Paper.pdf#page=6) | — |
| 21 | [Does a human–AI team gain more from a pair?](speaker-script.md#slide-21) | [AI 101](../../tutorials/ai-101.md#evidence) | — |
| 22 | [What would a quantum pair be worth to your team?](speaker-script.md#slide-22) | [AI 101](../../tutorials/ai-101.md#evidence) | — |
| 23 | [What advice could the two offices agree on in advance?](speaker-script.md#slide-23) | [Econ 101](../../tutorials/econ-101.md#advice) | [One advance plan](../../../media/tutorials/econ.mp4) |
| 24 | [How do a human and an AI execute the same rule?](speaker-script.md#slide-24) | [AI 101](../../tutorials/ai-101.md#human-ai) | [A human at A, an AI at B](../../../media/tutorials/human-ai-claim.mp4) |
| 25 | [When does sending one bit beat using a pair?](speaker-script.md#slide-25) | [Econ 101](../../tutorials/econ-101.md#message-deadlines) | — |
| 26 | [What if the offices can send one bit in time?](speaker-script.md#slide-26) | [AI 101](../../tutorials/ai-101.md#when-quantum-helps) | — |
| 27 | [Why do the robots meet only 3/8 of the time?](speaker-script.md#slide-27) | [Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) | [Three rooms](../../../media/tutorials/triangle.mp4) |
| 28 | [Does the pair’s gain depend on the worker?](speaker-script.md#slide-28) | [Matched human–human and human–AI lab](../../tutorials/notebooks/ai-101.ipynb) | — |
| 29 | [What does each field already know?](speaker-script.md#slide-29) | [Research and open-source methods](../../tutorials/one-claim.md#references) | — |
| 30 | [What can I change in each open-source lab?](speaker-script.md#slide-30) | [Six live demos and software citations](../../tutorials/one-claim.md#labs) | — |
| 31 | [Which game-theoretic solution do we compute?](speaker-script.md#slide-31) | [Theory and derivation](../../tutorials/adoption-theory.md) | — |
| 32 | [What does the workload–accuracy frontier show?](speaker-script.md#slide-32) | [Theory and derivation](../../tutorials/adoption-theory.md#welfare) | — |
| 33 | [Where is the strict quantum advantage region?](speaker-script.md#slide-33) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |

[Adoption region and 90 trained comparisons](../../tutorials/adoption-theory.md#region) · [Editable working paper](../../working-paper/README.md)

### Which number belongs to which question?

| Setting | Quantity | Result |
| --- | --- | --- |
| ClaimVerify, uniform input pairs, perfect execution (slides 11–12 and 25–26) | Gross success; equal-cost message tie with a ready pair | 75% classical, 85.36% ideal pair. The attempted bit ties at 41.42% on time. |
| Matched teams, hypothetical handoff rates (slide 26) | Try one bit or use a ready pair | At 20% on time, the pair leads by 5.36 percentage points. At 80%, the message leads by 9.64 points. Identical timing gives identical success for two humans and a human–AI team. |
| Triangle, fixed ordered starts (1,2), 60° apart (slide 27) | Equal readouts versus a meeting in room 3 | Equal readouts = 3/4. Only 11 meets = 3/8. |
| Triangle, nine equally likely starts (slide 27) | Average meeting probability; equal-cost message tie | 5/9 no message, 7/12 ideal pair, 2/3 always-timely bit. The attempted bit ties at 25% on time. |
| Historical reference setting for three simulated tasks (the full grid is on slide 18) | Full minus classical net value per case with equal safeguards | −0.003 with paired 95% interval [−0.009,+0.003]. |
| Worked staffing exercise (earlier staffing example) | Pair fee at which the best staffing plans tie | 0.049 point, using 0.75 and 0.85 as the intended success rates. |

[Archived organizational results](../../../results/camera_ready_sensitivity/matched_role_contrasts.csv) · [Triangle protocol controls](../../../results/robot_pilot_v1/protocol_bounds.csv) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G)


</details>
