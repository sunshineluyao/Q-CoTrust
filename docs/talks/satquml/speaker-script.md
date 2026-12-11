# Bilingual speaker script · 中英逐页讲稿

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University

Slides 1–22 form a nine-minute talk in one language. Slides 23–33 are for discussion. / 主讲为第 1–22 页，单语约九分钟。第 23–33 页供问答。

[Slides and films](README.md) · [Print the bilingual script](Q-CoTrust-SaTQuML-Speaker-Script.pdf) · [Four economics laureates](../../tutorials/econ-101.md#history) · [The distributed human–AI system](../../tutorials/ai-101.md#distributed-first)

<a id="slide-1"></a>

## 01 · Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

**0:00–0:24** · Economics of coordination / 经济学的协调问题

**English**  
Thomas Schelling, who later shared the economics prize, asked how two people could meet in New York without agreeing on a place. Each has to imagine where the other will look. That simple question takes us from human coordination to decisions shared by people and machines.

**中文**  
经济学家谢林后来与奥曼同获诺贝尔经济学奖。他问过：两个人都想在纽约见面，却没约地点，各自该往哪儿去？每个人都得猜对方会去哪儿找。今天，我们从这个人的问题讲起，最后看看人和机器共同决策时发生了什么。

*Pause after the question and let people choose a place. / 停一下，让听众先在心里选个地点。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf)

<details><summary>Further explanation / 教学展开</summary>

In 1960 Thomas Schelling asked how two people could meet in New York if they had never agreed on a place. A familiar landmark might bring them together because each expects the other to think of it. Schelling later shared the economics prize. His question starts this talk: what lets separate decision makers act together?

1960 年，经济学家托马斯·谢林问过一个问题：两个人都想在纽约见面，却没约地点，各自会往哪里去？一个熟悉的地标可能让他们相遇，因为每个人都猜对方也会想到那里。谢林后来获得了诺贝尔经济学奖。我们的起点正是这个问题：分别作决定的人，靠什么才能配合？

</details>

<a id="slide-2"></a>

## 02 · Four laureates on how we coordinate

**0:24–0:54** · Economics of coordination / 经济学的协调问题

**English**  
Game theory studies choices whose consequences depend on others. Nash asked whether either player would switch alone. Schelling asked which meeting place both would expect. Harsanyi modeled private information: how much should I bid if I know my value but not yours? Aumann asked why I would follow a recommendation. The left column dates the ideas, the third the prizes.

**中文**  
博弈论研究的是，一项选择的结果还取决于别人怎么选。纳什问：别人不变，我自己改选划算吗？谢林问：几个地点都行，我们会同时想到哪一个？哈萨尼把私人信息写进模型，例如拍卖时我知道自己的估值，却不知道你的。奥曼问：有人给我建议，我为什么愿意遵从？左列是著作年份，第三列才是获奖年份。

