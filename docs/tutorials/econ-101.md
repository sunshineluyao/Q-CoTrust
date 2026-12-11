# Econ 101 · How can two people coordinate? 两个人怎样配合？

<a id="history"></a>

## Four economists and the decisions they studied / 四位诺贝尔经济学奖得主分别问了什么？

The Nobel Prize in Economics is the common name for The Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred Nobel. / “诺贝尔经济学奖”的正式名称是“瑞典中央银行纪念阿尔弗雷德·诺贝尔经济学奖”。 [Nobel Prize educational materials](https://www.nobelprize.org/uploads/2021/10/Speakersmanuscript_Economicsciences_2021_Nobelprizelessons.pdf)

Game theory studies choices whose consequences depend on what other people choose. John von Neumann and Oskar Morgenstern’s 1944 book helped establish that framework. A **player** chooses, a **strategy** tells the player what to do with the information available, and a **payoff** measures how the player values the result. A coordination game rewards actions that fit together. [Harsanyi’s historical account](https://www.nobelprize.org/uploads/2018/06/harsanyi-lecture.pdf)

| Scholar and work / 学者与著作 | Representative decision / 决策问题 | What the idea adds / 学到了什么 |
| --- | --- | --- |
| John Nash · 1950 · 1994 Nobel Prize in Economics / 纳什 | If both travelers choose East, would either switch alone? 两人都选东门时，一人改选是否划算？ | An equilibrium tests whether a unilateral change pays. A game may have several equilibria. [Nash, *PNAS*](https://doi.org/10.1073/pnas.36.1.48) |
| Thomas Schelling · 1960 · 2005 Nobel Prize in Economics / 谢林 | Two people want to meet in New York. Where will both look if they never agreed on a place? 没约地点的两个人，在纽约会去哪找对方？ | A focal point is a choice each expects the other to recognize. [*The Strategy of Conflict*](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) |
| John Harsanyi · 1967–68 · 1994 Nobel Prize in Economics / 哈萨尼 | How would you bid if only your rival knew their valuation? 你不知道对手给物品的估值，怎样出价？ | A Bayesian game specifies private types and beliefs. A strategy may depend on the player’s own type. The auction illustrates the idea. [Harsanyi, *Management Science*](https://doi.org/10.1287/mnsc.14.3.159) |
| Robert Aumann · 1974 · 2005 Nobel Prize in Economics / 奥曼 | A mediator tells one participant to wait. After hearing this advice, would that person follow it? 协调者建议你等：遵从建议合算吗？ | Correlated equilibrium requires that following each recommendation be optimal given what the recipient knows. [Aumann, *Journal of Mathematical Economics*](https://doi.org/10.1016/0304-4068(74)90037-8) |

The dates of the work differ from the dates of the prizes. Harsanyi, Nash and Reinhard Selten shared the 1994 Nobel Prize in Economics for equilibrium analysis. Aumann and Schelling shared the 2005 Nobel Prize in Economics for game-theoretic work on conflict and cooperation. 年份先后梳理的是著作，不意味着后来的概念取代了早先的概念。 [1994 Nobel Prize in Economics](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [2005 Nobel Prize in Economics and background](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf)

**The bridge to human–AI decisions.** In parallel, Jacob Marschak (1955) and Roy Radner (1962) studied a team with a common objective and different local information. The team chooses local decision rules in advance to maximize expected shared payoff. Herbert Simon studied how organizations decide with limited time and attention. He shared the 1975 ACM A.M. Turing Award in computing with Allen Newell and received the 1978 Nobel Prize in Economics. Together these questions motivate examining which executor is assigned to each site and which information it can use. / 目标一致不保证信息共享。先问各处根据什么信息选行动，再问应由哪位人或哪个软件来执行。 [Marschak](https://doi.org/10.1287/mnsc.1.2.127) · [Radner](https://doi.org/10.1214/aoms/1177704455) · [Newell & Simon’s Turing lecture](https://doi.org/10.1145/360018.360022) · [Simon’s economics lecture](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf) · [Distributed human–AI system](ai-101.md#distributed-first)



**Economics asks what the two offices can agree to before either record arrives.** Write their complete local rules, score the 16 combinations, and identify the team optimum. Use NumPy for the maximum, SciPy/HiGHS for the best worst-type service, and Nashpy to check unilateral best replies in the two-player game. Aumann's obedience condition asks a further question about following advice. / 经济学先求团队共同净值，再区分单边稳定和收到建议后的服从。 [Definitions and pseudocode](adoption-theory.md#team101) · [Fairness and frontier](adoption-theory.md#welfare) · [Harsanyi](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Anufriev et al., *Economic Journal*, 2026](https://doi.org/10.1093/ej/ueag123)


[Course map / 导读](README.md) · [Quantum 101 / 量子篇](quantum-101.md) · [AI 101 / 人机篇](ai-101.md)

[Follow one claim through three game trees / 沿三棵博弈树核查同一案](one-claim.md) · [Matched staffing experiment / 人人与人机的配对实验](notebooks/ai-101.ipynb)

[Open the Nashpy Colab / 打开互动实验](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Notebook / 笔记本](notebooks/econ-101.ipynb)

[Talk and bilingual speaker cues · slides 1–4, 6–8, 12, 23 and 25–26 / 演讲与逐页中英口播](../talks/satquml/README.md) · [Watch the lesson film / 观看本课动画](../../media/tutorials/Econ-101.mp4)

Two robots carry out decisions for two verification desks. One desk flags a contradiction and the other does not. A timely message can transmit a fresh flag. A plan agreed in advance must work across the possible flags. To see the difference, start with the simplest version: the two robots only need to choose the same output gate. Then restore the private clues and the claim’s actual scoring rule.

两个机器人为两个核查站执行决定。一个站发现矛盾，另一个没有。及时消息能传新线索，事前约定则要适应尚未知晓的各种线索。先把同一任务简化为“两台机器人选同一个输出门”，借谢林的会合问题看懂协调；再把线索和核查的判分规则放回来。

![A single verification case animated from private flags through local measurements and robot execution to the shared payoff.](figures/claim-round.gif)

| Questions / 导读 | What you will work out / 你能亲手算出什么 |
| --- | --- |
| [1 · Who chooses? 谁在选？](#players) | Read a payoff matrix and a game tree. 读懂收益矩阵和博弈树。 |
| [2 · What can advice accomplish? 建议怎样帮忙？](#advice) | Check whether a player would follow a recommendation. 算一算照建议行事是否划算。 |
| [3 · What is a fresh message worth? 新消息值多少？](#private-clues) | Solve a two-desk case and then a three-room meeting. 解出两站核查和三间屋会合。 |

<a id="players"></a>

## 1 · Who chooses, what can they do, and how do we score it? 谁来选、选什么、怎么算分？

A **player** is a decision-maker. Call the friends A and B. An **action** is one choice, East (E) or West (W). A **strategy** is a complete plan for what to do with whatever the player is allowed to know. Here there is no private clue yet, so “go East” is a complete plan. A **payoff** is the number a player assigns to an outcome. Both receive 1 for meeting and 0 for missing. This makes it a **common-payoff game**. Each decides separately and both care about the same result.

**玩家**是做决定的人，记作 A、B。**动作**是这一次选东门 E 或西门 W。**策略**是完整计划，规定看到每种可能信息时怎么办。现在还没有私人线索，所以“一律去东门”已经是完整策略。**收益**是给结果打的分。见面两人各得 1 分，错过各得 0 分。这是**共同收益博弈**，两人各自决策，把同一个结果看作成功。

| A chooses ↓ / B chooses → | East / 东 | West / 西 |
| --- | --- | --- |
| **East / 东** | (1, 1) | (0, 0) |
| **West / 西** | (0, 0) | (1, 1) |

Read one cell aloud. A goes East, B goes West, so the pair of payoffs is (0, 0). The first number is A’s and the second is B’s. In a **Nash equilibrium**, changing only your own action cannot improve your payoff given the other player’s choice. Both-East and both-West each pass that test. Knowing that both are stable still leaves the friends choosing between them. Schelling’s **focal point** is a choice each expects the other to recognize, such as a prominent clock at the east exit. The clock works through shared expectations. [Nash, 1950; Schelling, 1960; Royal Swedish Academy, 2005](#references)

读一个格子：A 去东门，B 去西门，收益为 (0, 0)，前一个数属于 A，后一个属于 B。**纳什均衡**指给定对方的选择，任何一人单独改选都不能让自己得分更高。同去东门、同去西门都是均衡。可两个答案都讲得通，朋友依然可能走散。谢林说的**焦点**，是双方都预期对方也会想到的选项，例如东门有一座人人认得的大钟。

| Nobel laureates in economics / 诺贝尔经济学奖得主 | The question their work helps us ask / 怎样用到这堂课 |
| --- | --- |
| John Nash, John Harsanyi and Reinhard Selten (1994) | Nash asks whether a unilateral change pays. Harsanyi models privately known types. Selten studies the credibility of plans once play reaches a later decision. / 纳什问单方改选是否合算；哈萨尼把私人信息写进博弈；泽尔滕追问轮到后续决策时计划是否可信。 |
| Thomas Schelling and Robert Aumann (2005) | Schelling explains how shared expectations can pick a meeting place. Aumann asks when players have an incentive to follow correlated advice. / 谢林解释共同预期怎样帮人选地点；奥曼问怎样的相关建议能让人愿意遵从。 |

[1994 Nobel Prize in Economics and contributions](https://www.aeaweb.org/articles?id=10.1257/jep.11.3.159) · [2005 Nobel Prize in Economics background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2005.pdf)

![A chooses East or West. B chooses without observing A. Both-East and both-West pay one to each. A dashed line joins B’s two decision nodes.](figures/gate-tree.svg)

*The game tree / 博弈树.* Read down a branch to see which choices produce a payoff. The dashed line joins B’s two nodes into an **information set**. B knows it is time to choose and cannot tell which node was reached. Drawing A first is a way to show simultaneous choice on paper. If B actually saw A’s move, these would be two distinguishable nodes and B could always follow A. 图从上往下读。虚线把 B 的两个决策点连成一个**信息集**，表示 B 做决定时分不清自己处在哪一条路径上。若 B 真能看到 A 刚选了哪个门，它就可以跟过去。

<a id="advice"></a>

## 2 · When does a random device help? 什么时候借一个随机装置有用？

A **bit** is a symbol with two possible values, 0 or 1. Let $P$ mean probability. Two independent fair coins produce four equally likely pairs, 00, 01, 10, 11. If 0 means East and 1 means West, two pairs match, so $P(\text{meet})=2/4=1/2$. Show the **same** fair coin to both friends and they meet with probability 1. A fixed prior agreement, “East every time,” also earns 1. The shared coin is useful when the friends want to alternate fairly or have no preferred gate. They can draw it before learning anything new.

**比特**只有 0、1 两种取值。$P$ 表示概率。两人各掷一枚公平硬币，00、01、10、11 各占四分之一。约定 0 去东门、1 去西门，则有两种能碰头，概率为二分之一。两人看**同一枚**硬币，每次都能碰头。事先约好“一律去东门”也能全赢。若两个门应各用一半，公共硬币就有额外用途。它可以在新线索出现之前掷好。

**Aumann’s question goes one step further.** A mediator draws a pair of recommended actions from a known distribution and privately gives each player their own recommendation. A **correlated equilibrium** requires that each player, knowing their recommendation, weakly prefers following it to any unilateral deviation. In the gate game let the device recommend (E,E) half the time and (W,W) half the time. Told “East,” A knows that B was told “East.” Following gives 1 and switching gives 0. Check “West” and check B in the same way. This verifies obedience for this device and game. [Aumann, 1974, 1987](#references)

**奥曼多问了一步。** 中介按双方都知道的概率，抽出一对动作建议，然后私下各告诉一人。所谓**相关均衡**，要求每个玩家在知道自己的建议后，照办的预期收益至少和擅自改选一样高。让装置一半时间同时建议“东”，一半同时建议“西”。A 收到“东”，就知道 B 也收到了“东”。照做得 1 分，改去西门得 0 分。对“西”的建议和对 B 也逐一验算，就检验了这个装置的服从条件。

<details>
<summary>The obedience inequality, symbol by symbol / 把服从条件写成公式</summary>

For two players, write $i$ for the one considering a change and $j$ for the other. Let $r$ be the recommendation to $i$, $t$ the recommendation to $j$, and $d$ an alternative action for $i$. Let $\mu(r,t)$ be the chance of those recommendations in that order. Write $u_i(r,t)$ for $i$’s payoff when $i$ plays $r$ and $j$ plays $t$. For each $i,r,d$ the test is

$$
\sum_t \mu(r,t)\,[u_i(r,t)-u_i(d,t)]\ \geq\ 0 .
$$

The sum adds over the recommendations $i$ cannot see. For an East recommendation and a West deviation the left side is $(1/2)(1-0)=1/2$. Dividing by the probability of hearing “East,” $1/2$, gives a conditional gain of 1. A recommendation that never occurs puts no restriction on behavior.

$i$ 是考虑改变动作的人，$j$ 是对方，$r$ 是给自己的建议，$t$ 是给对方的建议，$d$ 是自己想改选的动作。$\mu(r,t)$ 是抽到这组建议的概率，$u_i$ 是自己的收益。方括号里是“照做收益减去改选收益”。$\sum_t$ 对自己看不到的各种对方建议求和，$\geq0$ 表示改选没有好处。若游戏还有私人线索，检验时还须以自己的线索和收到的建议为条件，并说明允许哪些改选。

</details>

A **message** can carry information its sender has just learned. Cheap talk is a nonbinding announcement with no direct payoff cost in the model. Cooper and colleagues varied one-way and two-way talk in laboratory coordination games and found that the effect depended on the game and who could speak. A clue-dependent message with a delivery deadline is a different experimental condition from drawing the same coin in advance. [Cooper et al., 1992](#references)

**消息**可以携带发送者刚获得的新信息。博弈论中的“廉价沟通”指没有直接收益成本、也不强制兑现的发言。Cooper 等人在实验中改变单向、双向沟通条件，发现效果取决于博弈以及谁能发言。在今天的模型里，“看过线索再及时发消息”和“事先共用一枚硬币”对应两种信息条件。

<a id="private-clues"></a>

## 3 · What changes once each desk sees a different clue? 两站各有私人线索之后，会怎样？

**One claim, two desks.** A privately sees a flag $x$ and B privately sees a flag $y$. Each is 0 for no contradiction flagged or 1 for a contradiction flagged. A **type** is information privately observed before choosing. A **prior** is the distribution of type pairs before either clue is seen. Harsanyi’s Bayesian game formulation lets a rule say “do this for type 0, do that for type 1.” The players here are the desks, and each desk can delegate execution to a human or AI. First suppose both workers execute perfectly. [Harsanyi, 1967; Zhang, 2026](#references)

**同一件核查案，两个站点。** A 看到自己的标记 $x$，B 看到自己的标记 $y$。0 表示本站没有发现矛盾，1 表示发现了矛盾。**类型**是行动前私下看到的信息。**先验分布**表示看线索前，各种线索组合出现的概率。哈萨尼的贝叶斯博弈把策略写成“我看到 0 怎么办、看到 1 怎么办”。两个站点是玩家，每站可以让人或 AI 执行动作。先假设执行者都不会出错。

Each desk returns a bit, $a$ or $b$. The symbol $\oplus$ (XOR) is 1 when the two bits differ, 0 when they match. The symbol $\lor$ (OR) is 1 when at least one flag is 1. The simulated team wins when $a\oplus b=x\lor y$. The **pair of bits** encodes the team answer. A single bit from one desk cannot be read as a verdict in isolation.

两站分别交回 $a,b$ 两个比特。$\oplus$ 叫“异或”，两位不同得 1，相同得 0。$\lor$ 叫“或”，至少有一个标记是 1 就得 1。判分规则是 $a\oplus b=x\lor y$。两个结果**合起来**编码答案。例如一站报 1，并不能单独解释成整条消息是假的。

**Match the green diagonal / 相同就赢。** At the station, compare the two destinations. In ClaimVerify, compare the required answer with the reported answer. Warning/warning and no warning/no warning win. The evidence fixes the row before the team report is scored. OR asks whether either record warns. XOR (exclusive OR) asks whether two buttons differ. Both are classical logic. / 车站比较两人的目的地，核查比较证据要求的答案与实际报告。两者各自相同就赢。只有两份记录合起来才能确定核查表的行。[Classical XOR truth table, NIST](https://csrc.nist.gov/glossary/term/exclusive_OR) · [Same-destination robot game](quantum-101.md#games)

**Station and claim, one notation.** At the station the actions $a,b$ must match. In the two-desk benchmark they must jointly encode the warning in the two records $x,y$. Direct reporting to a timely OR receiver gets all four flag pairs right. Under the assumed XOR receiver, buttons must differ when either record warns and match when neither warns. A missed warning and a false warning are both errors. / 同门会合与报对警示使用同一对动作符号，得分的具体条件由任务决定。[Truth table, clinical comparison and simulation](one-claim.md#decode)

| Private flags $(x,y)$ / 私人线索 | Required relation / 赢的条件 | Winning outputs $(a,b)$ / 得分的组合 |
| --- | --- | --- |
| (0,0) | Match / 相同 | 00, 11 |
| (0,1) | Differ / 不同 | 01, 10 |
| (1,0) | Differ / 不同 | 01, 10 |
| (1,1) | Differ / 不同 | 01, 10 |

Take the high-risk case $x=1,y=0$ worth 2 points. Success pays $+2$. Failure pays $-0.7\times2\times(1+0.5)=-2.10$ under the study’s scoring rule. The researcher can see both flags to score this matrix. A sees only the row player’s own flag, and B sees only its own flag. Each cell gives their shared gross score, counted once.

取高风险、价值 2 分且 $x=1,y=0$ 的一案。成功得 2 分，失败按模型扣 2.10 分。研究者事后看到两条线索，才能用下表给分。行动时两站各自只知道自己的标记。每格写的是两站共享的一份毛收益。

| A outputs ↓ / B outputs → | 0 | 1 |
| --- | ---: | ---: |
| **0** | −2.10 | +2.00 |
| **1** | +2.00 | −2.10 |

**Solve the uniform teaching case.** Suppose each of the four flag pairs is equally likely. A local deterministic plan fixes four answers in advance, $A_0,A_1,B_0,B_1$, one for each possible flag at each desk. Take the XOR of all four predicted parities. Each answer appears twice, so the result is 0. The required parities are 0, 1, 1, 1, whose XOR is 1. At least one type must fail. Always return $a=0,b=1$ and exactly three types win. The optimum is **3/4**. Any advance lottery independent of the flags averages complete plans and preserves this bound. A timely one-way message gives A another option. Send $x$, output 0, and let B output $x\lor y$. All four types now win. [Brunner & Linden, 2013](#references)

**解出教学版。** 四种线索等概率。把两站“看到 0 怎么答、看到 1 怎么答”的四个答案写下来，记为 $A_0,A_1,B_0,B_1$。把四种线索对应的预测异或值再异或一遍，每个答案出现两次，必然抵消为 0。题目要求的四个值 0、1、1、1 异或起来等于 1。因此至少错一类。若两站一直分别报 0 和 1，正好赢三类，最优成功率就是 **3/4**。事先在线索无关的方案间抽签也突破不了它。若 A 能及时把 $x$ 发给 B，则 A 报 0，B 报 $x\lor y$，四类全对。

**A classical mediator who sees both clues before sending advice has a different capability.** It could send winning actions for every type. A source limited to advance randomness can send correlated private instructions, but those instructions must work for every possible future clue pair. Comparing the second resource with the Bell pair is the subject of Quantum 101. Whether people follow either recommendation still depends on their incentives.

**中介什么时候看到线索，决定了它能做什么。** 若中介看到两条线索再及时分别给建议，就能让四类全赢。若它只能事前分发相关的私人指令，这套指令必须适用于以后可能出现的所有线索组合。量子篇比较的正是后一种资源与纠缠对。玩家是否愿意照办还要另算。

Try the same claim with a human analyst at A and an AI service at B. Compare a queued handoff with a fast interface, and rerun either timing with two human workers. / 保持核查案不变，将乙站交给 AI，比较排队接口与快接口；再把同样的时限给两名人工执行者。[Worked human–AI comparison / 人机对照算例](ai-101.md#when-quantum-helps)

<a id="message-deadlines"></a>

### When does a timely bit earn more? / 一位消息何时更有用？

Let $q$ be the probability that A’s one-way message reaches B before they must act, independent of the private inputs. Compare equal costs and an ideal pair already on hand. If the bit arrives late, both desks use their agreed fallback. B knows whether it received the bit. A can use the same action either way.

| Game / 游戏 | Late bit / 迟到 | On-time bit / 准时 | Attempted message / 尝试传话 | Tie with the pair / 与理想对打平的及时率 |
| --- | ---: | ---: | --- | --- |
| ClaimVerify, four equally likely flag pairs / 四类等概率核查案 | $3/4$ | $1$ | $3/4+q/4$ | $q=\sqrt{2}-1\approx41.42\%$ (slide 25) |
| Triangle, nine equally likely starts / 九种等概率起点 | $5/9$ | $2/3$ | $5/9+q/9$ | $q=1/4=25\%$ (slide 27) |

For ClaimVerify, A sends its flag and always outputs 0. If the bit arrives, B outputs the OR of the two flags. If late, B outputs 1. Set $3/4+q/4=(1+1/\sqrt{2})/2$ and solve for $q$. For the triangle, set $5/9+q/9=7/12$. The two thresholds answer questions with different winning actions. / 核查案里，甲发自己的线索并一直报 0。及时，乙按两条线索的“或”作答；迟到，乙报 1。三间房统计的是会合。把两行各自的传话成功率和对应的纠缠成功率画在一起，就能读出两个交点。[Compare both in Colab / 在 Colab 中比较](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

### The triangle, a physical check / 用三间屋检查这套思路

Two couriers start independently in rooms 1, 2 or 3, each room equally likely. Both must move one edge. They earn 1 if they **finish** in the same room. Starting together counts only if they finish together. Passing on an edge earns 0. Let $x,y$ now denote room numbers. Each knows their own room. A local action bit 0 means the lower-numbered exit, 1 the higher. The code’s room indices 0,1,2 correspond to the tutorial’s 1,2,3. [Tucker et al., 2024, §3.1](#references)

两名送件员独立、等概率地从 1、2、3 号房中的一间出发，可能同屋。每人必须走一条边，只看**走完后**是否同屋。途中擦肩不算。此处 $x,y$ 改指起点房号，每人只知自己的起点。动作 0 指编号较小的邻屋，1 指较大的邻屋。程序从 0 开始编号，所以文中的 1、2、3 在代码中是 0、1、2。

| Start / 起点 | Bit 0 / 较小出口 | Bit 1 / 较大出口 |
| --- | ---: | ---: |
| 1 | 2 | 3 |
| 2 | 1 | 3 |
| 3 | 1 | 2 |

**No message.** Always use exit 0. Each courier ends in room 1 with probability $2/3$, room 2 with probability $1/3$. They meet with probability $(2/3)^2+(1/3)^2=5/9$. To see why this is best, a local plan chooses one of two exits at each of three starts, giving $2^3=8$ plans per person. Enumerate all $8\times8=64$ pairs, including different plans for A and B. The highest score is five wins across nine starts. A lottery over these scores cannot beat the highest one.

**无消息。** 都走较小出口，则每人有 $2/3$ 的概率到 1 号房，$1/3$ 的概率到 2 号房。两人同时到 1 或同时到 2 的概率相加，得 $5/9$。每人有三个起点，每处两个选择，共八套完整计划。两人共有 64 对计划，允许两人用不同计划。遍历后最多赢九种起点中的五种。事前抽签取这些成绩的加权平均，也不会超过最高分。

**One timely bit.** A follows the same plan, then uses a bit to say “I’m going to 1” or “I’m going to 2.” B can join unless already starting at A’s destination, an event of probability $1/3$. Thus $2/3$ is achievable and optimal for this one-way resource. Let $q$ denote the chance the bit arrives in time, independent of the starts. If late, B uses its lower exit. The total is $(1-q)5/9+q(2/3)=5/9+q/9$. An available ideal pair achieves $7/12$ (next lesson). At equal route costs, the two tie when $q=1/4$. Over 36 rounds the expected counts for no message, an ideal pair, and an always-timely bit are 20, 21, and 24. Actual counts fluctuate.

**一位及时消息。** A 沿用原计划，发一位说明“我要去 1”还是“我要去 2”。除非 B 原来就在 A 的目的地、又必须离开，否则它可以跟过去；失败概率为 $1/3$。任何单向方案都绕不开 B 恰好站在 A 目的地的情况，所以最优为 $2/3$。设消息及时率为 $q$ 且独立于起点。若迟到，B 就走较小出口，总成功率为 $5/9+q/9$。理想纠缠对达到 $7/12$，下一篇会推导。假设两种方案费用相同且对已备好，及时率 $q=1/4$ 时打平。无消息、理想纠缠、总能及时传一位，36 局平均见面次数依次为 20、21、24。

<details>
<summary>All 64 strategy pairs and the complete triangle tree / 完整的 64 格策略矩阵和博弈树</summary>

Read a plan such as `001` from left to right by room. It means “lower, lower, higher” from rooms 1, 2 and 3. In this matrix a cell counts the number of wins out of nine starts. Each player’s expected payoff is the cell divided by nine. The `001` here lists three **actions**. In AI 101 the same three characters in a role code label three **institutional switches**.

例如计划 `001` 指从 1、2、3 号房出发时依次选“小、小、大”。每格数字是九种起点中能赢几种，两人的期望收益都等于格内数字除以九。这里三位数依次指三个房间的动作；人机篇的三位机制代码另有含义。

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

自然以 $1/9$ 的概率选中每格。首行的 A1 是同一个信息集。第二列所有 B2（包括 A 选过 0 或 1 后的节点）也是同一个信息集。B 看不见 A 的房间或动作。上排中格只有最后的 11 能得 1 分，正是量子篇用来推导 $3/8$ 的那条路径。

</details>

### Try it / 动手算

```text
for each complete plan for A and each complete plan for B:
    count the starting pairs on which the resulting destinations coincide
    divide that count by 9
keep the largest fraction
```

遍历两人的完整计划，数一数九种起点中几种能见面，除以九，再挑最高分。[Install once / 安装](README.md#lab) and run from the repository root / 在仓库根目录运行：

```bash
python scripts/coordination_101.py econ --on-time 0.25
```

**Check yourself / 自测。** What happens at $q=0$ and $q=1$? Why can a shared coin solve the gates but miss one claim type? 把及时率调成 0、1 会怎样？为什么一枚公共硬币足够解决选门，却解不了所有核查情形？

<details><summary>Answers / 答案</summary>

The triangle gives $5/9$ and $2/3$. At the gates, a single pair of matching actions always works. In ClaimVerify the rewarded relation changes across flag pairs. One advance lottery cannot make a losing local plan disappear on every type. Under the actual study prior the classical ceiling is 0.7646 for ClaimVerify, because the four types occur with different frequencies. 三角形分别得 $5/9$、$2/3$。选门时“同去东门”永远可行。核查案则随线索改变“该相同还是不同”。研究中的四类出现频率不同，故经典上限是 0.7646。[Study inputs and ceilings / 实际频率与上限](../../results/camera_ready_sensitivity/weighted_game_bounds.csv)

</details>

**Takeaway / 小结。** The payoff matrix tells you which pairs the team wants. An information set tells you which choices a player can distinguish. A device, message or measurement changes the attainable distribution over those pairs. 收益矩阵说清“想要什么组合”；信息集说清“当事人能分清什么”；装置、通信与测量决定这些组合各有多大机会出现。[Next: How does a qubit change those probabilities? 下一篇：量子比特怎样改变概率？](quantum-101.md)

<a id="references"></a>

## References / 参考文献

- Nash, J. F. (1950). Equilibrium points in n-person games. *PNAS*, 36, 48–49. [DOI](https://doi.org/10.1073/pnas.36.1.48)
- Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press. [Book record](https://books.google.com/books?id=Ctl-AAAAMAAJ)
- Harsanyi, J. C. (1967). Games with incomplete information played by “Bayesian” players, I: The basic model. *Management Science*, 14, 159–182. [DOI](https://doi.org/10.1287/mnsc.14.3.159)
- Aumann, R. J. (1974). Subjectivity and correlation in randomized strategies. *Journal of Mathematical Economics*, 1, 67–96. [DOI](https://doi.org/10.1016/0304-4068%2874%2990037-8)
- Aumann, R. J. (1987). Correlated equilibrium as an expression of Bayesian rationality. *Econometrica*, 55, 1–18. [DOI](https://doi.org/10.2307/1911154)
- Cooper, R., DeJong, D. V., Forsythe, R., & Ross, T. W. (1992). Communication in coordination games. *Quarterly Journal of Economics*, 107, 739–771. [Publisher](https://academic.oup.com/qje/article-abstract/107/2/739/1838346)
- Royal Swedish Academy of Sciences (1994, 2005). Harsanyi, Nash and Selten shared the 1994 Nobel Prize in Economics for equilibrium analysis in noncooperative games. Aumann and Schelling shared the 2005 Nobel Prize in Economics for game-theoretic work on conflict and cooperation. 1994 年与 2005 年的奖项覆盖这些学者更广泛的贡献。[1994 Nobel Prize in Economics announcement](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [2005 scientific background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2005.pdf)
- Brunner, N., & Linden, N. (2013). Connection between Bell nonlocality and Bayesian game theory. *Nature Communications*, 4, 2057. [DOI](https://doi.org/10.1038/ncomms3057)
- Tucker, J., Strange, P., Mironowicz, P., & Quintanilla, J. (2024). Quantum-assisted rendezvous on graphs. *New Journal of Physics*, 26, 093038. [Full text, `3.1](https://arxiv.org/html/2405.14951v3#S3.SS1)
- Zhang, L. (2026). *Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark*. NeurIPS SaTQuML workshop. [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Exact protocol controls](../../results/robot_pilot_v1/protocol_bounds.csv)

Use the same team optimum to ask which pair prices beat both classical local handling and expert review. 两个常规备选都要胜过；固定复核费与专家正确率，就能解出有效粒价区间。 [Three conditional regions / 三个条件区域](adoption-theory.md#slices)
