# One claim, three game trees

[Reading path](../../README.md#route) · [3 · Scenarios](../../README.md#scenarios) · [Next → 4 · Method](../../README.md#method)

A resident is waiting for a claim to be checked. Two offices hold different pieces of evidence. A sees a contradiction, B sees none, and the deadline comes before the next call. Suppose that a correct joint decision earns the team 2 points and a mistake costs 2.10. What would it be worth to buy a reliable phone line, a shared quantum resource or a reviewer’s time? ClaimVerify is a teaching benchmark. The two output bits are an internal coordination code. They do not designate which office approves or rejects the resident.

[Slides 8, 11, 13 and 22](../talks/satquml/README.md)

[Team-optimal local rules, Pareto frontiers and paid review](adoption-theory.md)

## 1. Who knows what when they choose?

Thomas Schelling and Robert Aumann shared the 2005 Nobel Prize in Economics for work on conflict and cooperation. Schelling asked what meeting place two people might both think of after getting separated. Aumann asked why a person receiving advice would voluntarily follow it. Their ideas distinguish a common convention, shared randomness and an incentive to obey. Andrew Yao, the computer scientist who received the 2000 ACM Turing Award, studied how much communication separated inputs require. His question suggests a useful comparison: give the same offices a chance to send just one bit. [Nobel Prize in Economics](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Yao’s communication paper](https://doi.org/10.1145/800135.804414)

[Bergemann & Morris, 2016](https://doi.org/10.3982/TE1808) · [Anufriev et al., 2026](https://doi.org/10.1093/ej/ueag123) · [Replication archive](https://doi.org/10.5281/zenodo.22831259)

A **player** is a decision maker. A **strategy** maps each possible private observation to an action. A **payoff** is the score attached to a finished outcome. An **information set** joins decision points the player cannot tell apart. The claim task has private bits $x,y$ (1 means warning) and output bits $a,b$. The team must match if both flags are zero and differ otherwise. In symbols, it wins when $a\oplus b=x\lor y$: the left side means “the two outputs differ,” and the right means “there is at least one warning.”

<a id="decode"></a>

### From choosing a gate to reporting a warning

At the station **A and B are the two travelers**, and **a and b are their choices**. Write East as 0 and West as 1. They meet when their choices match. At the two desks, keep the same notation. Now **x and y are the warnings in the receipt and ledger**. The team’s factual question is whether either record warns. “No warning” means neither record showed this flag. The records could still be incomplete.

**Match the green diagonal** At the station, compare the two destinations. In ClaimVerify, compare the required answer with the reported answer. Warning/warning and no warning/no warning win. The evidence fixes the row before the team report is scored. OR asks whether either record warns. XOR (exclusive OR) asks whether two buttons differ. Both are classical logic. [Classical XOR truth table, NIST](https://csrc.nist.gov/glossary/term/exclusive_OR) · [Same-destination robot game](quantum-101.md#games)

**Why not send both flags and take OR?** Yes. If the merchant can send its warning bit to an authorized platform in time, the platform already has the ledger bit. It can correctly report “warning” whenever either record warns, on every input. An inability to send a complete receipt does not establish that one warning bit cannot be sent.

| Receipt | Ledger | Correct OR | Buttons that earn the reward with fixed XOR |
| --- | --- | --- | --- |
| No warning | No warning | No warning | Same |
| No warning | Warning | Warning | Different |
| Warning | No warning | Warning | Different |
| Warning | Warning | Warning | Different |

**Why can different buttons win?** In the fixed-XOR benchmark, the pair of buttons encodes one team answer: different means “warning”, same means “no warning”. If both records warn and both desks truthfully submit 1, an OR receiver returns 1 (correct) and a fixed XOR receiver returns 0 (miss). If neither record warns, different buttons cause a false warning. The benchmark scores the decoded answer against the observed records. It awards the same points to the team. In the high-risk teaching example a correct answer earns +2 and a wrong answer earns −2.10, before resource fees.

The station requires $a\oplus b=0$. ClaimVerify requires $a\oplus b=x\lor y$. The second condition is a modeling assumption. One bit per desk, records kept private and using an AI do not imply fixed XOR. With uniform inputs, perfect execution, no timely message and no review, the same fixed-XOR interface yields 75% for the best classical strategy and about 85.36% for the ideal pair. Timely pooling with OR gives 100%, under any distribution of warning flags.

**A documented reason to use XOR.** In a retrospective human–AI breast-screening study, one center referred a case for arbitration if the two readers disagreed about recall for either breast (XOR per breast, then OR across breasts). Another referred any recall recommendation (OR). These rules answer “do we disagree?” and “did anyone recommend recall?” Both are ordinary classical comparisons. This study did not evaluate ClaimVerify, quantum devices or payments. [Warren et al., *Nature Cancer*, 2026](https://doi.org/10.1038/s43018-026-01128-z) · [Arbitration methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035470/)

[Watch the scoring matrix](../../media/tutorials/claim-round.mp4) · [Switch between the two receivers in the Econ notebook](notebooks/econ-101.ipynb) · [ClaimVerify source](../../src/qcotrust/adapters.py) · [Error cost](../../src/qcotrust/config.py)

```mermaid
flowchart TD
    T["Chance draws flags (1,0)"] --> A["A sees 1"]
    A -->|a=0| B0["B sees 0"]
    A -->|a=1| B1["B sees 0"]
    B0 -.- B1
    B0 -->|b=0| L0["00 loses 2.10"]
    B0 -->|b=1| L1["01 earns 2"]
    B1 -->|b=0| L2["10 earns 2"]
    B1 -->|b=1| L3["11 loses 2.10"]
```

With equally likely clues, every deterministic pair of local plans misses at least one type. Taking the XOR of all four target parities gives 1; taking the XOR of all four local parities gives 0, as each local response appears twice. A lottery over these plans inherits their 75% ceiling. A mediator with access to both clues and timely delivery can instead coordinate all four cases. For strategic agents, test separately whether obeying each recommendation is in the recipient’s interest.

## 2. Which endings become more likely?

John Bell was a physicist who showed how to distinguish correlations obtainable from a classical shared plan from those predicted by quantum mechanics. Alain Aspect, John Clauser and Anton Zeilinger shared the 2022 Nobel Prize in Physics for experiments with entangled photons and Bell inequalities and for advancing quantum information science. Brunner and Linden connected Bell nonlocality to Bayesian games in 2013. Deshpande and Kulkarni subsequently studied advantages in binary decision teams. These are starting points for the present institutional question. [Nobel Prize](https://www.nobelprize.org/prizes/physics/2022/press-release/) · [Brunner & Linden, 2013](https://doi.org/10.1038/ncomms3057) · [Deshpande & Kulkarni, 2026](https://doi.org/10.1109/TCNS.2026.3682171)

```mermaid
flowchart TD
    S["Flags (1,0); one ready Bell pair"] --> M["A measures at 90°, B at −45°"]
    M -->|7.32%| L0["00 loses 2.10"]
    M -->|42.68%| L1["01 earns 2"]
    M -->|42.68%| L2["10 earns 2"]
    M -->|7.32%| L3["11 loses 2.10"]
```

The drawn fork summarizes the joint distribution **after** the two local measurements. It gives neither site access to the other site’s measurement or result. With the Bell state $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$ and real measurement axes separated by $\theta$, the probability of different bits is $(1-\cos\theta)/2$. At 135°, the two winning leaves total 85.36%. Across **all four** flag types this strategy also wins 85.36%. The fixed classical plan “always differ” wins this particular type with certainty but misses all 00 clues. For a fair-bit classical comparison, mix equally over four optimal local plans with different failed types and apply a common fair flip to both outputs. It wins 75% on each type. Both devices now have identical fair local marginals. The Bell device sends no private clue.

### Compute the best strategy as an independent check

PennyLane in [Quantum 101](quantum-101.md) prepares and measures a specific circuit. In a separate Python environment install `toqito==1.3.1` to optimize over all admissible strategies for this XOR task. The first input distribution is the teaching assumption; the second is the archived ClaimVerify prior in row order 00, 01, 10, 11. The package computes the quantum optimum using semidefinite programming. [toqito example](https://toqito.readthedocs.io/en/latest/auto_examples/nonlocal_games/xor_quantum_value.html) · [Archived probabilities](../../results/camera_ready_sensitivity/weighted_game_bounds.csv)

```python
import numpy as np
from toqito.nonlocal_games.xor_game import XORGame

target = np.array([[0, 1], [1, 1]])   # At least one warning
priors = {"Uniform": np.full((2, 2), 0.25),
          "Archived": np.array([[0.2718, 0.2394], [0.2354, 0.2534]])}
for name, prior in priors.items():
    game = XORGame(prior, target)
    classical, quantum = game.classical_value(), game.quantum_value()
    timely_at_tie = (quantum - classical) / (1 - classical)
    print(name, f"{classical:.6f}", f"{quantum:.6f}", f"{timely_at_tie:.2%}")
```

| Clue frequencies | Best advance plan | Ideal quantum optimum | One-bit on-time probability at a tie |
| --- | ---: | ---: | ---: |
| Uniform | 75.00% | 85.36% | 41.42% |
| Archived ClaimVerify | 76.46% | 85.41% | 38.02% |

If the bit arrives in time, A outputs zero and B computes the required parity. When late, use the best compatible advance plan: always differ suffices for uniform cases; for the archived prior, A outputs zero and B outputs its own flag, missing only the least frequent type (1,0). With on-time probability $q$ independent of type, perfect execution, equal cost and a ready ideal pair, message success is $p_C+q(1-p_C)$. Here $p_C$ denotes no-message classical success. Equating with ideal pair success $p_Q$ gives the last column. The triangle game has different rules.

## 3. What might change when an AI fills a desk?

A distributed human–AI system has local decision makers observing different evidence, human or software executors implementing the local decisions, and an institution that sets deadlines and review rights. The classical benchmark also uses human or AI workers, audit information and eligible review. A person with a local measurement interface could use the very same quantum strategy. A mixed team may be a useful setting because its execution, timing and routing can be measured. Whether these features make entanglement more valuable is an empirical question.

```mermaid
flowchart TD
    G["Gate uses public risk, value and available resources"] -->|Eligible referral| R["Expert takes over; record result and review cost"]
    G -->|Local execution| L["Choose an available coordination route"]
    L -->|Classical fallback| C["Use advance plan"]
    L -->|Certified pair| Q["Use local measurements; consume a pair"]
    C --> W["A and B use locally assigned workers"]
    Q --> W
    W --> E["Score executed bits; subtract costs used"]
```

The benchmark distinguishes the analytical rule **A**, physical infrastructure **I** (stock, quality and price), and safeguards **T** (certify, fall back or refer). These switches test different interventions. An analyst can simulate a joint law centrally before any institution can buy and distribute real pairs. An optional unused resource has nonnegative value if it is free and adding it leaves old policies feasible. A fixed deployment or a paid bundle can reduce net value. [Method card](../METHOD_CARD.md) · [Matched study contrasts](../../results/camera_ready_sensitivity/matched_role_contrasts.csv)

[Dell’Acqua et al., 2026](https://doi.org/10.1287/orsc.2025.20702) · [Mesa 3](https://doi.org/10.21105/joss.07668) · [Mesa experiment](notebooks/ai-101.ipynb)

For a pencil calculation, score a correct case as one. Assume no messages or review, equal fees and independent execution flips. If the intended plan wins with probability $p$, its executed success is $1/2+(p-1/2)(2r_A-1)(2r_B-1)$, where $r_A,r_B$ are the probabilities that each worker follows their intended bit. Two flipped bits preserve parity; one flip reverses it. Keep A human at 95%.

| Team | B executes correctly | Gross gain of pair over advance plan | Change from two humans |
| --- | ---: | ---: | ---: |
| Two humans | 95% | +8.39 percentage points | — |
| Human and AI | 80% | +5.59 pp | −2.80 pp |
| Human and AI | 95% | +8.39 pp | 0.00 pp |
| Human and AI | 99% | +9.13 pp | +0.75 pp |

These rates are hypothetical. In a field study, block on claim difficulty, compare people and AI under identical rights, measure actual timeliness and record the harm from an error and access to a reviewer. The paper’s archived three-task simulation gives a separate estimate. With equal safeguards the net difference was −0.003 points per case (paired 95% interval −0.009 to +0.003).

## References

- Aumann, R. J. (1974). Subjectivity and correlation in randomized strategies. *Journal of Mathematical Economics*, 1, 67–96. [DOI](https://doi.org/10.1016/0304-4068(74)90037-8)
- Bergemann, D., & Morris, S. (2016). Bayes correlated equilibrium and the comparison of information structures in games. *Theoretical Economics*, 11, 487–522. [DOI](https://doi.org/10.3982/TE1808)
- Anufriev, M., Duffy, J., Panchenko, V., & Young, B. (2026). Recommendation Design: Can Mediators Implement Correlated Equilibria? *The Economic Journal*, advance publication. [Paper](https://doi.org/10.1093/ej/ueag123) · [Replication package](https://doi.org/10.5281/zenodo.22831259)
- Brunner, N., & Linden, N. (2013). Connection between Bell nonlocality and Bayesian game theory. *Nature Communications*, 4, 2057. [DOI](https://doi.org/10.1038/ncomms3057)
- Deshpande, S., & Kulkarni, A. A. (2026). The Quantum Advantage in Binary Teams and the Coordination Dilemma. *IEEE Transactions on Control of Network Systems*. [DOI](https://doi.org/10.1109/TCNS.2026.3682171)
- Dell’Acqua, F., et al. (2026). The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork. *Organization Science*. [DOI](https://doi.org/10.1287/orsc.2025.20702)
- ter Hoeven, E., et al. (2025). Mesa 3: Agent-based modeling with Python in 2025. *Journal of Open Source Software*, 10, 7668. [DOI](https://doi.org/10.21105/joss.07668)

<a id="labs"></a>

## What does each open-source tool let me change?

| Software and field | What researchers use it for | Try it on this claim |
| --- | --- | --- |
| **Nashpy** · computational economics | Solve two-player payoff matrices for Nash equilibria | Raise the reward for meeting at gate 0 from 1 to 3. The two pure conventions survive; the mixed probability of gate 0 moves from 1/2 to 1/4. [Econ Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Knight & Campbell, JOSS (2018)](https://doi.org/10.21105/joss.00904) · [Code](https://github.com/drvinceknight/Nashpy) |
| **Gambit / PyGambit** · computational game theory | Represent and solve finite strategic and extensive-form games | Switch on a timely bit from A to B. B’s information sets go from 2 to 4, and optimal joint success from 75% to 100%. [Colab](notebooks/econ-101.ipynb) · [Private EFG](examples/claim-private.efg) · [Timely-bit EFG](examples/claim-timely-bit.efg) · [Gambit Project](https://www.gambit-project.org/) · [Code](https://github.com/gambitproject/gambit) |
| **Game Theory Explorer** · game theory | Draw and modify game trees and information sets | Open the supplied file. Follow 01 to +2. Separate B’s two linked decision points to make A’s action observable. B then has four complete plans instead of two. This fixes the flags to (1,0). [Starter file](examples/claim-one-warning.gte) · [Browser editor](https://gametheoryexplorer.org/) · [Source](https://github.com/Martin-Antonov/GTE-ng) · [Savani & von Stengel, software paper](https://livrepository.liverpool.ac.uk/2005759/) |
| **PennyLane** · quantum information | Prepare circuits, choose measurement settings and compute outcome probabilities | Hold one axis fixed, then rotate the other. Compare winning leaves 01 and 10 at separations of 0°, 90° and 135° (total 0%, 50%, 85.36%). The four-setting policy must still work on every clue pair. [Quantum Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Bergholm et al., software paper](https://arxiv.org/abs/1811.04968) · [Code](https://github.com/PennyLaneAI/pennylane) |
| **Mesa** · agent-based modeling | Simulate individual agents, institutional rules and aggregate outcomes | Change B’s execution reliability. Keep the case draws and actual review decisions matched. Compare the gain from the pair within each staffing arrangement. [AI Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Mesa 3, JOSS (2025)](https://doi.org/10.21105/joss.07668) · [Code](https://github.com/projectmesa/mesa) |
| **MuJoCo** · robotics and dynamics | Simulate physical systems and motion | The AI lab takes an actual unreferred Mesa case and animates two robot actuators carrying out its recorded bits. Replay or scrub the motion and compare the contacts with the case log. The organizational score is computed in Mesa. [AI Colab, animated replay](notebooks/ai-101.ipynb) · [Todorov, Erez & Tassa (2012)](https://doi.org/10.1109/IROS.2012.6386109) · [Code](https://github.com/google-deepmind/mujoco) |

**Independent physics check** The executable toqito example above computes the optimum for each distribution. The PennyLane circuit demonstrates an attainable strategy. [toqito](https://github.com/vprusso/toqito)

[Reading path](../../README.md#route) · [3 · Scenarios](../../README.md#scenarios) · [Next → 4 · Method](../../README.md#method)