*Read each scholar with their decision problem. / 每介绍一个名字，就讲清他的问题。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [von Neumann & Morgenstern (1944), as discussed in Harsanyi’s prize lecture](https://www.nobelprize.org/uploads/2018/06/harsanyi-lecture.pdf) · [Nash (1950), equilibrium points](https://doi.org/10.1073/pnas.36.1.48) · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Harsanyi (1967), games with incomplete information](https://doi.org/10.1287/mnsc.14.3.159) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Harsanyi, Nash and Selten, 1994 economics prize](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf)

<details><summary>Further explanation / 教学展开</summary>

Game theory studies choices whose consequences depend on what others do. John Nash asked whether either person would change a choice alone. Thomas Schelling asked which stable meeting place they would both expect. John Harsanyi gave economists a way to model private information, as in an auction where I know my value but not yours. Robert Aumann asked when someone receiving a recommendation would follow it. The first column dates the ideas. The third dates the prizes.

博弈论研究的是，一项选择的结果还取决于别人怎么选。约翰·纳什问：别人不变，我自己改选划算吗？托马斯·谢林追问：如果几个地点都行，我们会同时想到哪一个？约翰·哈萨尼把私人信息写进模型，例如拍卖时我知道自己的估值，却不知道你的。罗伯特·奥曼问：有人给我建议，我为什么愿意遵从？左列是著作年份，第三列才是获奖年份。

</details>

<a id="slide-3"></a>

## 03 · If both people want to meet, why can they still miss?

**0:54–1:20** · Economics of coordination / 经济学的协调问题

**English**  
If both go East, each earns one. If I alone switch, I get zero. Both-East is a Nash equilibrium. So is both-West. A clock at East might make it Schelling’s focal point. A public coin can also select an entrance. A timely message can tell you something I just learned.

**中文**  
两人都去东门，各得一分。只有我改去西门，我就得零分。所以都去东门是一个纳什均衡，都去西门也是。一座大家熟悉的钟能使东门成为谢林说的焦点。事先约好看同一枚硬币也能选门。及时消息还能告诉你我刚刚才知道的事。

*Follow one diagonal cell and a unilateral move. / 指向一个对角格，再沿一人的单方改选移到零。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [Nash (1950), equilibrium points](https://doi.org/10.1073/pnas.36.1.48) · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [History of the coordination game, with sources and the meeting matrix](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/econ-101.md#history)

<details><summary>Further explanation / 教学展开</summary>

Try the East entrance. If both go East, each scores one. If I alone switch to West, I score zero. Both staying East is a Nash equilibrium. So is both going West. Schelling’s clock can select one of them. A public coin can also select a common entrance. A message does something else: I can use it to tell you what I just learned.

先选东门。两人都去东门，各得一分；若只有我改去西门，我就得零分。所以都去东门是一个纳什均衡，都去西门也是。谢林的时钟可以让双方想到同一扇门。两人事先约好看同一枚硬币，也能选中同一扇门。及时通信还多一种用途：我可以告诉你刚刚才知道的事。

</details>

<a id="slide-4"></a>

## 04 · Why can a team with one goal still fail?

**1:20–1:46** · Economics of teams / 团队决策

**English**  
Economists Jacob Marschak and Roy Radner asked what limits a team whose members want the same thing but hold different information. They choose local rules to maximize expected shared payoff. Herbert Simon, an economics and Turing laureate, studied organizational decisions under limited time and attention. Who should carry out each rule?

**中文**  
经济学家雅各布·马尔沙克和罗伊·拉德纳研究，成员目标一致却各自掌握不同信息时，团队还能做到多好。他们寻找的是共同预期收益最高的一组本地规则。赫伯特·西蒙既获经济学奖，也与艾伦·纽厄尔同获图灵奖。他研究时间与注意力有限时组织如何决策。那又该让谁去执行？

*Distinguish a shared objective from shared information. / 特别说明目标一致与信息共享是两回事。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [Marschak (1955), Elements for a Theory of Teams](https://doi.org/10.1287/mnsc.1.2.127) · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Newell and Simon, 1975 ACM Turing Award lecture](https://doi.org/10.1145/360018.360022) · [Simon (1978), decisions in organizations](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf)

<details><summary>Further explanation / 教学展开</summary>

Now suppose everyone already wants the same result. Economists Jacob Marschak and Roy Radner asked what limits a team when different members hold different information. The team can agree on local rules in advance and choose the rules with the best expected shared payoff. Herbert Simon, an economics and Turing laureate, also studied how organizations decide with limited time and attention. That makes who carries out a rule an economic choice.

现在假定大家的目标已经一致。经济学家雅各布·马尔沙克和罗伊·拉德纳研究，为什么信息分在不同成员手中时，一个团队仍会办错事。团队可以事前比较各种本地规则，选共同预期收益最高的一组。赫伯特·西蒙既获经济学奖，也与艾伦·纽厄尔同获图灵奖。他研究时间和注意力有限时组织如何决策。这就引出另一个经济选择：让谁去执行？

</details>

<a id="slide-5"></a>

## 05 · What is a distributed human–AI decision system?

**1:46–2:14** · Distributed human–AI decisions / 分布式人机决策

**English**  
In our distributed system, a human sees one local record and commits an action. An AI sees a different record and commits its own. Both actions count. A shared pair can change their coordination without sending the missing record. Two humans could use it too. Changing the executor matters when it changes reliability, delay or cost.

**中文**  
在我们的分布式系统里，一处的人看自己的记录并提交动作，另一处的 AI 根据另一份记录提交自己的动作。两个动作都算数。纠缠对可以改变动作配合的概率，对方的记录仍留在当地。两个人也能使用同样的装置。换成 AI 是否影响采用决定，要看执行可靠性、延迟或成本是否随之改变。

*Trace each lane before joining the actions. / 沿人和 AI 的两条线各走一遍，再看共同结果。*

[Distributed information and authority / 分布式信息与行动权](../../tutorials/ai-101.md#distributed-first)

Sources / 出处 · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fügener, Walzner & Gupta (2026), automation and augmentation](https://doi.org/10.1287/mnsc.2024.05684) · [Vaccaro, Almaatouq & Malone (2024), human–AI combinations](https://doi.org/10.1038/s41562-024-02024-1) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Definition and comparison of human–AI decision systems](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/ai-101.md#distributed-first)

<details><summary>Further explanation / 教学展开</summary>

In this study, distributed means that information and authority sit at more than one place. A person sees one observation and commits an action. An AI at another site sees another observation and commits its own. Both actions enter one outcome. A timely message can convey evidence. A previously shared entangled pair can change how actions line up without sending that evidence. Two humans could use the same devices. The question is whether changing the executor changes errors, timing or cost enough to change which resource pays.

在这项研究里，「分布式」有两层含义：信息分开，行动权也分开。一处的人只看到自己的信息并提交动作，另一处的 AI 根据另一份本地信息提交动作。两项动作共同决定一个结果。及时消息能传递证据；预先分好的纠缠对能改变两端动作的配合概率，对方的证据仍留在当地。两个人也可以使用同样的装置。换成 AI 是否值得研究，要看执行误差、时延或成本是否因此改变，足以让机构换一种协调方式。

</details>

<a id="slide-6"></a>

## 06 · Why can neither office settle this claim alone?

**2:14–2:38** · Application / 应用场景

**English**  
Now give the sites names. A customer disputes a duplicate charge. The merchant has the receipt, the payment platform the ledger. Neither can pool the records in time. An eligible case can go to an expert for a fee. What would help this customer most?

**中文**  
现在给两站起名字。一位顾客质疑自己被重复扣款。商户有收据，平台有账本。轮到各自提交动作时，还来不及核对两份记录。合资格的案件可以付费送审。什么安排最能帮这位顾客？

*Play the clip after mapping each site to its record. / 先把两站对应到两份记录，再播动画。*

[Econ 101](../../tutorials/econ-101.md#private-clues) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/opening.mp4)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Q-CoTrust workshop paper](https://openreview.net/forum?id=meGaGboi1G)

<details><summary>Further explanation / 教学展开</summary>

Now give the two sites names. A customer disputes a duplicate charge. The merchant holds the receipt. The payment platform holds the ledger. Neither can see both records before local actions are due. An eligible case can go to an expert for a fee. The simulation asks which arrangements help this customer under equal review rights and what each costs.

现在给刚才图中的两个站点起名字。一位顾客质疑自己被重复扣款。商户有收据，支付平台有账本。轮到各自提交动作时，还没有哪一方能查齐两份记录。合资格的案件可以付费送专家复核。模拟要问的是：在复核权相同的前提下，哪种安排能把这件事办好，代价是多少？

</details>

<a id="slide-7"></a>

## 07 · What do two desks decide about one claim?

**2:38–3:01** · Application / 应用场景

**English**  
Each office is a player. Its rule maps its local warning or clear record to an action. Our test rewards matching actions when both records are clear and different actions otherwise. Correct coordination earns two points, a mistake loses 2.10. These bits score a simulated task.

**中文**  
两站是玩家，每站的策略规定看到警报或查明无异常时该怎么做。教学任务规定：两份记录都无异常，动作应相同；其他情况应不同。配合正确得两分，错误扣 2.10 分。这两个动作是模拟里的计分编码。

*Read the payoff matrix for one warning. / 在收益矩阵读出只有一端有警报的结果。*

[Econ 101](../../tutorials/econ-101.md#private-clues) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/claim-round.mp4)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation / 教学展开</summary>

An office is a player. Its strategy says what to do for either local flag. One means it found a warning; zero means it checked its own record and found none. The two outputs should match when both records are clear and differ otherwise. This stylized scoring rule lets us measure coordination. A correct pair earns two points, a mistake loses 2.10.

一家办事点是一个玩家。策略是一套预案：自己查到警报怎么办，没查到怎么办。零代表查过而无警报，文件缺失是另一回事。两边都没警报时，动作要相同；至少一边有警报时，要不同。这是教学基准的协作评分规则。配合正确得 2 分，错误扣 2.10 分。

</details>

<a id="slide-8"></a>

## 08 · What can each office know when it chooses?

**3:01–3:25** · Application / 应用场景

**English**  
Follow one case. A sees a warning and B a clear record. The dotted line joins two points B cannot distinguish. It cannot see which action A chose, so its local rule must work at both points. Even with the same goal, information limits the team.

**中文**  
沿一案看：甲看到警报，乙的记录没有异常。虚线连着乙分不清的两个节点。它看不到甲刚选哪个动作，只能在两处使用同一条本地规则。目标一致，信息限制仍然存在。

*Trace the information set before choosing a leaf. / 先指信息集，再指叶子。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808)

<details><summary>Further explanation / 教学展开</summary>

Follow one case down this tree. A sees a warning, B sees a clear record. The dotted line joins what B cannot distinguish: whether A chose zero or one. B must use the same local rule at both nodes. The four endings show both actions. A rule that always gives opposite answers wins this case and loses when both records are clear.

沿树走一案。甲查到警报，乙的记录查过且正常。虚线把乙无法辨认的两个决策点连起来：乙不知道甲选了零还是一，所以两处必须用同一条本地规则。四个叶子各是一对动作。约好总选相反能赢今天这一案，两端都正常时却一定输。

</details>

<a id="slide-9"></a>

## 09 · What does measuring one qubit tell us?

**3:25–3:49** · Quantum physics / 量子物理

**English**  
A qubit gives one of two readings when measured in a chosen direction. The arrow shows how a prepared qubit responds to different directions. In the state shown, a vertical measurement gives zero or one with equal probability. What changes if two such systems are prepared together?

**中文**  
量子比特是一个双能级系统，选定方向测量会得到两种读数之一。球上的箭头表示这个态在不同方向上会怎样响应。图中沿竖直方向测量，零和一各占一半。把两个系统一起制备，会有什么不同？

*Show the arrow and the vertical measurement direction. / 区分状态箭头与测量方向。*

[Quantum 101](../../tutorials/quantum-101.md#qubit) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/qubit.mp4)

Sources / 出处 · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html)

<details><summary>Further explanation / 教学展开</summary>

Physicists offer a different kind of shared resource. Before putting two pieces together, take one qubit. It is a system with two possible readings when we ask a particular yes-or-no question. The arrow on the sphere records how this prepared state will respond to different measurement directions. For the state shown, measure along the usual vertical direction and zero and one are equally likely. A single such reading gives either office just one local bit. Why would having two help?

物理学提供了另一种可以事先分好的资源。先看一个量子比特：对这个两能级系统选一种测量方式，每次只会读到 0 或 1。球上的箭头描述同一个制备状态在不同测量方向上会怎样回答。按图示状态，沿竖直方向测，两种答案各一半。单看一次，手里就一个数。那为什么两个放在一起就有意思了？

</details>

<a id="slide-10"></a>

## 10 · How do two qubits become an entangled Bell pair?

**3:49–4:15** · Quantum physics / 量子物理

**English**  
John Bell showed how to test the limits of shared instructions. Alain Aspect, John Clauser and Anton Zeilinger shared the 2022 physics prize for experiments with entangled photons. Here two qubits are prepared together. Their readings agree in the same standard basis. The revealing test lets each site choose its measurement.

**中文**  
物理学家约翰·贝尔给出了检验经典共享指令极限的方法。阿兰·阿斯佩、约翰·克劳泽和安东·蔡林格因纠缠光子实验同获 2022 年物理学奖。这里两个量子比特一起制备，用同一标准基测量时读数相同。接下来让两站分别选测量方向，才能检验它的作用。

*Explain the preparation as a shared state and invite the coin comparison. / 先欢迎“共享硬币也行”的直觉。*

[Quantum 101](../../tutorials/quantum-101.md#pair) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/bell.mp4)

Sources / 出处 · [CERN on Bell and the 2022 physics prize](https://home.cern/news/news/knowledge-sharing/cern-congratulates-winners-2022-nobel-prize-physics) · [Aspect, Clauser and Zeilinger, 2022 physics prize](https://www.nobelprize.org/prizes/physics/2022/press-release/)

<details><summary>Further explanation / 教学展开</summary>

John Bell was a physicist who showed how to test whether shared instructions written in advance could explain distant measurements. The 2022 physics Nobel went to three experimental physicists, Alain Aspect, John Clauser and Anton Zeilinger, for work with entangled photons. Here we prepare two qubits together and give one to each office. Each local reading is unpredictable. Measure both in the same standard basis and they always agree. A shared coin could do that too. The revealing test is to let each office choose how to measure.

物理学家约翰·贝尔提出一个能实验检验的问题：两地的结果，能否只用出发前带好的指令解释？2022 年诺贝尔物理学奖授予做纠缠光子实验的阿兰·阿斯佩、约翰·克劳泽和安东·蔡林格。在我们的实验里，两个量子比特一起制备，甲乙各拿一半。沿同一标准方向测，每边自己没法预知结果，两边却总一致。事先共享一枚硬币也能做到这一步。要看区别，得让各站按自己的线索选测量方向。

</details>

<a id="slide-11"></a>

## 11 · Which endings does entanglement make more likely?

**4:15–4:42** · Quantum physics / 量子物理

**English**  
Each local flag sets a measurement direction. Look at the winning endings on the tree: zero–one and one–zero each occur about 42.68 percent of the time in this case. Each local reading is still fair. Entanglement changes the probabilities on the leaves. The same people choose from the same actions for the same rewards.

**中文**  
每站只用自己的警报选择测量方向。在这个案件里，零一和一零两个获胜结局各约占 42.68%。单看每站，读数仍然各有一半机会。纠缠改变了树上各终点的概率。参与方、可选动作和终点收益都与原来相同。

*Add the two winning leaves; cover one desk and ask what the other can learn. / 加两片获胜叶，再遮住一站读数。*

[Quantum 101](../../tutorials/quantum-101.md#games) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/measurement.mp4) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation / 教学展开</summary>

Back to the same claim. A’s warning picks one instrument setting. B’s clear file picks another. They make separate measurements. Read the four endings of our tree again. Zero-one and one-zero each occur about 42.68 percent of the time. Together the winning leaves now get 85.36 percent. A still sees a fair bit, whether B had a warning or not. Entanglement changes which pairs of answers can occur with which probabilities. The desks, their two buttons and the points printed on each leaf are the same.

回到那一案。甲根据警报选一个测量方向，乙根据没有警报选另一个方向，各自在本地读数。再看刚才那四片树叶：01 和 10 各占约 42.68%，加起来 85.36%。任看甲的一串读数，0 和 1 仍各半，读不出乙的警报。纠缠使两地可以采用一类新的联合策略，改变四种结果出现的概率。两个站点、各自可报的数、每片叶子上的得失，仍和刚才一样。

</details>

<a id="slide-12"></a>

## 12 · What can the offices coordinate without a call?

**4:42–5:07** · Economics and AI / 经济学与人机组织

**English**  
Consider all four equally likely pairs of private records. Every classical local plan misses at least one pair. Even a lottery over plans reaches at most 75 percent. With the Bell pair and these measurement settings, success reaches 85.36 percent on each type. Both offices still act separately.

**中文**  
四种本地记录组合等概率出现。任何一套经典本地规则都会错至少一种；事前把规则抽签混合，也最多成功 75%。使用贝尔对与图中这些测量方向，每种组合的成功率都达到 85.36%。两站依然分别行动。

*Point to the four record types. / 指出四种本地记录组合。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

Sources / 出处 · [Harsanyi's economics Nobel lecture, private information](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171)

<details><summary>Further explanation / 教学展开</summary>

What can the offices coordinate without a call? John Harsanyi, a 1994 economics laureate, called information known privately before acting a type. With four equally likely type pairs, every classical local plan misses at least one. Drawing a plan together in advance gives at most 75 percent. Each Bell measurement depends on its own flag and reaches 85.36 percent on every type. Both offices still act separately.

不打电话能配合到什么程度？1994 年诺贝尔经济学奖得主海萨尼把决策者行动前私下知道的信息建模为“类型”。四种记录组合等概率时，任何一对经典本地规则至少错一种，事前一起抽签也最多赢 75%。贝尔对让每端按自己的警报选测量方式，四种记录下都能赢 85.36%，行动仍在两地分别完成。

</details>

<a id="slide-13"></a>

## 13 · Who acts locally, and who can review the whole claim?

**5:07–5:28** · Economics and AI / 经济学与人机组织

**English**  
The benchmark separates the decision rule, the infrastructure that supplies a usable pair, and safeguards such as fallback and expert review. Both teams may choose local workers and refer under the same rules. This lets us price what the quantum option adds.

**中文**  
基准把决策规则、供应可用纠缠对的设施，以及备用路线和人工复核等保障分开。两队都能选择本地执行者，也有相同的送审资格。这样才能计算量子选项多创造了多少价值。

*Trace first a local branch, then a completed referral. / 先追本地办理，再追整案送审。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/ai.mp4) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668)

<details><summary>Further explanation / 教学展开</summary>

Now place that device inside an institution. A stands for the analytical rule, I for infrastructure that supplies a usable pair, and T for safeguards that certify it, switch to a fallback or send an eligible case to an expert. The local worker and the reviewing expert have different jobs. Both comparison teams can choose workers and refer under the same rules.

把装置放回机构。A 是决定联合行动概率的分析规则，I 是提供可用纠缠对的设备，T 负责认证、切换备用方案或把合资格的整案交给专家。局部行动的执行者与接手整案的专家承担不同工作。两种团队都可以选人或 AI，也有同等的送审资格。

</details>

<a id="slide-14"></a>

## 14 · Where does a pair strictly improve team value?

**5:28–5:51** · Team theory / 团队决策理论

**English**  
A pair has strict net value when at least one feasible plan using it beats every conventional alternative after costs. If review is available to one team, include it for the other. We can now hold two conditions fixed and solve for the third.

**中文**  
至少有一种可行的用对策略，在扣除成本后胜过每一个常规备选，才有严格量子净优势。一队能送审，另一队也要有同样的权利。现在每次固定两个条件，求第三个参数的优势范围。

*Point from the two local records to the three parameters. / 从两条本地记录带到三个可测参数。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Milgrom & Segal (2002), value envelopes](https://doi.org/10.1111/1468-0262.00296) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Picture the merchant checking a receipt and the platform checking a ledger. They can act locally before a message arrives or send an eligible claim to an expert. One pair-using plan must beat every conventional alternative. We will now keep two conditions fixed and solve for the third. The same claim will appear on three number lines.

商户拿着收据，平台拿着账本。来不及交换记录时，两边可以本地决定，也可以把合资格案件送给专家。至少有一套用对策略要胜过每一个常规备选。接下来每次固定两个条件，把同一个案件放在三条数轴上，看第三个参数在哪些范围内能产生净优势。

</details>

<a id="slide-15"></a>

## 15 · Which values of one parameter favor the pair?

**5:51–6:15** · Team theory / 团队决策理论

**English**  
Read one green range at a time. At review fee 0.50 and expert accuracy 96 percent, the pair price must be under about 0.06357. At pair price 0.055 and the same accuracy, review must cost over about 0.49143. Hold both prices: the expert threshold is about 96.209 percent.

**中文**  
每次读一条绿线。固定复核费 0.50、专家正确率 96%，粒价须低于约 0.06357。固定粒价 0.055 和同一正确率，复核费须高于约 0.49143。固定这两种价格，专家正确率的上界约为 96.209%。

*Read the two fixed conditions before each interval. / 每条数轴先读固定条件，再读严格优势区。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Milgrom & Segal (2002), value envelopes](https://doi.org/10.1111/1468-0262.00296) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Read the green part of each line. Keep review at 0.50 and expert success at 96 percent: a pair earns its price below about 0.06357. Keep pair price at 0.055 and expert success at 96 percent: review must cost more than about 0.49143. Hold both prices: the expert must succeed less than about 96.209 percent. The fourth line uses a different menu. Two policies with different review workloads can win at opposite ends.

看绿色的部分。固定复核费 0.50、专家正确率 96%，粒价低于约 0.06357 才有优势。固定粒价 0.055、专家正确率 96%，复核费高于约 0.49143 才有优势。固定这两种价格，专家正确率须低于约 96.209%。第四行换成有两种送审策略的例子：同样的粒价下，低费与高费可以各有一套策略胜出，中间交回经典路线。

</details>

<a id="slide-16"></a>

## 16 · When does a better expert change the decision?

**6:15–6:38** · Team theory / 团队决策理论

**English**  
Which success rate is this? Among referred high-risk cases the expert resolves 96 percent correctly. At these prices the local pair narrowly wins. Replace that expert with one who always succeeds and review wins. This is the quality an institution would need to measure.

**中文**  
这里说的是谁的成功率？分母是实际交给专家的高风险案件，专家能办对其中的 96%。按图上两种价格，本地用对略占优。如果专家每次都能办对，送审便胜出。这才是机构判断自己落在哪个区域需要测的正确率。

*Read across a row and compare the net points. / 沿同一行比较两条路线的净得分。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Suppose both prices are posted. The pair earns 1.3446 points per claim and already beats the local classical rule at 0.975. Against a 96-percent expert, it also beats review. Against a perfect expert it loses. The crossing is 96.209 percent to three decimals. The denominator here is the set of referred high-risk cases. It tells an institution precisely which accuracy to measure.

现在两种价格都已确定。用对每案得 1.3446 分，已经超过本地经典方案的 0.975 分。专家接案后有 96% 办对时，用对也超过送审；同一价格下若专家每次都能办对，送审便胜出。边界约是 96.209%。分母是实际交给专家的高风险案件，这才是机构判断自己落在哪个区域需要测的正确率。

</details>

<a id="slide-17"></a>

## 17 · Who gains, and how much expert work is saved?

**6:38–7:04** · Team theory / 团队决策理论

**English**  
In the ideal four-type case, the pair raises the success of the hardest type from 75 to 85.36 percent against a balanced classical lottery. To reach 90 percent accuracy with random referral, expert workload falls from about 71 to 44 percent. These are case types. Demographic fairness requires data about applicants.

**中文**  
在四类案件的理想模型里，对比均衡抽签的经典策略，用对把最难一类的正确率从 75% 提升到 85.36%。要达到九成正确率，若随机送审，所需复核量会从约 71% 降到 44%。这里按案件类型衡量；人口群体的公平还需要申请人层面的数据。

*Compare the worst-case level and the equality gap separately. / 分别比较最差组水平和组间差距。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<details><summary>Further explanation / 教学展开</summary>

Who benefits? In the four-type example we can protect the hardest type. Fairly mixing classical rules serves each type correctly 75 percent of the time; the ideal pair serves each at 85.36 percent. Both type gaps are zero. If the institution wants 90 percent correct and assigns review by lottery, the required expert workload drops from 71.43 to 43.63 percent. Demographic fairness needs applicant-level outcomes.

谁得到好处？四类记录中，经典队可以事前公平地抽取规则，让每类都办对 75%；理想纠缠对让每类都达到 85.36%。两种方案的类型差距都为零。如果规定九成案件办对，且合资格案件随机送审，所需专家处理比例从 71.43% 降到 43.63%。要判断不同人群是否公平，还要观察申请人的分组结果。

</details>

<a id="slide-18"></a>

## 18 · What happened across all 90 trained settings?

**7:04–7:28** · Study results / 模拟结果

**English**  
We trained teams across six pair prices, three review fees and five expert accuracies. Using intervals that cover all ninety comparisons together, nine favor the full system, twenty-four favor the matched classical system, and fifty-seven remain uncertain. All nine positive results occur at the two lowest pair prices.

**中文**  
我们交叉比较六档粒价、三档复核费与五档专家正确率。按覆盖九十组比较的同时区间，九组支持完整系统，二十四组支持同等保障的经典系统，五十七组仍不确定。九个正结果都在最低的两档粒价。

*Read a single color panel, then compare prices across panels. / 先读一个正确率面板，再比较不同面板。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [90 trained comparisons](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/trained_grid.csv) · [Three conditional theorems and validation](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/README.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md)

<details><summary>Further explanation / 教学展开</summary>

How much survives in the trained system? We tested all six pair prices, three review fees and five expert accuracies on three tasks and thirty paired seeds. Each number is the full system’s extra net points per thousand cases. Using intervals that cover all ninety comparisons together, nine settings favor the full system, twenty-four favor the classical team, and fifty-seven remain uncertain. All nine leads occur at the two lowest pair prices.

训练出来的系统兑现了多少？我们把六个粒价、三个复核费、五种专家正确率全部交叉，在相同的三个任务和三十组种子上比较。每个数是完整系统每千案多得的净分。按覆盖全部九十格的同时区间，九格完整系统领先，二十四格经典队领先，五十七格仍不确定。九个完整系统领先的格子全部位于两个最低粒价。

</details>

<a id="slide-19"></a>

## 19 · Why is the middle review price uncertain?

**7:28–7:51** · Study results / 模拟结果

**English**  
With free pairs and a 96-percent expert, the trained gain falls then rises as review gets dearer. Different referral policies can produce that shape in theory. In these data the direct comparison between the endpoints and the middle includes zero, so this dip remains uncertain.

**中文**  
固定粒价为零、专家正确率 96%，随着复核费上升，训练净差先降后升。理论上，不同送审策略能产生这个形状。这批数据中，两端平均与中间的直接比较跨零，这个低谷仍有不确定性。

*Compare a test of the dip with a test of one cell. / 区分低谷检验和单一格子的检验。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [90 trained comparisons](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/trained_grid.csv) · [Direct tests of the review-fee dip](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/review_shape.csv) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Hold the pair price at zero and the expert at 96 percent. Across the three review fees the trained gains first fall and then rise. A separate theory example has two strict bands because two policies refer different numbers of cases. Here the direct endpoint-versus-middle comparison includes zero, and no price-and-quality slice has both endpoints above the middle at simultaneous 95 percent coverage. The pattern remains uncertain in these data.

固定粒价为零，专家接案后正确率为 96%。三个复核费下，训练净差先降后升。理论构造中，两套送审量不同的策略能形成两个严格优势区。在这批训练数据里，两端平均与中间的直接比较跨零；按同时 95% 区间，未发现任何一个切面两端都明确高于中间。这是这组数据给出的不确定性。

</details>

<a id="slide-20"></a>

## 20 · A better joint plan can change whom it pays to hire

**7:51–8:12** · Study results / 模拟结果

**English**  
Why might staffing matter? A better joint plan can make a more reliable worker worth hiring. In this example the break-even price is 0.049 points per pair. Change the wages or error rates and the best staffing decision can change too.

**中文**  
为什么执行者重要？更好的联合方案可能使聘请更可靠的人变得合算。在这个算例里，粒价到每对 0.049 积分时打平。工资或执行误差改变，最合算的用人方案也可能改变。

*Compare the best staffing choice within each menu. / 每种资源下分别选最佳用工。*

[AI 101](../../tutorials/ai-101.md#staffing) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation / 教学展开</summary>

Why employ an AI at one desk? Either a person or software can operate the same reader. Their wages and execution errors can differ. In this staffing example a more reliable worker becomes worth hiring once the joint plan improves. The maximum worthwhile pair price is 0.049 points per case. Change reliability or wages and the team can choose differently.

为什么在一站用 AI？人和软件都能操作同一读数装置，但工资和执行出错率可能不同。在教学算例里，联合方案变好后，花钱聘用更可靠的执行者变得值得，两套用工方案在每案粒价 0.049 分时打平。可靠性和工资若不同，结论也会变。

</details>

<a id="slide-21"></a>

## 21 · Does a human–AI team gain more from a pair?

**8:12–8:35** · Field test and discussion / 现场检验与讨论

**English**  
A field test would compare two humans and a human–AI team, each with and without a ready pair. Give them the same cases and review rights. Record timing, errors, waiting and cost. A difference in gains then has an organizational explanation we can investigate.

**中文**  
现场检验可以比较两个人和一人一机，两种团队各自再比较有无纠缠对。给它们相同案件与复核权，记录耗时、错误、等待和开支。增益若有不同，才有依据追问是哪项组织条件造成的。

*Describe this as a proposed field comparison. / 明确说明这是待开展的现场比较。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation / 教学展开</summary>

How could a real institution tell? Keep case mix and review rights fixed. Compare two humans and a human–AI team, each with and without a ready pair. Record handoff time, failures to execute, who waits, who receives review and who bears a mistaken decision. Identical handoff and worker reliability produce the same gain for both teams. A measured difference would tell us where AI matters.

真实机构怎样检验？固定案件和复核权，把人人、两站人机这两种团队都各做有对与无对。记录交接时间、执行错误、谁等待、谁能送审、谁承担误判损失。如果交接和可靠性一样，两种团队的量子增益也一样。测到差异之后，才知道 AI 究竟改变了哪一环。

</details>

<a id="slide-22"></a>

## 22 · What would a quantum pair be worth to your team?

**8:35–9:00** · Field test and discussion / 现场检验与讨论

**English**  
Return to Schelling’s travelers. They needed a way to coordinate. Our offices also need to decide who acts and what coordination is worth buying. AI changes execution. Entanglement changes which joint outcomes are attainable. Ronald Coase, the 1991 economics laureate, leaves the institutional question: which arrangement earns its cost?

**中文**  
回到谢林的两位旅人。他们要解决怎样才能相遇；今天的机构还要决定派谁执行、为哪种协调方式付费。AI 改变执行，纠缠改变能达到的联合结果。借用 1991 年经济学奖得主罗纳德·科斯关心的制度问题：把成本算上，哪种安排真正合算？

*Finish on the person waiting for a correct decision. / 以等待正确决定的顾客收束。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Ronald Coase, 1991 economics prize](https://www.chicagobooth.edu/faculty/nobel-laureates/ronald-coase) · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare)

<details><summary>Further explanation / 教学展开</summary>

Return to the customer. Schelling taught us to ask which plan people can coordinate on; Aumann, whose advice they will follow. AI changes who can execute a decision and how quickly. Entanglement changes which joint outcomes separated desks can attain. Ronald Coase, the 1991 economics laureate, supplies our closing question: once we count the costs, which arrangement earns a place in this institution?

回到等答复的顾客。谢林问两个人能把行动协调到哪一套方案；奥曼问建议为何值得遵从。AI 改变谁能执行以及执行多快；纠缠改变两地分别行动时能达到哪些联合结果。1991 年诺贝尔经济学奖得主科斯留给我们的组织问题是：把所有成本算进去，哪种安排真正值得这家机构采用？

</details>

<a id="slide-23"></a>

## 23 · What advice could the two offices agree on in advance?

**Q&A** · Audience questions / 听众问答

**English**  
Return to Aumann’s question about advice. A signal drawn in advance can recommend different actions to the two offices. Each office still uses its own record. In the equal-type teaching game no mixture of local classical plans can beat three successes out of four. A correlated equilibrium adds an incentive check: each participant must want to follow its recommendation.

**中文**  
回到奥曼提出的问题。事先抽出的信号可以分别建议两站采取不同动作，每站仍只掌握自己的记录。在四类等概率的教学博弈里，把经典本地计划随机混合，成功率最高仍是四分之三。要再称为相关均衡，还必须检查每个收到建议的人是否愿意照做。

*Play the advance-plan clip and identify the information it uses. / 播放事前计划，指出它能用哪些信息。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/econ.mp4)

Sources / 出处 · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-24"></a>

## 24 · How do a human and an AI execute the same rule?

**Q&A** · Audience questions / 听众问答

**English**  
Here is a replay of the distributed system. One record stays with the merchant and one with the platform. Each site has authority over a local action. The benchmark can assign a person or software to either site. The replay shows one human and one AI executing the rule. The same separation and the same rights apply when two people execute it.

**中文**  
这是分布式系统在案件里的回放。商户和平台分别持有一份记录，也各自有权提交本地动作。基准允许每站选择人或软件执行。动画里一人一机执行规则；改为两个人时，信息分隔和复核权仍然相同。

*Replay once, naming the observation, executor and action at each site. / 回放时逐站指出信息、执行者与动作。*

[AI 101](../../tutorials/ai-101.md#human-ai) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/human-ai-claim.mp4)

Sources / 出处 · [Definition and comparison of human–AI decision systems](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/ai-101.md#distributed-first) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Fügener, Walzner & Gupta (2026), automation and augmentation](https://doi.org/10.1287/mnsc.2024.05684)

<a id="slide-25"></a>

## 25 · When does sending one bit beat using a pair?

**Q&A** · Audience questions / 听众问答

**English**  
What if we buy a phone line? A sends its own warning bit. When it arrives before the deadline, B can choose the right joint answer every time. When it is late, use the best advance plan. With four equally likely cases, timely arrival on about 41.42 percent of calls ties a ready ideal pair. With the repository’s actual simulated claim mix, the tie falls to 38.02 percent. Both calculations assume equal costs and arrival independent of the clues. That gives the institution a number it can measure directly.

**中文**  
如果把钱花在电话上呢？甲只传自己看到的那一位。赶得上，乙就能选出一定得分的答案；迟到，双方按事先的备用计划做。四类案一样常见时，约 41.42% 的电话及时，就能与备好的理想纠缠对打平。换用项目存档中的模拟案件分布，打平点降到 38.02%。两种计算都假设费用相等，及时与否独立于线索。机构可以直接去量这个及时率。

*If asked about 25%, it belongs to the three-room task on slide 27. / 25% 属于第 27 页的三房会合题。*

[Econ 101](../../tutorials/econ-101.md#message-deadlines) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Yao (1979), communication complexity](https://doi.org/10.1145/800135.804414) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-26"></a>

## 26 · What if the offices can send one bit in time?

**Q&A** · Audience questions / 听众问答

**English**  
Could we just agree to give different answers? Yes, that wins today, but loses when neither desk sees a warning. Across the four equally likely cases, the best advance plan wins 75 percent. Now try calling. Suppose a message between two people arrives on time four times out of five: the team wins 95 percent. If an automated desk commits early and only one call in five gets through in time, messaging wins 80 percent. The ready pair wins 85.36 percent for either team. Speed up the AI’s handoff and calling wins again.

**中文**  
事先约好永远报不同的数，今天确实能赢，却会输掉双方都没警报的案子。四种线索一样常见，最好的事前计划赢 75%。再试试电话。假设两人交接时五次有四次赶上，发消息就能赢 95%。如果软件提早提交，五次交接只有一次赶上，发消息只能赢 80%。备好的理想纠缠对给两队的成功率都是 85.36%。把软件接口加快，发消息又会赢回来。及时率是用来讲机制的假设。

*Keep the case fixed and compare the two handoff deadlines. / 请听众固定案件，只改交接是否赶得上。*

[AI 101](../../tutorials/ai-101.md#when-quantum-helps) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-27"></a>

## 27 · Why do the robots meet only 3/8 of the time?

**Q&A** · Audience questions / 听众问答

**English**  
For a second illustration, picture two people in rooms one and two of a triangle. Both must move. They meet only if both choose room three. Here the local measurement directions are sixty degrees apart. Equal readings occur three quarters of the time. Equal includes both zero-zero and one-one. Each has half the probability; only one-one takes both people to room three. That is three eighths for these starting rooms. Averaging over all nine starts gives seven twelfths. Always state what was averaged.

**中文**  
换个画面。两个人在三角形的 1 号房和 2 号房，都必须走一步。唯一能会合的去处是 3 号房。两根测量轴差六十度，读数相同的机会是四分之三。可“相同”包括 00 和 11，机会各半；00 是擦肩而过，只有 11 都走向 3 号房。所以这一对起点会合的概率是八分之三。把全部九种起点平均，才是十二分之七。讲概率，一定说清分母是谁。

*Point first to both matching readouts and then to the single meeting leaf. / 先看两个相同读数，再看唯一的会合叶子。*

[Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/triangle.mp4)

Sources / 出处 · [Tucker et al. (2024), quantum-assisted rendezvous on graphs](https://arxiv.org/abs/2405.14951)

<a id="slide-28"></a>

## 28 · Does the pair’s gain depend on the worker?

**Q&A** · Audience questions / 听众问答

**English**  
Here is the direct comparison that could disprove the idea that an AI always makes a pair more valuable. A human at the first desk carries out the intended bit correctly 95 percent of the time. With an equally reliable second human, using the pair adds 8.39 percentage points of success. Put an AI at the second desk: at 80 percent reliability the gain shrinks; at 95 it is identical; at 99 it grows. These are deliberately chosen teaching examples. Which number belongs to your workplace is an open measurement question.

**中文**  
这张表给出一个能推翻“有 AI，纠缠一定更有用”的检验。甲站的人有 95% 的机会把该做的动作做对，乙站若是同样可靠的人，使用纠缠对让团队正确率增加 8.39 个百分点。只换乙站：AI 若为 80%，增益就缩小；若也为 95%，就一样；若为 99%，就增大。这里的数都是我们设来讲机制的。哪一种像你的机构，要去测才知道。

*Compare each row with the human–human baseline; these are gross percentage points. / 对照人人基线，单位是正确率的百分点。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-29"></a>

## 29 · What does each field already know?

**Q&A** · Audience questions / 听众问答

**English**  
What is the frontier we inherit? Economists studying recommendations ask which information a mediator sees and why people listen. Quantum researchers already showed when distant correlations can improve games or team decisions. Organizational researchers have randomized who works with whom and who may use AI. We borrow those methods and ask one further question. Once the employer pays for the resource and gives both teams the same right to challenge a decision, when would it choose to adopt? Our simulated answers can be tested against real deadlines, costs and errors.

**中文**  
前人的成果把我们送到了哪一步？经济学研究中介能知道什么、别人为何听建议；量子与控制研究已经知道某些分布式博弈可以从纠缠获益；组织科学家做现场实验，随机安排谁与谁合作、谁能用 AI。我们借用这些成熟方法，再追问：当机构得付账、两队都能申请复核，在哪些条件下它还愿意采用量子资源？答案可以由现实里的到达时间、成本和执行差错来检验。

*Use the bibliography and the three notebooks for questions after the talk. / 提问时可从文献和三份实验复算。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-30"></a>

## 30 · What can I change in each open-source lab?

**Q&A** · Audience questions / 听众问答

**English**  
Where can you try it yourself? Start with a payoff table in Nashpy, or give one office more information in Gambit. Open the same decision tree in Game Theory Explorer and change what the second office can see. PennyLane lets you turn a measurement dial. Mesa lets you replace a worker under identical review rules. MuJoCo then moves two simulated robots according to an already recorded decision. Each tool answers a different question about that same decision.

**中文**  
想自己试，可以从熟悉的学科入手。用 Nashpy 改收益表，在 Gambit 给乙站一条新消息；在浏览器工具 Game Theory Explorer 打开博弈树，把乙本来分不清的节点拆开。用 PennyLane 转动测量方向，用 Mesa 在相同复核规则下换执行者。最后 MuJoCo 让两个模拟机器人把已经记录的动作演一遍。每种工具都在回答这件事的一个具体问题。

*Open the lab links and ask the audience to predict the result before changing a control. / 打开本页实验，先请听众猜，再调参数。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Nashpy, a Python library for two-player games](https://doi.org/10.21105/joss.00904) · [Gambit Project, finite games and PyGambit](https://www.gambit-project.org/) · [Game Theory Explorer browser editor and source](https://github.com/Martin-Antonov/GTE-ng) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668) · [MuJoCo physics engine, open source](https://github.com/google-deepmind/mujoco) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-31"></a>

## 31 · Which game-theoretic solution do we compute?

**Q&A** · Audience questions / 听众问答

**English**  
The solution is a team optimum for a common-payoff Bayesian game. Enumerating the 16 classical policies gives the team optimum. Nashpy checks whether unilateral deviations pay. A global optimizer is a Bayesian Nash equilibrium in the feasible strategy space; other equilibria can score less. Perfect Bayesian equilibrium would additionally specify beliefs and sequentially optimal actions. Aumann's correlated equilibrium tests whether each private recommendation is worth following; an entangled correlation alone does not establish that. With identical desk preferences the best score is Pareto efficient for the desks. Applicant fairness is a separate outcome.

**中文**  
我们的解是共同收益贝叶斯博弈的团队最优。枚举 16 格求最优，再用 Nashpy 单独检查偏离。若达到全局最优，允许的任何单边改动都无法获利，因此在给定策略空间内也是贝叶斯纳什均衡；只稳定却可能低效。完美贝叶斯均衡还要给出各信息集上的信念与序贯最优。奥曼的相关均衡则检验收到指令后愿不愿服从。纠缠读数本身不能证明这点。两站同收益时最优点对两站帕累托有效；申请人是否公平要看其结果。

*Use the same optimization question for each resource menu. / 有无粒子分别求同一个优化问题。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fudenberg & Tirole (1991), perfect Bayesian equilibrium](https://doi.org/10.1016/0022-0531(91)90155-W) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123)

<a id="slide-32"></a>

## 32 · What does the workload–accuracy frontier show?

**Q&A** · Audience questions / 听众问答

**English**  
Read a point on one curve as a promise to the applicant and a demand on the review office. At a fixed fraction reviewed, the higher curve answers more cases correctly. At a 90 percent accuracy target, move horizontally: an ideal ready pair reduces the required referral share by 27.79 percentage points. At full review the two meet. This frontier holds for a type-independent referral lottery. Prices enter net value separately.

**中文**  
曲线上的一个点既代表给申请人的服务水平，也代表专家办公室要接多少案。同一复核比例，曲线越高，办对越多；把目标定在 90%，横着读，两种方案所需复核率相差 27.79 个百分点。若全部送审，两条线在同一位专家的 96% 处相遇。这是随机分配复核的教学前沿，采购价另计入净收益。

*Fix workload to compare vertically, then fix accuracy to compare horizontally. / 定工作量竖着比，定准确率横着比。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<a id="slide-33"></a>

## 33 · Where is the strict quantum advantage region?

**Q&A** · Audience questions / 听众问答

**English**  
Each panel holds local pair success fixed. Each curve chooses one expert accuracy. The horizontal axis is the fee for expert review and the vertical axis is the price of one ready pair. Below the relevant curve the pair beats both local classical decisions and expert review. Once the curve levels off, the classical local plan is the strongest competitor. A practical test would measure both accuracy rates, deadline reliability and costs before locating one institution on this diagram.

**中文**  
每个面板固定本地用对成功率，每条曲线固定一种专家正确率。横轴是复核费，纵轴是粒价。曲线下面才同时胜过经典本地办理和专家复核。曲线变平，意味着最强备选已经换成本地经典方案。到了真实机构，需要先测两种成功率、是否赶得上时限和相关费用，再定位这家机构处在哪个区域。

*Trace the boundary and name the binding alternative. / 指着边界说明是哪条备选路线决定它。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Three conditional theorems and validation](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/README.md) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057)
