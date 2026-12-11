# Beginner glossary

[![Check one result](media/button-check.png)](../README.md#reproduce-your-first-result)
[![Replication guide](media/button-walk.png)](WALKTHROUGH.md)
[![Figures and poster](media/button-figures.png)](../figures_camera_ready/README.md)

Imagine two offices checking the same claim. Each sees one clue and must choose an action before a deadline. Q-CoTrust asks when a shared quantum resource helps them coordinate, once the team also has to pay for messages, pairs and review.

[The decision](#the-decision) · [The three switches](#the-three-switches) · [How to read the results](#how-to-read-the-results) · [Names on the figures](#names-on-the-figures) · [The robot example](#the-robot-example) · [How to run the code](#how-to-run-the-code)

## The decision

| Term | Plain meaning | Example in Q-CoTrust |
| --- | --- | --- |
| Benchmark | A common task and scoring rule for comparing methods. | Each team faces the same deadline and earns points under the same rules. |
| Site and private clue | A site is one decision-maker’s location. A private clue is information only that site sees at first. | In the claim example, the two offices may receive different clues. |
| Human–AI team | A team with a person and an artificial intelligence (AI) system available as workers. | At each site, the program models one worker of each type, with specified costs and chances of error. All worker records are simulated. |
| Scenario or adapter | A version of the task with its own inputs and scoring details. The code calls it an *adapter*. | The three scenarios are work authorization, claim verification and public response. |
| Entangled pair | Two quantum systems prepared jointly. Each site measures one half. The pattern across both outcomes can help coordinate choices. | The sites can use a pair shared before the deadline. To transmit one site’s clue, they still need a message. |
| Qubit and Bell pair | A qubit is a basic unit of quantum information. A Bell pair consists of two qubits prepared with the strongest possible entanglement between them. | The ideal pair in the triangle game is a Bell pair. Its two qubits are assigned to different robots before they move. |
| Classical message and bit | A classical message carries information in the usual way. One bit is a choice between two values, such as yes or no. | A one-bit protocol lets one site tell the other its clue before acting. |
| Payoff and net value | The payoff scores the outcome. Net value deducts the resources spent to obtain it. | A more accurate method can still earn fewer points per task if its extra pair or review costs too much. |

[See the two sites in Figure 1](../figures_camera_ready/README.md#fig-1) · [Read the task and scoring rules](METHOD_CARD.md) · [See the three scenarios in code](../src/qcotrust/adapters.py)

## The three switches

Read a three-digit setting from left to right as **A, I, T**. Each digit is `1` for on or `0` for off. All eight settings retain the same basic conventional coordination rule and update their estimates of worker reliability from audits.

| Term | What the switch changes | How to recognize it |
| --- | --- | --- |
| A · Analytical rule | Allows the team to learn how to measure the pair to coordinate the two choices. | The first digit controls the learned rule. With A on and I off, the computer can evaluate ideal correlations as a theoretical comparison. |
| I · Infrastructure | Models how usable pairs arrive, wait, lose quality and get consumed. | The middle digit turns on finite supply and charges for using a pair. With I on and A off, the simulation uses a fixed measurement rule. |
| T · Technical safeguards | Gives the team a rule for choosing a conventional action, checking a pair, or requesting review for an eligible case. | The last digit turns on the extra safeguards. They can also be given to a fully classical team. |
| Pair visibility | A number indicating how closely the simulated pair retains the ideal outcome pattern. | A stored pair can lose visibility while it waits. The quality check can rule out using it. |
| Fallback and review | Fallback uses a conventional decision rule. Review sends an eligible case to a modeled reviewer who costs resources and can make an error. | A high-risk task must also meet the model’s minimum value to qualify for review. |
| `000`, `001`, `111` | `000` is the classical baseline with the three switches off. `001` gives it the extra safeguards. `111` turns on all three. | Comparing `111` with `001` gives both teams the same safeguard rules. Comparing `111` with `000` changes the safeguards as well as the quantum components. |

[See the switch settings in Figure 3](../figures_camera_ready/README.md#fig-3) · [Read the switch definitions](METHOD_CARD.md)

## How to read the results

| Term or column | Plain meaning | How to use it |
| --- | --- | --- |
| Baseline and matched comparison | The baseline is the method you compare against. Matching gives both methods the same named conditions. | For `111−001`, the team using quantum resources and its classical comparison face the same tasks and have access to the same safeguards. |
| Seed and paired run | A seed fixes a reproducible set of random conditions. Pairing compares methods under the same conditions. | The study averages the three scenario differences within each seed, then averages over 30 seeds. |
| Mean difference or contrast | The average of the first method’s score minus the second’s. | A positive value favors the first method. A negative value favors the second. Zero means equal average scores. |
| Net utility · `net_utility` | The code’s name for net value per task, measured in the simulation’s own units. | A difference of 0.076 is 0.076 points per task. Success probability is a separate measure. |
| 95% bootstrap interval · `ci95_low`, `ci95_high` | The program repeatedly samples 30 paired seed results **with replacement**, so a seed can appear twice or be left out. It recalculates the mean each time. | The limits bracket the middle 95% of 5,000 resampled means. An interval spanning zero leaves the direction uncertain under these modeled conditions. |
| Sensitivity analysis | Rerunning the comparison after changing an assumption. | Figure 7 varies the price of a quantum pair and the cost of review. A separate set of runs varies how often review succeeds. |

**Read one actual row.** In the [matched results table](../results/camera_ready_sensitivity/matched_role_contrasts.csv), find `adapter=all` and `contrast=111--001`. The two hyphens separate the settings in the file. The mean rounds to **−0.003** and the 95% interval to **[−0.009, +0.003]**. At the default prices, the evidence is consistent with a small lead for either team. The `111--000` row gives **+0.076** with a 95% interval of **[+0.070, +0.083]** and includes the change in safeguards. [Recalculate both means](../README.md#reproduce-your-first-result)

## Names on the figures

| Label | Plain meaning | Which comparison it provides |
| --- | --- | --- |
| Policy and MARL | A policy is a rule for choosing an action. In **multi-agent reinforcement learning** (MARL), several decision-makers learn such rules from repeated tasks and their rewards. | A learning curve tracks their average score as they gain experience. |
| Tabular MAPPO | **Multi-agent proximal policy optimization**. The sites learn decision rules in small steps and store their values in tables. A shared evaluator scores their joint actions during training. | A conventional learning method against which the study compares other approaches. |
| Trust-JMARL | The paper’s label for its trust-aware joint learning method. It updates estimates of each worker’s reliability using past audits. | A classical learner with reliability estimates. Here, “trust” measures expected task performance. |
| eQMARL-style ideal | **Entangled quantum multi-agent reinforcement learning** inspired this comparison. Q-CoTrust uses a simplified rule with ideal quantum correlations. | An optimistic reference. It can use the ideal correlations in the difficult task without paying to stock pairs. |
| Strong classical | A conventional team that uses an explicitly calculated coordination rule and updates worker reliability from audits. | Its coordination rule provides a strong starting point for the three-switch comparison. |
| Central oracle | A reference method allowed to see both sites’ private inputs and the workers’ true reliability. | The score shows what access to extra information can buy in the model. |

[Read Figure 2](../figures_camera_ready/README.md#fig-2) · [Inspect the implemented methods](../src/qcotrust/benchmark.py) · [MAPPO paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/9c1535a02f0ce079433344e14d910597-Abstract.html) · [Original eQMARL paper](https://arxiv.org/abs/2405.17486)

## The robot example

| Term | Plain meaning | What to look for in Figure 5 |
| --- | --- | --- |
| Rendezvous and K3 | Rendezvous means meeting at the same place. K3 is a triangle of three locations, each connected to both others. | Each simulated robot starts at a corner and has to move once. They succeed if they finish at the same corner. |
| Protocol | A rule telling each robot what to do with the information it has. | One rule uses each robot’s own starting corner. Another also allows a timely yes-or-no message. |
| Exact probability | A chance calculated from the rules of the game. | With no message, the best classical rule succeeds with probability **5/9**. The ideal entangled-pair rule succeeds with probability **7/12**. |
| Percentage point | A unit for subtracting two percentages. | Moving from 5/9 (55.56%) to 7/12 (58.33%) adds about **2.78 percentage points**. A timely one-bit classical message reaches **2/3 (66.67%)**. |

These are mathematical chances of meeting in the triangle game. A separate simulation studies how often a usable pair is available and what it costs. [See Figure 5](../figures_camera_ready/README.md#fig-5) · [Open the exact probability table](../results/robot_pilot_v1/protocol_bounds.csv)

## How to run the code

| Term | Plain meaning | First place to use it |
| --- | --- | --- |
| Repository and root | The repository is the project’s files and their history. The root is its top-level folder. | Open the folder containing `README.md`, `configs/` and `scripts/` after downloading the project. |
| Terminal and command | A terminal is a window where you type a command to run a program. | From the root, run `python3 scripts/check_first_result.py` to check the two averages. |
| CSV | A comma-separated values file stores a table of named columns and rows. | Open `matched_role_contrasts.csv` in GitHub or a spreadsheet. Each row describes one comparison. |
| Configuration and JSON | A configuration lists the settings for a run. JSON is the text format used to store them here. | Open `configs/paper_v2.json` to find the seeds, number of training rounds and pair price. |
| Episode | One sequence of decisions in the simulation. | In the original study, one evaluation episode contains 12 two-site tasks. A seed-level row summarizes 80 evaluation episodes for one method and condition. |
| Smoke test | A short run that checks whether the installed program works from start to finish. | The small configuration produces its own data. To check the published averages, use the archived 30-seed data. |
| Checksum | A value calculated from a file’s contents. Comparing it with a recorded checksum checks whether the bytes match. | The verification command checks the archived simulation and robot-pilot files before you start a new run. |

[Run the first check](../README.md#reproduce-your-first-result) · [Follow the walkthrough](WALKTHROUGH.md) · [Open the data dictionary](DATA_CARD.md)
