# Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

Luyao Zhang · Duke Kunshan University · NeurIPS 2026 SaTQuML

**[View the 23 slides](Q-CoTrust-Interdisciplinary.pdf)** · [English speaker notes](nine-minute-talk.md) · [Comparison tables](Q-CoTrust-Comparison-Tables.pdf) · [Teaching labs](../../tutorials/README.md) · [Earlier presentation](#legacy)

## The nine-minute talk

| Slides | Question | Explore the evidence |
| --- | --- | --- |
| 1–6 | What happens when two people delegate a meeting to robots? | [Coordination theory](../../tutorials/econ-101.md#history) |
| 7–11 | How can a pair change where the robots meet? | [Robot 101](../../tutorials/robot-101/README.md) |
| 12–14 | When does a better chance justify the fee? | [Decision timeline](#decision) |
| 15–20 | How much does the pair add under equal oversight? | [Matched simulations](../../../results/adoption_validation/README.md) |
| 21–23 | Which conclusions carry over to other industries? | [Literature map](../../../figures_camera_ready/README.md#fig-8) and [limits](../../CLAIMS_AND_LIMITATIONS.md) |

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

<a id="legacy"></a>

## Earlier presentation

The earlier presentation uses an office case and a 13-slide route through a 33-slide deck. Its slide numbers apply only to the material below.

[Animated PowerPoint](Q-CoTrust-SaTQuML-Slides.pptx) · [Short PDF](Q-CoTrust-SaTQuML-10min.pdf) · [Full PDF](Q-CoTrust-SaTQuML-Slides.pdf) · [Speaker notes](speaker-script.md)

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
| Worked staffing exercise (slide 20 backup notes) | Pair fee at which the best staffing plans tie | 0.049 point, using 0.75 and 0.85 as the intended success rates. |

[Archived organizational results](../../../results/camera_ready_sensitivity/matched_role_contrasts.csv) · [Triangle protocol controls](../../../results/robot_pilot_v1/protocol_bounds.csv) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G)


</details>
