# Econ 101 · How can two people coordinate?

[Reading path](../../README.md#route) · [1 · Background](../../README.md#background) · [Next → 2 · Research questions](../../README.md#questions)

<a id="history"></a>

## Four economists and the decisions they studied

The Nobel Prize in Economics is the common name for The Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel.  [Nobel Prize educational materials](https://www.nobelprize.org/uploads/2021/10/Speakersmanuscript_Economicsciences_2021_Nobelprizelessons.pdf)

Game theory studies choices whose consequences depend on what other people choose. John von Neumann and Oskar Morgenstern’s 1944 book helped establish that framework. A **player** chooses, a **strategy** tells the player what to do with the information available, and a **payoff** measures how the player values the result. A coordination game rewards actions that fit together. [Harsanyi’s historical account](https://www.nobelprize.org/uploads/2018/06/harsanyi-lecture.pdf)

| Scholar and work | Representative decision | What the idea adds |
| --- | --- | --- |
| John Nash · 1950 · 1994 Nobel Prize in Economics | If both travelers choose East, would either switch alone? | An equilibrium tests whether a unilateral change pays. A game may have several equilibria. [Nash, *PNAS*](https://doi.org/10.1073/pnas.36.1.48) |
| Thomas Schelling · 1960 · 2005 Nobel Prize in Economics | Two people want to meet in New York. Where will both look if they never agreed on a place? | A focal point is a choice each expects the other to recognize. [*The Strategy of Conflict*](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) |
| John Harsanyi · 1967–68 · 1994 Nobel Prize in Economics | How would you bid if only your rival knew their valuation? | A Bayesian game specifies private types and beliefs. A strategy may depend on the player’s own type. The auction illustrates the idea. [Harsanyi, *Management Science*](https://doi.org/10.1287/mnsc.14.3.159) |
| Robert Aumann · 1974 · 2005 Nobel Prize in Economics | A mediator tells one participant to wait. After hearing this advice, would that person follow it? | Correlated equilibrium requires that following each recommendation be optimal given what the recipient knows. [Aumann, *Journal of Mathematical Economics*](https://doi.org/10.1016/0304-4068(74)90037-8) |

The dates of the work differ from the dates of the prizes. Harsanyi, Nash and Reinhard Selten shared the 1994 Nobel Prize in Economics for equilibrium analysis. Aumann and Schelling shared the 2005 Nobel Prize in Economics for game-theoretic work on conflict and cooperation. [1994 Nobel Prize in Economics](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [2005 Nobel Prize in Economics and background](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf)

**The bridge to human–AI decisions.** In parallel, Jacob Marschak (1955) and Roy Radner (1962) studied a team with a common objective and different local information. The team chooses local decision rules in advance to maximize expected shared payoff. Herbert Simon studied how organizations decide with limited time and attention. He shared the 1975 ACM A.M. Turing Award in computing with Allen Newell and received the 1978 Nobel Prize in Economics. Together these questions motivate examining which executor is assigned to each site and which information it can use.  [Marschak](https://doi.org/10.1287/mnsc.1.2.127) · [Radner](https://doi.org/10.1214/aoms/1177704455) · [Newell & Simon’s Turing lecture](https://doi.org/10.1145/360018.360022) · [Simon’s economics lecture](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf) · [Distributed human–AI system](ai-101.md#distributed-first)

**Economics asks what the two offices can agree to before either record arrives.** Write their complete local rules, score the 16 combinations, and identify the team optimum. Use NumPy for the maximum, SciPy/HiGHS for the best worst-type service, and Nashpy to check unilateral best replies in the two-player game. Aumann's obedience condition asks a further question about following advice.  [Definitions and pseudocode](adoption-theory.md#team101) · [Fairness and frontier](adoption-theory.md#welfare) · [Harsanyi](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Anufriev et al., *Economic Journal*, 2026](https://doi.org/10.1093/ej/ueag123)

[Course map](README.md) · [Quantum 101](quantum-101.md) · [AI 101](ai-101.md)

[Follow one claim through three game trees](one-claim.md) · [Matched staffing experiment](notebooks/ai-101.ipynb)

[Open the Nashpy Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Notebook](notebooks/econ-101.ipynb)

[Earlier talk and speaker notes · slides 1–4, 6–8, 12, 23 and 25–26](../talks/satquml/README.md) · [Watch the lesson film](../../media/tutorials/Econ-101.mp4)

Two robots carry out decisions for two verification desks. One desk flags a contradiction and the other does not. A timely message can transmit a fresh flag. A plan agreed in advance must work across the possible flags. To see the difference, start with the simplest version: the two robots only need to choose the same output gate. Then restore the private clues and the claim’s actual scoring rule.

![A single verification case animated from private flags through local measurements and robot execution to the shared payoff.](figures/claim-round.gif)

| Questions | What you will work out |
| --- | --- |
| [1 · Who chooses?](#players) | Read a payoff matrix and a game tree. |
| [2 · What can advice accomplish?](#advice) | Check whether a player would follow a recommendation. |
| [3 · What is a fresh message worth?](#private-clues) | Solve a two-desk case and then a three-room meeting. |

<a id="players"></a>

## 1 · Who chooses, what can they do, and how do we score it?

A **player** is a decision-maker. Call the friends A and B. An **action** is one choice, East (E) or West (W). A **strategy** is a complete plan for what to do with whatever the player is allowed to know. Here there is no private clue yet, so “go East” is a complete plan. A **payoff** is the number a player assigns to an outcome. Both receive 1 for meeting and 0 for missing. This makes it a **common-payoff game**. Each decides separately and both care about the same result.

| A chooses ↓ / B chooses → | East | West |
| --- | --- | --- |
| **East** | (1, 1) | (0, 0) |
| **West** | (0, 0) | (1, 1) |

Read one cell aloud. A goes East, B goes West, so the pair of payoffs is (0, 0). The first number is A’s and the second is B’s. In a **Nash equilibrium**, changing only your own action cannot improve your payoff given the other player’s choice. Both-East and both-West each pass that test. Knowing that both are stable still leaves the friends choosing between them. Schelling’s **focal point** is a choice each expects the other to recognize, such as a prominent clock at the east exit. The clock works through shared expectations. [Nash, 1950; Schelling, 1960; Royal Swedish Academy, 2005](#references)

| Nobel laureates in economics | The question their work helps us ask |
| --- | --- |
| John Nash, John Harsanyi and Reinhard Selten (1994) | Nash asks whether a unilateral change pays. Harsanyi models privately known types. Selten studies the credibility of plans once play reaches a later decision. |
| Thomas Schelling and Robert Aumann (2005) | Schelling explains how shared expectations can pick a meeting place. Aumann asks when players have an incentive to follow correlated advice. |

[1994 Nobel Prize in Economics and contributions](https://www.aeaweb.org/articles?id=10.1257/jep.11.3.159) · [2005 Nobel Prize in Economics background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2005.pdf)

![A chooses East or West. B chooses without observing A. Both-East and both-West pay one to each. A dashed line joins B’s two decision nodes.](figures/gate-tree.svg)

*The game tree* Read down a branch to see which choices produce a payoff. The dashed line joins B’s two nodes into an **information set**. B knows it is time to choose and cannot tell which node was reached. Drawing A first is a way to show simultaneous choice on paper. If B actually saw A’s move, these would be two distinguishable nodes and B could always follow A.

<a id="advice"></a>

## 2 · When does a random device help?

A **bit** is a symbol with two possible values, 0 or 1. Let $P$ mean probability. Two independent fair coins produce four equally likely pairs, 00, 01, 10, 11. If 0 means East and 1 means West, two pairs match, so $P(\text{meet})=2/4=1/2$. Show the **same** fair coin to both friends and they meet with probability 1. A fixed prior agreement, “East every time,” also earns 1. The shared coin is useful when the friends want to alternate fairly or have no preferred gate. They can draw it before learning anything new.

**Aumann’s question goes one step further.** A mediator draws a pair of recommended actions from a known distribution and privately gives each player their own recommendation. A **correlated equilibrium** requires that each player, knowing their recommendation, weakly prefers following it to any unilateral deviation. In the gate game let the device recommend (E,E) half the time and (W,W) half the time. Told “East,” A knows that B was told “East.” Following gives 1 and switching gives 0. Check “West” and check B in the same way. This verifies obedience for this device and game. [Aumann, 1974, 1987](#references)

<details>
<summary>The obedience inequality, symbol by symbol

For two players, write $i$ for the one considering a change and $j$ for the other. Let $r$ be the recommendation to $i$, $t$ the recommendation to $j$, and $d$ an alternative action for $i$. Let $\mu(r,t)$ be the chance of those recommendations in that order. Write $u_i(r,t)$ for $i$’s payoff when $i$ plays $r$ and $j$ plays $t$. For each $i,r,d$ the test is

$$
\sum_t \mu(r,t)\,[u_i(r,t)-u_i(d,t)]\ \geq\ 0 .
$$

The sum adds over the recommendations $i$ cannot see. For an East recommendation and a West deviation the left side is $(1/2)(1-0)=1/2$. Dividing by the probability of hearing “East,” $1/2$, gives a conditional gain of 1. A recommendation that never occurs puts no restriction on behavior.

</details>

A **message** can carry information its sender has just learned. Cheap talk is a nonbinding announcement with no direct payoff cost in the model. Cooper and colleagues varied one-way and two-way talk in laboratory coordination games and found that the effect depended on the game and who could speak. A clue-dependent message with a delivery deadline is a different experimental condition from drawing the same coin in advance. [Cooper et al., 1992](#references)

<a id="private-clues"></a>

## 3 · What changes once each desk sees a different clue?

**One claim, two desks.** A privately sees a flag $x$ and B privately sees a flag $y$. Each is 0 for no contradiction flagged or 1 for a contradiction flagged. A **type** is information privately observed before choosing. A **prior** is the distribution of type pairs before either clue is seen. Harsanyi’s Bayesian game formulation lets a rule say “do this for type 0, do that for type 1.” The players here are the desks, and each desk can delegate execution to a human or AI. First suppose both workers execute perfectly. [Harsanyi, 1967; Zhang, 2026](#references)

Each desk returns a bit, $a$ or $b$. The symbol $\oplus$ (XOR) is 1 when the two bits differ, 0 when they match. The symbol $\lor$ (OR) is 1 when at least one flag is 1. The simulated team wins when $a\oplus b=x\lor y$. The **pair of bits** encodes the team answer. A single bit from one desk cannot be read as a verdict in isolation.

**Match the green diagonal** At the station, compare the two destinations. In ClaimVerify, compare the required answer with the reported answer. Warning/warning and no warning/no warning win. The evidence fixes the row before the team report is scored. OR asks whether either record warns. XOR (exclusive OR) asks whether two buttons differ. Both are classical logic. [Classical XOR truth table, NIST](https://csrc.nist.gov/glossary/term/exclusive_OR) · [Same-destination robot game](quantum-101.md#games)

**Station and claim, one notation.** At the station the actions $a,b$ must match. In the two-desk benchmark they must jointly encode the warning in the two records $x,y$. Direct reporting to a timely OR receiver gets all four flag pairs right. Under the assumed XOR receiver, buttons must differ when either record warns and match when neither warns. A missed warning and a false warning are both errors. [Truth table, clinical comparison and simulation](one-claim.md#decode)

| Private flags $(x,y)$ | Required relation | Winning outputs $(a,b)$ |
| --- | --- | --- |
| (0,0) | Match | 00, 11 |
| (0,1) | Differ | 01, 10 |
| (1,0) | Differ | 01, 10 |
| (1,1) | Differ | 01, 10 |

Take the high-risk case $x=1,y=0$ worth 2 points. Success pays $+2$. Failure pays $-0.7\times2\times(1+0.5)=-2.10$ under the study’s scoring rule. The researcher can see both flags to score this matrix. A sees only the row player’s own flag, and B sees only its own flag. Each cell gives their shared gross score, counted once.

| A outputs ↓ / B outputs → | 0 | 1 |
| --- | ---: | ---: |
| **0** | −2.10 | +2.00 |
| **1** | +2.00 | −2.10 |

**Solve the uniform teaching case.** Suppose each of the four flag pairs is equally likely. A local deterministic plan fixes four answers in advance, $A_0,A_1,B_0,B_1$, one for each possible flag at each desk. Take the XOR of all four predicted parities. Each answer appears twice, so the result is 0. The required parities are 0, 1, 1, 1, whose XOR is 1. At least one type must fail. Always return $a=0,b=1$ and exactly three types win. The optimum is **3/4**. Any advance lottery independent of the flags averages complete plans and preserves this bound. A timely one-way message gives A another option. Send $x$, output 0, and let B output $x\lor y$. All four types now win. [Brunner & Linden, 2013](#references)

**A classical mediator who sees both clues before sending advice has a different capability.** It could send winning actions for every type. A source limited to advance randomness can send correlated private instructions, but those instructions must work for every possible future clue pair. Comparing the second resource with the Bell pair is the subject of Quantum 101. Whether people follow either recommendation still depends on their incentives.

Try the same claim with a human analyst at A and an AI service at B. Compare a queued handoff with a fast interface, and rerun either timing with two human workers. [Worked human–AI comparison](ai-101.md#when-quantum-helps)

<a id="message-deadlines"></a>

### When does a timely bit earn more?

Let $q$ be the probability that A’s one-way message reaches B before they must act, independent of the private inputs. Compare equal costs and an ideal pair already on hand. If the bit arrives late, both desks use their agreed fallback. B knows whether it received the bit. A can use the same action either way.

| Game | Late bit | On-time bit | Attempted message | Tie with the pair |
| --- | ---: | ---: | --- | --- |
| ClaimVerify, four equally likely flag pairs | $3/4$ | $1$ | $3/4+q/4$ | $q=\sqrt{2}-1\approx41.42\%$ (slide 25) |
| Triangle, nine equally likely starts | $5/9$ | $2/3$ | $5/9+q/9$ | $q=1/4=25\%$ (slide 27) |

For ClaimVerify, A sends its flag and always outputs 0. If the bit arrives, B outputs the OR of the two flags. If late, B outputs 1. Set $3/4+q/4=(1+1/\sqrt{2})/2$ and solve for $q$. For the triangle, set $5/9+q/9=7/12$. The two thresholds answer questions with different winning actions. [Compare both in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

### The triangle, a physical check

Two couriers start independently in rooms 1, 2 or 3, each room equally likely. Both must move one edge. They earn 1 if they **finish** in the same room. Starting together counts only if they finish together. Passing on an edge earns 0. Let $x,y$ now denote room numbers. Each knows their own room. A local action bit 0 means the lower-numbered exit, 1 the higher. The code’s room indices 0,1,2 correspond to the tutorial’s 1,2,3. [Tucker et al., 2024, §3.1](#references)

| Start | Bit 0 | Bit 1 |
| --- | ---: | ---: |
| 1 | 2 | 3 |
| 2 | 1 | 3 |
| 3 | 1 | 2 |

**No message.** Always use exit 0. Each courier ends in room 1 with probability $2/3$, room 2 with probability $1/3$. They meet with probability $(2/3)^2+(1/3)^2=5/9$. To see why this is best, a local plan chooses one of two exits at each of three starts, giving $2^3=8$ plans per person. Enumerate all $8\times8=64$ pairs, including different plans for A and B. The highest score is five wins across nine starts. A lottery over these scores cannot beat the highest one.

**One timely bit.** A follows the same plan, then uses a bit to say “I’m going to 1” or “I’m going to 2.” B can join unless already starting at A’s destination, an event of probability $1/3$. Thus $2/3$ is achievable and optimal for this one-way resource. Let $q$ denote the chance the bit arrives in time, independent of the starts. If late, B uses its lower exit. The total is $(1-q)5/9+q(2/3)=5/9+q/9$. An available ideal pair achieves $7/12$ (next lesson). At equal route costs, the two tie when $q=1/4$. Over 36 rounds the expected counts for no message, an ideal pair, and an always-timely bit are 20, 21, and 24. Actual counts fluctuate.

<details>
<summary>All 64 strategy pairs and the complete triangle tree

Read a plan such as `001` from left to right by room. It means “lower, lower, higher” from rooms 1, 2 and 3. In this matrix a cell counts the number of wins out of nine starts. Each player’s expected payoff is the cell divided by nine. The `001` here lists three **actions**. In AI 101 the same three characters in a role code label three **institutional switches**.

| A plan ↓ / B plan → | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 000 | 5 | 4 | 3 | 2 | 4 | 3 | 2 | 1 |
| 001 | 4 | 5 | 3 | 4 | 2 | 3 | 1 | 2 |
| 010 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 011 | 2 | 4 | 3 | 5 | 1 | 3 | 2 | 4 |
| 100 | 4 | 2 | 3 | 1 | 5 | 3 | 4 | 2 |
| 101 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 110 | 2 | 1 | 3 | 2 | 4 | 3 | 5 | 4 |
| 111 | 1 | 2 | 3 | 4 | 2 | 3 | 4 | 5 |

![Complete triangle tree. Each of the nine start pairs has four action leaves. A's choice is identical in information across a row, B's across its column, independently of A's action.](figures/triangle-tree.svg)

Nature draws each pair of rooms with probability $1/9$. An A label such as A1 identifies **one information set** across the first row. B2 identifies one information set at both B nodes across every panel of the second column. B cannot see A’s room or move. For the top middle panel, only the last leaf pays 1. This is the 11 readout used in the quantum derivation.

</details>

### Try it

```text
for each complete plan for A and each complete plan for B:
    count the starting pairs on which the resulting destinations coincide
    divide that count by 9
keep the largest fraction
```

[Install once](README.md#lab) and run from the repository root

```bash
python scripts/coordination_101.py econ --on-time 0.25
```

**Check yourself** What happens at $q=0$ and $q=1$? Why can a shared coin solve the gates but miss one claim type?

<details><summary>Answers

The triangle gives $5/9$ and $2/3$. At the gates, a single pair of matching actions always works. In ClaimVerify the rewarded relation changes across flag pairs. One advance lottery cannot make a losing local plan disappear on every type. Under the actual study prior the classical ceiling is 0.7646 for ClaimVerify, because the four types occur with different frequencies. [Study inputs and ceilings](../../results/camera_ready_sensitivity/weighted_game_bounds.csv)

</details>

**Takeaway** The payoff matrix tells you which pairs the team wants. An information set tells you which choices a player can distinguish. A device, message or measurement changes the attainable distribution over those pairs. [Next: How does a qubit change those probabilities?](quantum-101.md)

<a id="references"></a>

## References

- Nash, J. F. (1950). Equilibrium points in n-person games. *PNAS*, 36, 48–49. [DOI](https://doi.org/10.1073/pnas.36.1.48)
- Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press. [Book record](https://books.google.com/books?id=Ctl-AAAAMAAJ)
- Harsanyi, J. C. (1967). Games with incomplete information played by “Bayesian” players, I: The basic model. *Management Science*, 14, 159–182. [DOI](https://doi.org/10.1287/mnsc.14.3.159)
- Aumann, R. J. (1974). Subjectivity and correlation in randomized strategies. *Journal of Mathematical Economics*, 1, 67–96. [DOI](https://doi.org/10.1016/0304-4068%2874%2990037-8)
- Aumann, R. J. (1987). Correlated equilibrium as an expression of Bayesian rationality. *Econometrica*, 55, 1–18. [DOI](https://doi.org/10.2307/1911154)
- Cooper, R., DeJong, D. V., Forsythe, R., & Ross, T. W. (1992). Communication in coordination games. *Quarterly Journal of Economics*, 107, 739–771. [Publisher](https://academic.oup.com/qje/article-abstract/107/2/739/1838346)
- Royal Swedish Academy of Sciences (1994, 2005). Harsanyi, Nash and Selten shared the 1994 Nobel Prize in Economics for equilibrium analysis in noncooperative games. Aumann and Schelling shared the 2005 Nobel Prize in Economics for game-theoretic work on conflict and cooperation. [1994 Nobel Prize in Economics announcement](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [2005 scientific background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2005.pdf)
- Brunner, N., & Linden, N. (2013). Connection between Bell nonlocality and Bayesian game theory. *Nature Communications*, 4, 2057. [DOI](https://doi.org/10.1038/ncomms3057)
- Tucker, J., Strange, P., Mironowicz, P., & Quintanilla, J. (2024). Quantum-assisted rendezvous on graphs. *New Journal of Physics*, 26, 093038. [Full text, `3.1](https://arxiv.org/html/2405.14951v3#S3.SS1)
- Zhang, L. (2026). *Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark*. NeurIPS SaTQuML workshop. [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Exact protocol controls](../../results/robot_pilot_v1/protocol_bounds.csv)

Use the same team optimum to ask which pair prices beat both classical local handling and expert review. [Three conditional regions](adoption-theory.md#slices)

[Reading path](../../README.md#route) · [1 · Background](../../README.md#background) · [Next → 2 · Research questions](../../README.md#questions)
