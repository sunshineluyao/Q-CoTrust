# Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

Luyao Zhang · Duke Kunshan University · NeurIPS 2026 SaTQuML

[Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Presentation and source files](https://github.com/sunshineluyao/Q-CoTrust/tree/neurips-2026-satquml-v2/docs/talks/satquml) · [Evidence by slide](https://github.com/sunshineluyao/Q-CoTrust/blob/neurips-2026-satquml-v2/docs/talks/satquml/nine-minute-talk.md)

## When should a team pay for entanglement?

Imagine two robots that must meet before they can exchange a message. Each knows its own starting room. A supervisor chooses how the team will coordinate and when to ask a person for help. The team earns a reward for meeting and pays for the resources it uses. How much would a better chance of meeting be worth?

| Where to look | What to ask |
| --- | --- |
| Motivation and questions · slides 1–4 | If both robots want to meet, why can they still miss each other? The obstacle is what each knows when it must act. |
| Human and AI roles · slides 5–6 | Who chooses the plan, who executes it and who can intervene? An execution error can change the value of even a good plan. |
| Economics · slide 7 | A policy is a rule for choosing an action from local information. Which joint plan makes the best use of what the team already knows? |
| Quantum physics and learning · slides 8–14 | Measuring a shared entangled pair can correlate local actions without sending a message. How much of that benefit survives an unreliable supply or imperfect execution? |
| Simulated results · slides 15–20 | Give competing teams the same right to expert review. Which gains can we still attribute to the decision policy and supply? |
| Implications · slides 21–23 | Whose time does the system save? When should AI ask for help? Which coordination tasks could benefit from entanglement? |

## Reproduce the comparison

From the repository root at this release, run the following with Python 3.12.

~~~bash
python scripts/check_talk.py
~~~

[Install the package and try a policy](https://github.com/sunshineluyao/Q-CoTrust/blob/neurips-2026-satquml-v2/docs/QUICKSTART.md) · [How the simulator works](https://github.com/sunshineluyao/Q-CoTrust/blob/neurips-2026-satquml-v2/docs/SIMULATOR.md)

The results describe a simulation. A field test would need measured delays, error rates, resource costs and a credible alternative for the same people facing the same task.

**In your field, which handoff would you redesign, and whose time would it save?**
