# Bilingual speaker script · 中英逐页讲稿

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University

Slides 1–22 form a nine-minute talk in one language. Slides 23–33 are for discussion. / 主讲为第 1–22 页，单语约九分钟。第 23–33 页供问答。

[Slides and films](README.md) · [Print the bilingual script](Q-CoTrust-SaTQuML-Speaker-Script.pdf) · [Four economics laureates](../../tutorials/econ-101.md#history) · [The distributed human–AI system](../../tutorials/ai-101.md#distributed-first)

<a id="slide-1"></a>

## 01 · Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

**0:00–0:22** · Economics of coordination / 经济学的协调问题

**English**  
Imagine you and a friend want to meet in New York. You cannot send a message and never chose a place. Where would you stand? Economist Thomas Schelling asked this in 1960. At Grand Central, a clock is useful because each traveler expects the other to notice it.

**中文**  
假设你和朋友都想在纽约见面，没约地点，现在又发不了消息。你会站在哪里等？经济学家谢林在 1960 年问过这个问题。中央车站的大钟之所以可能有用，是因为每个人都觉得对方也会想到它。

*Pause for a meeting place before mentioning the clock. / 先让听众自己选地点，再指向钟。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf) · [Schelling’s meeting puzzle, historical background](https://doi.org/10.1111/nejo.12220)

<details><summary>Further explanation / 教学展开</summary>

The Grand Central scene is an original illustration of Schelling’s focal-point question. His historical example concerned expectations across people, not a rule that requires everyone to meet at the clock.

这是为谢林的焦点问题创作的中央车站示意画。钟是可能引发共同预期的地点。换到另一座城市，听众可能选别处。

</details>

<a id="slide-2"></a>

## 02 · Four laureates on how we coordinate

**0:22–0:46** · Economics of coordination / 经济学的协调问题

**English**  
Four economists asked four different questions. Nash: would switching alone pay? Schelling: how might both choose the same meeting place? Harsanyi: what should I bid if your valuation is private? Aumann: if a mediator advises me to wait, would I follow? The first date is the work, the second the economics prize.

**中文**  
四个画面是四道题。纳什问：我独自改选划算吗？谢林问：我们会同时想到哪里？哈萨尼问：对手的估值保密，我该怎么出价？奥曼问：协调者让我等，我为什么愿意照办？每组第一个年份是代表作年份，第二个才是获奖年份。

*Point to the gate, clock, sealed bid and recommendation. / 依次指向入口、钟、密封报价和建议。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [von Neumann & Morgenstern (1944), as discussed in Harsanyi’s prize lecture](https://www.nobelprize.org/uploads/2018/06/harsanyi-lecture.pdf) · [Nash (1950), equilibrium points](https://doi.org/10.1073/pnas.36.1.48) · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Harsanyi (1967), games with incomplete information](https://doi.org/10.1287/mnsc.14.3.159) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Harsanyi, Nash and Selten, 1994 economics prize](https://www.nobelprize.org/prizes/economic-sciences/1994/summary/) · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/uploads/2018/06/popular-economicsciences2005.pdf)

<details><summary>Further explanation / 教学展开</summary>

Von Neumann and Morgenstern published their foundational book in 1944. Nash studied stability, Schelling equilibrium selection, Harsanyi incomplete information and Aumann the incentive to obey correlated recommendations. The four images illustrate the questions.

冯·诺依曼与摩根斯坦于 1944 年发表奠基著作。四幅图分别表示稳定性、焦点、私人信息与收到相关建议后的服从。

</details>

<a id="slide-3"></a>

## 03 · If both people want to meet, why can they still miss?

**0:46–1:08** · Economics of coordination / 经济学的协调问题

**English**  
Two travelers can choose East or West. When they meet, each earns one. If both go East, switching alone loses my point. Both-West is stable too. The clock gives East a reason to stand out. A shared coin could also pick a gate. A timely message can convey news.

**中文**  
两人各选东门或西门。走到一起，各得一分。我们都去东门时，我独自改选就丢一分；都去西门也稳定。东门的大钟给了双方共同想到它的理由。约好看同一枚硬币也能选门；及时消息还能传新情况。

*Trace the two paths to East, then compare the two diagonal cells. / 先沿两条路线到东门，再看矩阵的两格对角线。 East = 0  ·  West = 1  ·  A chooses a, B chooses b / 东门记 0，西门记 1。甲选 a，乙选 b。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [Nash (1950), equilibrium points](https://doi.org/10.1073/pnas.36.1.48) · [Schelling (1960), The Strategy of Conflict](https://books.google.com/books/about/The_Strategy_of_Conflict.html?id=bHAkAQAAIAAJ) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [History of the coordination game, with sources and the meeting matrix](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/econ-101.md#history)

<details><summary>Further explanation / 教学展开</summary>

A is the row player and B the column player. A’s payoff is listed first. Both pure matching profiles are Nash equilibria. An advance convention can select either gate; it cannot report a newly discovered closure unless there is a timely message.

甲选行、乙选列，每格第一个数是甲的收益。两种会合选择都是纯策略纳什均衡。事前约定能选门；若临时发现某门关闭，就要有及时消息才能转告。

</details>

<a id="slide-4"></a>

## 04 · Why can a team with one goal still fail?

**1:08–1:34** · Economics of teams / 团队决策

**English**  
Stay in the station. A dispatcher sees train times and sets departure. An attendant sees the crowd and controls the gate. Both want orderly boarding. Marschak and Radner asked which local rules maximize a team's expected payoff. Simon asked how organizations assign decisions when time and attention are scarce. Who acts at the second site?

**中文**  
仍在车站。调度员看到列车时刻，决定发车；站台员看到人群，控制闸门。两人都想让乘客有序上车。马尔沙克和拉德纳问，哪两条本地规则使团队预期收益最高？西蒙问，时间和注意力有限，组织该怎样分配决策？如果第二个岗位交给 AI 呢？

*Point to the timetable and the queue, then introduce the executor. / 指向时刻表与候车人群，再引出执行者。 From meeting to two jobs at the station / 从约在同门，到车站两种分工。*

[How economic coordination developed / 协调博弈史](../../tutorials/econ-101.md#history)

Sources / 出处 · [Marschak (1955), Elements for a Theory of Teams](https://doi.org/10.1287/mnsc.1.2.127) · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Newell and Simon, 1975 ACM Turing Award lecture](https://doi.org/10.1145/360018.360022) · [Simon (1978), decisions in organizations](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf)

<details><summary>Further explanation / 教学展开</summary>

The station is a teaching illustration of decentralized team decisions. Marschak and Radner formalized common payoffs with different information. Simon shared the 1975 Turing Award with Allen Newell and won the 1978 economics prize.

车站是解释分散决策的教学例子。马尔沙克和拉德纳用数学刻画成员的信息分开、收益共同。西蒙与纽厄尔同获 1975 年图灵奖，并获 1978 年经济学奖。

</details>

<a id="slide-5"></a>

## 05 · What is a distributed human–AI decision system?

**1:34–1:59** · Distributed human–AI decisions / 分布式人机决策

**English**  
Watch the two desks. At A, a person reads x and submits a. At B, a humanoid stands in for an AI that reads y and submits b. Both act before their records can be pooled. Now keep the people, positions and deadline in mind. A customer says, “I was charged twice.” Who can check what?

**中文**  
看这两个位置。甲站的人读取 x，提交 a；乙站的人形机器人演示 AI 如何读取 y，提交 b。两边必须先行动，之后才来得及核对记录。请记住这两个位置和同一个截止时间。现在一位顾客说：“我被扣了两次款。”哪一边能查到什么？

*Let the G1 extend its arm. Advance when both desks return to the shared still. / 让机器人完成伸手动作，在两站回到衔接画面时翻页。 Two local choices still determine one outcome / 像两人各选一道门，两站各作一个本地选择。*

[Distributed information and authority / 分布式信息与行动权](../../tutorials/ai-101.md#distributed-first) · [Humanoid animation](../../../media/tutorials/humanoid-handoff.mp4)

Sources / 出处 · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fügener, Walzner & Gupta (2026), automation and augmentation](https://doi.org/10.1287/mnsc.2024.05684) · [Vaccaro, Almaatouq & Malone (2024), human–AI combinations](https://doi.org/10.1038/s41562-024-02024-1) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Definition and comparison of human–AI decision systems](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/ai-101.md#distributed-first) · [Unitree G1 model, MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/98a70c569c4c1b6da467a20012f766ee1f8dc521/unitree_g1)

<details><summary>Further explanation / 教学展开</summary>

The Unitree G1 is a scripted, kinematic stand-in for a local executor, rendered with MuJoCo. The benchmark can also use software alone or a second human. A physical robot is optional. Shared entanglement may change how the two actions line up although neither desk receives the other’s current evidence. The matched two-human comparison holds information, timing and review rights fixed.

Unitree G1 使用 MuJoCo 做预设关节运动，只把执行动作呈现给观众。岗位也可由纯软件或另一位人类执行。纠缠可能改变两站动作之间的关联，本地仍收不到对方的当前记录。和双人团队比较时，两边的信息、时限、复核权应当一致。

</details>

<a id="slide-6"></a>

## 06 · Can the platform just combine the two warnings?

**1:59–2:26** · Application / 应用场景

**English**  
At the station a message can name a gate. Here it can carry a warning. A customer disputes a charge. The platform asks: does either record warn? It already has its ledger. The merchant need only send the receipt’s warning bit. With truthful, timely delivery, OR gets all four cases right. A pair cannot improve on that.

**中文**  
在车站，一条消息可以约定东门。在这里，一条消息可以报告收据上有没有警示。顾客质疑一笔扣款：收据和账本中，有没有任何一份发出警示？平台已经有账本，只需商户及时、如实发来收据的那一位。按“或”汇总，四种都答对，量子对无法再提高这个正确率。

*Trace the single merchant bit to the platform. Pause at four out of four. / 沿箭头追踪商户的一位信息，在“四种全对”处停一下。 A timely message can carry a new fact / 车站可以传消息约门，平台则可以传一位警示。*

[Direct OR and fixed XOR / 两种读码规则](../../tutorials/one-claim.md#decode) · [Test the receivers in the Colab notebook](../../tutorials/notebooks/econ-101.ipynb) · [Play the scene](../../../media/tutorials/opening.mp4)

Sources / 出处 · [Timely raw-OR control and executable comparison](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md#decode) · [Q-CoTrust ClaimVerify target and input model](https://github.com/sunshineluyao/Q-CoTrust/blob/main/src/qcotrust/adapters.py) · [Q-CoTrust working paper and benchmark](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/working-paper/README.md) · [Unitree G1 model, MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/98a70c569c4c1b6da467a20012f766ee1f8dc521/unitree_g1)

<details><summary>Further explanation / 教学展开</summary>

Let x and y denote the local warning flags. The operational question in this illustration is t = x OR y. Set the transmitted actions to a = x and b = y and let an authorized common receiver compute a OR b by the deadline. The four flags 00, 01, 10, 11 give 0, 1, 1, 1. This also works when B is the common receiver because B already has y. The success rate for reproducing the OR of the observed flags is 1 under any input distribution with faithful delivery. This is not a claim about the accuracy of fraud detection or the customer’s ultimate legal entitlement. No-upload rules for whole documents alone do not rule out sending one authorized bit. The study would need to establish deadlines, permissions and interface constraints in a particular institution before drawing an adoption conclusion.

x、y 是两站从各自记录中提取的一位警示。令 a=x、b=y，让有授权的接收端在截止前对报告取 OR。四种原始标记 00、01、10、11 的正确答案分别是 0、1、1、1。若平台就是乙站，只需甲把 x 这一位送过去。只要如实、无误、及时上报，无论四种案情各有多常出现，复现“至少一处有警示”的正确率都是 100%。这里评价的是标记汇总，不能据此推断欺诈识别率或真实退款准确率。即使原始单据不能共享，仍应先核实能不能发送一位警示、谁有权汇总，以及能否赶上截止时间。

</details>

<a id="slide-7"></a>

## 07 · Why do different buttons sometimes win?

**2:26–3:03** · Application / 应用场景

**English**  
At the station, matching gates means we meet. Here the team earns points for a correct warning. Our benchmark assigns a code: different buttons say “warning”; matching buttons say “no warning.” If both records warn and both desks press one, the code misses the warning. If neither record warns, matching earns the reward. A real reason to compare for difference is arbitration. One breast-screening study reviewed disagreements between a person and AI at one center; another center reviewed any recall recommendation.

**中文**  
车站里，选同一道门就能会合。核查案里，共同得分看警示报得对不对。实验约定：两站按不同的键表示“有警示”，按相同的键表示“无警示”。两份记录都有警示却都按 1，就会漏报。如果两份都没警示，这时按相同的键才得分。真实机构何时要比较差异？一项乳腺筛查研究里，一家中心在人和 AI 对同侧乳房的召回意见不同时复核，另一家只要有人建议召回就复核。

*Change the receiver first, then compare the centers’ reasons for arbitration. / 先改变接收端的规则，再比较两家中心为什么复核。 Same gate at the station  ·  correct report here / 车站要选同门，核查要报对警示。*

[Direct OR and fixed XOR / 两种读码规则](../../tutorials/one-claim.md#decode) · [Test the receivers in the Colab notebook](../../tutorials/notebooks/econ-101.ipynb) · [Play the scene](../../../media/tutorials/claim-round.mp4)

Sources / 出处 · [Timely raw-OR control and executable comparison](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md#decode) · [Warren et al. (2026), two arbitration rules, Nature Cancer](https://doi.org/10.1038/s43018-026-01128-z) · [John Watrous, CHSH game, IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game) · [Q-CoTrust ClaimVerify target and input model](https://github.com/sunshineluyao/Q-CoTrust/blob/main/src/qcotrust/adapters.py)

<details><summary>Further explanation / 教学展开</summary>

A and B are desks. The lower-case x and y are what they see. The lower-case a and b are the two actions they choose. Write East as 0 and West as 1 on slide 3. A team meets when a XOR b = 0. ClaimVerify instead sets the required relation from the two observed records: a XOR b = x OR y. The platform can miss a warning, or raise a false warning when neither record warns. “No warning” says only that the records show no flag. The +2 and −2.10 examples are shared scoring points, before resource fees, not business profit. The experiment asks whether separated sites can output a and b such that their parity a XOR b equals the target x OR y. This is an imposed decision interface. It does not follow from the one-bit budget, from the presence of AI, or from the privacy of full records. Each site can use any local rule of its own flag and any shared classical randomness. Across the four types, every deterministic local rule pair has even parity over its four predicted answers, while the target sequence 0,1,1,1 has odd parity. At least one type is missed; truthful reporting already wins three. Shared lotteries cannot improve that 75% uniform ceiling. With no timely communication, perfect execution, no review and an ideal Bell pair, the optimum is (1 + 1/√2)/2. This is a conditional gain of 10.36 percentage points over the fixed-interface classical strategies. If the platform can pool the raw bits and apply OR at decision time, classical accuracy already reaches 100%. The numerical comparison is gross accuracy before fees. In Warren et al. (Nature Cancer, 2026), the retrospective human–AI arm paired the historical first reader with an AI reader. Center 1 arbitrated if the recall recommendations differed for either breast. Center 2 arbitrated if either reader recommended recall. The first is XOR on binary recommendations for each breast, followed by OR across breasts; the second is an any-recall rule. Both use a classical comparison, and patient care was unaffected by this reader study. Detecting a difference between two judgments is a different target from detecting any warning across merchant and ledger. Field adoption requires evidence for the actual decision rule, the deadline and the cheapest timely classical comparator.

甲、乙是站点。小写 x、y 是各自看到什么；小写 a、b 是各自提交的动作。第 3 页把东门记 0、西门记 1，会合条件就是 a XOR b=0。支付实验只把右侧换成 x OR y。输出与标准答案不一致，可能是漏报，也可能是两站都没看到警示却误报。“无警示”只说明这两份记录都没有警示标志。例中的 +2 和 −2.10 是双方共享的毛分。研究要求两个隔离站点提交动作 a、b，让 a XOR b 等于证据的正确答案 x OR y。固定异或是研究者给实验加上的决策接口；每站只能提交一位、有 AI 在场或原始单据不能共享，都推不出必须用异或。经典站点可任意编码自己的标记，也可预先共享随机数。把四种输入上的预测答案再取一次异或，每条本地指令都出现两次，所以总为 0；而四个标准答案 0、1、1、1 再取异或为 1。两者不可能处处相等，至少错一类。如实上报已答对三类，事前随机混合也超过不了等概率下的 75%。在两站无法及时传话、理想执行、没有复核、共用理想贝尔对的条件下，最优正确率为 (1+1/√2)/2，领先同接口经典方案 10.36 个百分点。若允许按时汇总原始标记并取 OR，经典方法已达 100%。这些都是扣费前的正确率。Warren 等人在 2026 年的回顾性研究中，把历史上第一位读片者的意见与 AI 的召回意见配对。一号中心若任一侧乳房的两份意见不同就送仲裁，相当于每侧先做 XOR，再跨左右两侧取 OR；二号中心只要有任一读片者建议召回便仲裁。这是普通计算机可以做的意见比较。研究没有改变患者照护，也没有检验量子效果。仲裁意见分歧和判断收据或账本是否有警示是两个不同的决策目标。

</details>

<a id="slide-8"></a>

## 08 · What can each office know when it chooses?

**3:03–3:24** · Application / 应用场景

**English**  
Follow one case. A sees a warning and B a clear record. The dotted line joins two points B cannot distinguish. It cannot see which action A chose, so its local rule must work at both points. Even with the same goal, information limits the team.

**中文**  
沿一案看：甲看到警报，乙的记录没有异常。虚线连着乙分不清的两个节点。它看不到甲刚选哪个动作，只能在两处使用同一条本地规则。目标一致，信息限制仍然存在。

*Trace the information set before choosing a leaf. / 先指信息集，再指叶子。 Read the four leaves like four gate choices / 像读东门、西门的四个格子一样读树的四个终点。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808)

<details><summary>Further explanation / 教学展开</summary>

Follow one case down this tree. A sees a warning, B sees a clear record. The dotted line joins what B cannot distinguish: whether A chose zero or one. B must use the same local rule at both nodes. The four endings show both actions. A rule that always gives opposite answers wins this case and loses when both records are clear.

沿树走一案。甲查到警报，乙的记录查过且正常。虚线把乙无法辨认的两个决策点连起来：乙不知道甲选了零还是一，所以两处必须用同一条本地规则。四个叶子各是一对动作。约好总选相反能赢今天这一案，两端都正常时却一定输。

</details>

<a id="slide-9"></a>

## 09 · What does measuring one qubit tell us?

**3:24–3:45** · Quantum physics / 量子物理

**English**  
A qubit gives one of two readings when measured in a chosen direction. The arrow shows how a prepared qubit responds to different directions. In the state shown, a vertical measurement gives zero or one with equal probability. What changes if two such systems are prepared together?

**中文**  
量子比特是一个双能级系统，选定方向测量会得到两种读数之一。球上的箭头表示这个态在不同方向上会怎样响应。图中沿竖直方向测量，零和一各占一半。把两个系统一起制备，会有什么不同？

*Show the arrow and the vertical measurement direction. / 区分状态箭头与测量方向。 A measurement can supply one local choice / 在车站，硬币能帮人选门。在这里，一次测量给本站一位读数。*

[Quantum 101](../../tutorials/quantum-101.md#qubit) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/qubit.mp4)

Sources / 出处 · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html)

<details><summary>Further explanation / 教学展开</summary>

Physicists offer a different kind of shared resource. Before putting two pieces together, take one qubit. It is a system with two possible readings when we ask a particular yes-or-no question. The arrow on the sphere records how this prepared state will respond to different measurement directions. For the state shown, measure along the usual vertical direction and zero and one are equally likely. A single such reading gives either office just one local bit. Why would having two help?

物理学提供了另一种可以事先分好的资源。先看一个量子比特：对这个两能级系统选一种测量方式，每次只会读到 0 或 1。球上的箭头描述同一个制备状态在不同测量方向上会怎样回答。按图示状态，沿竖直方向测，两种答案各一半。单看一次，手里就一个数。那为什么两个放在一起就有意思了？

</details>

<a id="slide-10"></a>

## 10 · What do two desks read from one Bell pair?

**3:45–4:16** · Quantum physics / 量子物理

**English**  
Imagine reading two slips side by side. Zero–one would mean the left desk read zero and the right desk read one. With this Bell pair and the same standard setting, that outcome never appears. About half the pairs give zero–zero and half give one–one. A shared coin could also send both travelers to the same gate. Bell’s test asks what joint results are possible across several settings.

**中文**  
把两张记录并排读。左零右一，就记作 01。把这一对按同一种标准设置测量，就不会看到 01：约一半两边都是零，另一半两边都是一。单看一边，下次是零还是一猜不到。第 3 页的一枚共享硬币也能让两人选同一道门。贝尔检验进一步问：让两边各选测量设置，还能产生怎样的联合结果？

*Point to the left-hand digit and then the right. / 先指左站，再指右站。 A shared coin can already select the same gate / 事前共享一枚硬币已经能让两人选同一道门。*

[Read the two digits and count 100 trials / 两位读数与一百次试验](../../tutorials/quantum-101.md#hundred) · [PennyLane Colab](../../tutorials/notebooks/quantum-101.ipynb)

Sources / 出处 · [Quantum 101, paired readings and repeat-trial lab](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/quantum-101.md#hundred) · [CERN on Bell and the 2022 physics prize](https://home.cern/news/news/knowledge-sharing/cern-congratulates-winners-2022-nobel-prize-physics) · [Aspect, Clauser and Zeilinger, 2022 physics prize](https://www.nobelprize.org/prizes/physics/2022/press-release/)

<details><summary>Further explanation / 教学展开</summary>

John Bell was the physicist who showed how correlations across several settings test local shared-instruction models. Alain Aspect, John Clauser and Anton Zeilinger shared the 2022 Nobel Prize in Physics for experiments with entangled photons. The prepared state is Φ⁺ = (|00⟩ + |11⟩)/√2. In |01⟩ the first digit describes the left qubit and the second the right. The square of each nonzero amplitude 1/√2 is 1/2. Preparing a fresh pair for each measurement gives these probabilities across trials. One can prepare the state by applying H to the first qubit and a controlled flip to the second. The joint state cannot be factored into two single-qubit pure states. A shared coin reproduces the one-setting observation; the four-setting Bell comparison is the test.

物理学家约翰·贝尔给出了用多组设置检验本地共享指令的方法。阿兰·阿斯佩、约翰·克劳泽和安东·蔡林格因纠缠光子实验获 2022 年诺贝尔物理学奖。制备态写作 Φ⁺=(|00⟩+|11⟩)/√2。第一位是左量子比特，第二位是右量子比特；两个非零概率幅都是 1/√2，平方各为 1/2。每次拿全新的一对测量。对第一位用 H 门，再由第一位控制第二位翻转，就能制备它。整个纯态不能拆成左右各自一个纯态的乘积。只测同一方向还不能区分它和事前共享随机数。

</details>

<a id="slide-11"></a>

## 11 · What happens in 100 repeats of one warning case?

**4:16–4:48** · Quantum physics / 量子物理

**English**  
Keep the receipt warning and the ledger quiet. In the fixed code, different readings correctly say “warning.” If we repeat this one case with fresh pairs, about 85 in 100 give different readings and report correctly. About 15 give matching readings and miss the warning. These are expected counts. An actual batch can vary. The two desks still have the same choices and earn the same rewards as before.

**中文**  
沿用第 8 页那一案：收据有警示，平台账本没有。按这套固定编码，两站读数不同才会正确报出“有警示”。保持案情不变，每次用一对新的量子比特，重复一百次，平均约八十五次读数不同、报对，约十五次读数相同、漏报。这是一百次的期望次数，实际跑一批会波动。两站能选的动作及其得分仍和第 8 页相同。

*Count the filled circles; then point to the outlined misses. / 指向实心圆和空心方块，两类合起来一百次。 Match or differ  ·  which pair wins here? / 车站中同门获胜。这案按固定异或读码，动作不同才报对警示。*

[Read the two digits and count 100 trials / 两位读数与一百次试验](../../tutorials/quantum-101.md#hundred) · [PennyLane Colab](../../tutorials/notebooks/quantum-101.ipynb)

Sources / 出处 · [Quantum 101, paired readings and repeat-trial lab](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/quantum-101.md#hundred) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [John Watrous, CHSH game, IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game)

<details><summary>Further explanation / 教学展开</summary>

A local flag chooses a measurement setting; a button action is its local measurement result. For this receipt-only warning the left axis is 90° and the right axis −45°, measured as Bloch-axis directions in the same real plane. Their separation θ is 135°. For Φ⁺, P(match)=(1+cos θ)/2 and P(differ)=(1−cos θ)/2. Here P(differ)=(1+1/√2)/2≈0.853553. Two equally likely ways to differ, 01 and 10, each occur with probability 0.426777. The matching pairs 00 and 11 each occur with probability 0.073223. About 85 and 15 per 100 are rounded expectations. The demonstration is conditional on one input type. One classical plan could always win this known type; the 75% classical ceiling is across all four equally likely types under a single fixed pair of local rules. A timely authorized OR receiver is 100% accurate on this target. Each separate reading remains fair at every setting.

这个输入下，左站的测量轴为 90°，右站为 −45°，指同一实平面里的布洛赫轴。夹角 θ=135°。对 Φ⁺，相同概率为 (1+cos θ)/2，不同概率为 (1−cos θ)/2。这案需要不同，得到 (1+1/√2)/2≈85.3553%。01、10 两种不同的读数各占约 42.68%；00、11 两种相同的读数各占约 7.32%。图中约 85 次和 15 次是取整后的期望。只要事先知道要考的就是这一种案情，经典规则也能对这类案全赢。75% 是在四种输入等概率、始终使用同一套本地规则且不能及时传话时的经典上限。若平台可直接按时汇总原标记并取或，则为 100%。

</details>

<a id="slide-12"></a>

## 12 · What can the offices coordinate without a call?

**4:48–5:10** · Economics and AI / 经济学与人机组织

**English**  
Consider all four equally likely pairs of private records. Every classical local plan misses at least one pair. Even a lottery over plans reaches at most 75 percent. With the Bell pair and these measurement settings, success reaches 85.36 percent on each type. Both offices still act separately.

**中文**  
四种本地记录组合等概率出现。任何一套经典本地规则都会错至少一种；事前把规则抽签混合，也最多成功 75%。使用贝尔对与图中这些测量方向，每种组合的成功率都达到 85.36%。两站依然分别行动。

*Point to the four record types. / 指出四种本地记录组合。 From one gate rule to four warning cases / 车站始终奖励同门。这里有四种输入，须用同一套本地策略。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

Sources / 出处 · [Harsanyi's economics Nobel lecture, private information](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171)

<details><summary>Further explanation / 教学展开</summary>

What can the offices coordinate without a call? John Harsanyi, a 1994 economics laureate, called information known privately before acting a type. With four equally likely type pairs, every classical local plan misses at least one. Drawing a plan together in advance gives at most 75 percent. Each Bell measurement depends on its own flag and reaches 85.36 percent on every type. Both offices still act separately.

不打电话能配合到什么程度？1994 年诺贝尔经济学奖得主海萨尼把决策者行动前私下知道的信息建模为“类型”。四种记录组合等概率时，任何一对经典本地规则至少错一种，事前一起抽签也最多赢 75%。贝尔对让每端按自己的警报选测量方式，四种记录下都能赢 85.36%，行动仍在两地分别完成。

</details>

<a id="slide-13"></a>

## 13 · How do the two desks choose, act and request review?

**5:10–5:41** · Economics and AI / 经济学与人机组织

**English**  
Return to the two travelers choosing a gate. Who gives them a rule, who supplies the resource, and who can ask for help? Follow the original poster from left to right. The desks hold private records. The analytical role chooses the coordination policy, infrastructure supplies a pair, and trust controls can decline it or refer an eligible case. A human or an AI can execute the local choice.

**中文**  
回到各选一门的两人。谁定配合规则，谁提供所需资源，遇到难题谁能求助？从左到右读原海报的图 1：两站各持私人记录；分析角色制定策略，基础设施提供纠缠对，监督角色判断是否采用、回退或把符合条件的案件送专家。具体执行本地选择的可以是人，也可以是 AI。

*Trace private evidence → institutional roles → final route. / 指原图的三栏，从私人记录读到最终路径。 Who supplies the rule that coordinates the desks? / 车站的钟给双方共同参照。这里把制定策略、供应资源和监督送审分工。*

[Original poster, Figure 1 / 原海报图 1](https://github.com/sunshineluyao/Q-CoTrust/blob/main/figures_camera_ready/poster/Q-CoTrust-NeurIPS-2026-Poster.pdf) · [AI 101](../../tutorials/ai-101.md)

Sources / 出处 · [Zhang, original NeurIPS 2026 poster, Figure 1](https://github.com/sunshineluyao/Q-CoTrust/blob/main/figures_camera_ready/poster/Q-CoTrust-NeurIPS-2026-Poster.pdf) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668)

<details><summary>Further explanation / 教学展开</summary>

Figure 1 is reproduced directly from the Q-CoTrust NeurIPS 2026 poster. Capital A in this figure means the analytical institutional role, I means infrastructure and T means trust controls. The site names A and B label the two desks elsewhere. The lower-case a and b always denote local choices. When comparing resources, both teams retain the same feasible classical choices, fallback and review rights.

图 1 直接截自本项目 NeurIPS 2026 原海报。图中的大写 A 表示分析机制，I 是基础设施，T 是监督机制。其余页把两站称为甲（A）和乙（B）；小写 a、b 始终指各自的动作。比较资源时，两组面对相同的经典备选、回退与复核权。

</details>

<a id="slide-14"></a>

## 14 · Where does a pair strictly improve team value?

**5:41–6:10** · Team theory / 团队决策理论

**English**  
The station pays for meeting at the same gate. To price a resource here, first find how often the required relation holds. A pair is worth buying only when one plan using it has a higher expected net score than every conventional plan. The table puts each step next to its formula. If a timely message is feasible, it belongs among the alternatives.

**中文**  
车站为同门会合给分。现在要问一种资源值多少钱，先看它多常实现本案所需的配合，再看扣费后的团队得分。至少有一个真的用对的方案，净分严格超过所有可行经典方案，才值得采用。表格逐行对应公式。若及时消息可行，就要把它也放进比较。

*Read down from the required relation to its cost. / 顺着三行，从读数关系读到能否回本。 From common payoff to expected net payoff / 车站会合有共同收益。这里也算全队收益，并扣去实现它的代价。*

[Theorem, notation and proof / 定理、符号与证明](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Quantum 101, paired readings and repeat-trial lab](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/quantum-101.md#hundred) · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455)

<details><summary>Further explanation / 教学展开</summary>

Row 1 applies to the prepared Φ⁺ state with coplanar real measurement directions separated by θ. The winning probability is P(match) when matching earns the reward and 1−P(match) when differing earns the reward. Row 2 prices each feasible policy π. Its base value bπ averages the gross score and deducts other costs. nπP and nπR are expected pairs and reviews per case; cP and cR are the per-use prices. Under a finite menu, fixed input mix and expert quality, equal classical options and additive per-use prices, one pair-consuming π strictly beats every conventional ρ exactly when nπP cP + (nπR − nρR)cR < bπ − bρ for every ρ (nρP=0). Intersect comparisons for one π and take the union across consuming π. Equality with the best classical option is a tie. A conventional menu with perfect direct OR can already be optimal.

第一行针对同一实平面内测量 Φ⁺。夹角为 θ。要求相同取 P(相同)，要求不同取 1−P(相同)。第二行按每个可行方案 π 算团队净值：b 是扣除其他成本后的基础收益，nπP、nπR 是每案平均耗对数、复核数，cP、cR 是两种单价。在有限策略集、给定案情分布和复核质量、经典方案权利相同且按用量计费时，至少有一个用对方案 π 对每个经典方案 ρ 都满足 nπP cP+(nπR−nρR)cR<bπ−bρ，才有严格净优势。先对同一 π 的所有比较取交集，再跨 π 取并集。等于最佳经典值是打平。

</details>

<a id="slide-15"></a>

## 15 · Which values of one parameter favor the pair?

**6:10–6:32** · Team theory / 团队决策理论

**English**  
Read one green range at a time. At review fee 0.50 and expert accuracy 96 percent, the pair price must be under about 0.06357. At pair price 0.055 and the same accuracy, review must cost over about 0.49143. Hold both prices: the expert threshold is about 96.209 percent.

**中文**  
每次读一条绿线。固定复核费 0.50、专家正确率 96%，粒价须低于约 0.06357。固定粒价 0.055 和同一正确率，复核费须高于约 0.49143。固定这两种价格，专家正确率的上界约为 96.209%。

*Read the two fixed conditions before each interval. / 每条数轴先读固定条件，再读严格优势区。 How much is a better coordination rule worth? / 若有两种约门办法，比较达到同一目标分别要花多少资源。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Milgrom & Segal (2002), value envelopes](https://doi.org/10.1111/1468-0262.00296) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Read the green part of each line. Keep review at 0.50 and expert success at 96 percent: a pair earns its price below about 0.06357. Keep pair price at 0.055 and expert success at 96 percent: review must cost more than about 0.49143. Hold both prices: the expert must succeed less than about 96.209 percent. The fourth line uses a different menu. Two policies with different review workloads can win at opposite ends.

看绿色的部分。固定复核费 0.50、专家正确率 96%，粒价低于约 0.06357 才有优势。固定粒价 0.055、专家正确率 96%，复核费高于约 0.49143 才有优势。固定这两种价格，专家正确率须低于约 96.209%。第四行换成有两种送审策略的例子：同样的粒价下，低费与高费可以各有一套策略胜出，中间交回经典路线。

</details>

<a id="slide-16"></a>

## 16 · When does a better expert change the decision?

**6:32–6:52** · Team theory / 团队决策理论

**English**  
Which success rate is this? Among referred high-risk cases the expert resolves 96 percent correctly. At these prices the local pair narrowly wins. Replace that expert with one who always succeeds and review wins. This is the quality an institution would need to measure.

**中文**  
这里说的是谁的成功率？分母是实际交给专家的高风险案件，专家能办对其中的 96%。按图上两种价格，本地用对略占优。如果专家每次都能办对，送审便胜出。这才是机构判断自己落在哪个区域需要测的正确率。

*Read across a row and compare the net points. / 沿同一行比较两条路线的净得分。 Compare a local rule with asking for help / 车站可以现场问路。两站在有资格时可以请专家判断，要付复核费。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Suppose both prices are posted. The pair earns 1.3446 points per claim and already beats the local classical rule at 0.975. Against a 96-percent expert, it also beats review. Against a perfect expert it loses. The crossing is 96.209 percent to three decimals. The denominator here is the set of referred high-risk cases. It tells an institution precisely which accuracy to measure.

现在两种价格都已确定。用对每案得 1.3446 分，已经超过本地经典方案的 0.975 分。专家接案后有 96% 办对时，用对也超过送审；同一价格下若专家每次都能办对，送审便胜出。边界约是 96.209%。分母是实际交给专家的高风险案件，这才是机构判断自己落在哪个区域需要测的正确率。

</details>

<a id="slide-17"></a>

## 17 · Who gains, and how much expert work is saved?

**6:52–7:16** · Team theory / 团队决策理论

**English**  
In the ideal four-type case, the pair raises the success of the hardest type from 75 to 85.36 percent against a balanced classical lottery. To reach 90 percent accuracy with random referral, expert workload falls from about 71 to 44 percent. These are case types. Demographic fairness requires data about applicants.

**中文**  
在四类案件的理想模型里，对比均衡抽签的经典策略，用对把最难一类的正确率从 75% 提升到 85.36%。要达到九成正确率，若随机送审，所需复核量会从约 71% 降到 44%。这里按案件类型衡量；人口群体的公平还需要申请人层面的数据。

*Compare the worst-case level and the equality gap separately. / 分别比较最差组水平和组间差距。 Who misses out, and how much help is needed? / 除了平均会合率，也可以问哪种情况最容易错过，需多少帮助。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<details><summary>Further explanation / 教学展开</summary>

Who benefits? In the four-type example we can protect the hardest type. Fairly mixing classical rules serves each type correctly 75 percent of the time; the ideal pair serves each at 85.36 percent. Both type gaps are zero. If the institution wants 90 percent correct and assigns review by lottery, the required expert workload drops from 71.43 to 43.63 percent. Demographic fairness needs applicant-level outcomes.

谁得到好处？四类记录中，经典队可以事前公平地抽取规则，让每类都办对 75%；理想纠缠对让每类都达到 85.36%。两种方案的类型差距都为零。如果规定九成案件办对，且合资格案件随机送审，所需专家处理比例从 71.43% 降到 43.63%。要判断不同人群是否公平，还要观察申请人的分组结果。

</details>

<a id="slide-18"></a>

## 18 · What happened across all 90 trained settings?

**7:16–7:38** · Study results / 模拟结果

**English**  
We trained teams across six pair prices, three review fees and five expert accuracies. Using intervals that cover all ninety comparisons together, nine favor the full system, twenty-four favor the matched classical system, and fifty-seven remain uncertain. All nine positive results occur at the two lowest pair prices.

**中文**  
我们交叉比较六档粒价、三档复核费与五档专家正确率。按覆盖九十组比较的同时区间，九组支持完整系统，二十四组支持同等保障的经典系统，五十七组仍不确定。九个正结果都在最低的两档粒价。

*Read a single color panel, then compare prices across panels. / 先读一个正确率面板，再比较不同面板。 Same cases for both coordination rules / 像用同一批旅客比较两种约门办法，两套制度面对同一批模拟案。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [90 trained comparisons](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/trained_grid.csv) · [Three conditional theorems and validation](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/README.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md)

<details><summary>Further explanation / 教学展开</summary>

How much survives in the trained system? We tested all six pair prices, three review fees and five expert accuracies on three tasks and thirty paired seeds. Each number is the full system’s extra net points per thousand cases. Using intervals that cover all ninety comparisons together, nine settings favor the full system, twenty-four favor the classical team, and fifty-seven remain uncertain. All nine leads occur at the two lowest pair prices.

训练出来的系统兑现了多少？我们把六个粒价、三个复核费、五种专家正确率全部交叉，在相同的三个任务和三十组种子上比较。每个数是完整系统每千案多得的净分。按覆盖全部九十格的同时区间，九格完整系统领先，二十四格经典队领先，五十七格仍不确定。九个完整系统领先的格子全部位于两个最低粒价。

</details>

<a id="slide-19"></a>

## 19 · Why is the middle review price uncertain?

**7:38–7:58** · Study results / 模拟结果

**English**  
With free pairs and a 96-percent expert, the trained gain falls then rises as review gets dearer. Different referral policies can produce that shape in theory. In these data the direct comparison between the endpoints and the middle includes zero, so this dip remains uncertain.

**中文**  
固定粒价为零、专家正确率 96%，随着复核费上升，训练净差先降后升。理论上，不同送审策略能产生这个形状。这批数据中，两端平均与中间的直接比较跨零，这个低谷仍有不确定性。

*Compare a test of the dip with a test of one cell. / 区分低谷检验和单一格子的检验。 Does paying for help change the best plan? / 两种约门办法有成本时，改变求助费可能改变最佳分工。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [90 trained comparisons](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/trained_grid.csv) · [Direct tests of the review-fee dip](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/review_shape.csv) · [Three conditional theorems and exact endpoints](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#slices)

<details><summary>Further explanation / 教学展开</summary>

Hold the pair price at zero and the expert at 96 percent. Across the three review fees the trained gains first fall and then rise. A separate theory example has two strict bands because two policies refer different numbers of cases. Here the direct endpoint-versus-middle comparison includes zero, and no price-and-quality slice has both endpoints above the middle at simultaneous 95 percent coverage. The pattern remains uncertain in these data.

固定粒价为零，专家接案后正确率为 96%。三个复核费下，训练净差先降后升。理论构造中，两套送审量不同的策略能形成两个严格优势区。在这批训练数据里，两端平均与中间的直接比较跨零；按同时 95% 区间，未发现任何一个切面两端都明确高于中间。这是这组数据给出的不确定性。

</details>

<a id="slide-20"></a>

## 20 · A better joint plan can change whom it pays to hire

**7:58–8:17** · Study results / 模拟结果

**English**  
Why might staffing matter? A better joint plan can make a more reliable worker worth hiring. In this example the break-even price is 0.049 points per pair. Change the wages or error rates and the best staffing decision can change too.

**中文**  
为什么执行者重要？更好的联合方案可能使聘请更可靠的人变得合算。在这个算例里，粒价到每对 0.049 积分时打平。工资或执行误差改变，最合算的用人方案也可能改变。

*Compare the best staffing choice within each menu. / 每种资源下分别选最佳用工。 Who carries out each local choice? / 约定地点和实际到达是两件事。本地执行者可能出错。*

[AI 101](../../tutorials/ai-101.md#staffing) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation / 教学展开</summary>

Why employ an AI at one desk? Either a person or software can operate the same reader. Their wages and execution errors can differ. In this staffing example a more reliable worker becomes worth hiring once the joint plan improves. The maximum worthwhile pair price is 0.049 points per case. Change reliability or wages and the team can choose differently.

为什么在一站用 AI？人和软件都能操作同一读数装置，但工资和执行出错率可能不同。在教学算例里，联合方案变好后，花钱聘用更可靠的执行者变得值得，两套用工方案在每案粒价 0.049 分时打平。可靠性和工资若不同，结论也会变。

</details>

<a id="slide-21"></a>

## 21 · Does a human–AI team gain more from a pair?

**8:17–8:38** · Field test and discussion / 现场检验与讨论

**English**  
A field test would compare two humans and a human–AI team, each with and without a ready pair. Give them the same cases and review rights. Record timing, errors, waiting and cost. A difference in gains then has an organizational explanation we can investigate.

**中文**  
现场检验可以比较两个人和一人一机，两种团队各自再比较有无纠缠对。给它们相同案件与复核权，记录耗时、错误、等待和开支。增益若有不同，才有依据追问是哪项组织条件造成的。

*Describe this as a proposed field comparison. / 明确说明这是待开展的现场比较。 Keep the game fixed and change one worker / 保持约门规则和可见信息相同，只换一位执行者。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<details><summary>Further explanation / 教学展开</summary>

How could a real institution tell? Keep case mix and review rights fixed. Compare two humans and a human–AI team, each with and without a ready pair. Record handoff time, failures to execute, who waits, who receives review and who bears a mistaken decision. Identical handoff and worker reliability produce the same gain for both teams. A measured difference would tell us where AI matters.

真实机构怎样检验？固定案件和复核权，把人人、两站人机这两种团队都各做有对与无对。记录交接时间、执行错误、谁等待、谁能送审、谁承担误判损失。如果交接和可靠性一样，两种团队的量子增益也一样。测到差异之后，才知道 AI 究竟改变了哪一环。

</details>

<a id="slide-22"></a>

## 22 · What would a quantum pair be worth to your team?

**8:38–9:00** · Field test and discussion / 现场检验与讨论

**English**  
Return to Schelling’s travelers. They needed a way to coordinate. Our offices also need to decide who acts and what coordination is worth buying. AI changes execution. Entanglement changes which joint outcomes are attainable. Ronald Coase, the 1991 economics laureate, leaves the institutional question: which arrangement earns its cost?

**中文**  
回到谢林的两位旅人。他们要解决怎样才能相遇；今天的机构还要决定派谁执行、为哪种协调方式付费。AI 改变执行，纠缠改变能达到的联合结果。借用 1991 年经济学奖得主罗纳德·科斯关心的制度问题：把成本算上，哪种安排真正合算？

*Finish on the person waiting for a correct decision. / 以等待正确决定的顾客收束。 Would the travelers pay for this resource? / 回到东门和西门。已经能约定同门时，还有什么理由购买协调资源？*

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

*Play the advance-plan clip and identify the information it uses. / 播放事前计划，指出它能用哪些信息。 Would each traveler follow the recommendation? / 回到车站：若有人建议某扇门，每人有理由照做吗？*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/econ.mp4)

Sources / 出处 · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-24"></a>

## 24 · How do a human and an AI execute the same rule?

**Q&A** · Audience questions / 听众问答

**English**  
Here is a replay of the distributed system. One record stays with the merchant and one with the platform. Each site has authority over a local action. The benchmark can assign a person or software to either site. The replay shows one human and one AI executing the rule. The same separation and the same rights apply when two people execute it.

**中文**  
这是分布式系统在案件里的回放。商户和平台分别持有一份记录，也各自有权提交本地动作。基准允许每站选择人或软件执行。动画里一人一机执行规则；改为两个人时，信息分隔和复核权仍然相同。

*Replay once, naming the observation, executor and action at each site. / 回放时逐站指出信息、执行者与动作。 A good gate plan still needs reliable execution / 约定同门，还要各自真的走到那里。*

[AI 101](../../tutorials/ai-101.md#human-ai) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/human-ai-claim.mp4)

Sources / 出处 · [Definition and comparison of human–AI decision systems](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/ai-101.md#distributed-first) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Fügener, Walzner & Gupta (2026), automation and augmentation](https://doi.org/10.1287/mnsc.2024.05684)

<a id="slide-25"></a>

## 25 · When does sending one bit beat using a pair?

**Q&A** · Audience questions / 听众问答

**English**  
What if we buy a phone line? A sends its own warning bit. When it arrives before the deadline, B can choose the right joint answer every time. When it is late, use the best advance plan. With four equally likely cases, timely arrival on about 41.42 percent of calls ties a ready ideal pair. With the repository’s actual simulated claim mix, the tie falls to 38.02 percent. Both calculations assume equal costs and arrival independent of the clues. That gives the institution a number it can measure directly.

**中文**  
如果把钱花在电话上呢？甲只传自己看到的那一位。赶得上，乙就能选出一定得分的答案；迟到，双方按事先的备用计划做。四类案一样常见时，约 41.42% 的电话及时，就能与备好的理想纠缠对打平。换用项目存档中的模拟案件分布，打平点降到 38.02%。两种计算都假设费用相等，及时与否独立于线索。机构可以直接去量这个及时率。

*If asked about 25%, it belongs to the three-room task on slide 27. / 25% 属于第 27 页的三房会合题。 Could one timely message coordinate the desks? / 车站及时收到一个门名就能配合。支付案例的及时消息携带新警示。*

[Econ 101](../../tutorials/econ-101.md#message-deadlines) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Yao (1979), communication complexity](https://doi.org/10.1145/800135.804414) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-26"></a>

## 26 · What if the offices can send one bit in time?

**Q&A** · Audience questions / 听众问答

**English**  
Could we just agree to give different answers? Yes, that wins today, but loses when neither desk sees a warning. Across the four equally likely cases, the best advance plan wins 75 percent. Now try calling. Suppose a message between two people arrives on time four times out of five: the team wins 95 percent. If an automated desk commits early and only one call in five gets through in time, messaging wins 80 percent. The ready pair wins 85.36 percent for either team. Speed up the AI’s handoff and calling wins again.

**中文**  
事先约好永远报不同的数，今天确实能赢，却会输掉双方都没警报的案子。四种线索一样常见，最好的事前计划赢 75%。再试试电话。假设两人交接时五次有四次赶上，发消息就能赢 95%。如果软件提早提交，五次交接只有一次赶上，发消息只能赢 80%。备好的理想纠缠对给两队的成功率都是 85.36%。把软件接口加快，发消息又会赢回来。及时率是用来讲机制的假设。

*Keep the case fixed and compare the two handoff deadlines. / 请听众固定案件，只改交接是否赶得上。 One timely bit changes what a desk can know / 车站的消息能确定要去的门；这里的一位消息能给收件方补上事实。*

[AI 101](../../tutorials/ai-101.md#when-quantum-helps) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-27"></a>

## 27 · Why do the robots meet only 3/8 of the time?

**Q&A** · Audience questions / 听众问答

**English**  
For a second illustration, picture two people in rooms one and two of a triangle. Both must move. They meet only if both choose room three. Here the local measurement directions are sixty degrees apart. Equal readings occur three quarters of the time. Equal includes both zero-zero and one-one. Each has half the probability; only one-one takes both people to room three. That is three eighths for these starting rooms. Averaging over all nine starts gives seven twelfths. Always state what was averaged.

**中文**  
换个画面。两个人在三角形的 1 号房和 2 号房，都必须走一步。唯一能会合的去处是 3 号房。两根测量轴差六十度，读数相同的机会是四分之三。可“相同”包括 00 和 11，机会各半；00 是擦肩而过，只有 11 都走向 3 号房。所以这一对起点会合的概率是八分之三。把全部九种起点平均，才是十二分之七。讲概率，一定说清分母是谁。

*Point first to both matching readouts and then to the single meeting leaf. / 先看两个相同读数，再看唯一的会合叶子。 Meet at the same place, with different exits / 会合目标回到同一个地点。各自能走的出口取决于起点。*

[Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/triangle.mp4)

Sources / 出处 · [Tucker et al. (2024), quantum-assisted rendezvous on graphs](https://arxiv.org/abs/2405.14951)

<a id="slide-28"></a>

## 28 · Does the pair’s gain depend on the worker?

**Q&A** · Audience questions / 听众问答

**English**  
Here is the direct comparison that could disprove the idea that an AI always makes a pair more valuable. A human at the first desk carries out the intended bit correctly 95 percent of the time. With an equally reliable second human, using the pair adds 8.39 percentage points of success. Put an AI at the second desk: at 80 percent reliability the gain shrinks; at 95 it is identical; at 99 it grows. These are deliberately chosen teaching examples. Which number belongs to your workplace is an open measurement question.

**中文**  
这张表给出一个能推翻“有 AI，纠缠一定更有用”的检验。甲站的人有 95% 的机会把该做的动作做对，乙站若是同样可靠的人，使用纠缠对让团队正确率增加 8.39 个百分点。只换乙站：AI 若为 80%，增益就缩小；若也为 95%，就一样；若为 99%，就增大。这里的数都是我们设来讲机制的。哪一种像你的机构，要去测才知道。

*Compare each row with the human–human baseline; these are gross percentage points. / 对照人人基线，单位是正确率的百分点。 Compare two teams using the same gate rule / 用相同信息、动作和收益比较两组执行者。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-29"></a>

## 29 · What does each field already know?

**Q&A** · Audience questions / 听众问答

**English**  
What is the frontier we inherit? Economists studying recommendations ask which information a mediator sees and why people listen. Quantum researchers already showed when distant correlations can improve games or team decisions. Organizational researchers have randomized who works with whom and who may use AI. We borrow those methods and ask one further question. Once the employer pays for the resource and gives both teams the same right to challenge a decision, when would it choose to adopt? Our simulated answers can be tested against real deadlines, costs and errors.

**中文**  
前人的成果把我们送到了哪一步？经济学研究中介能知道什么、别人为何听建议；量子与控制研究已经知道某些分布式博弈可以从纠缠获益；组织科学家做现场实验，随机安排谁与谁合作、谁能用 AI。我们借用这些成熟方法，再追问：当机构得付账、两队都能申请复核，在哪些条件下它还愿意采用量子资源？答案可以由现实里的到达时间、成本和执行差错来检验。

*Use the bibliography and the three notebooks for questions after the talk. / 提问时可从文献和三份实验复算。 What did each field add to the meeting puzzle? / 分别指出经济学、物理学和人工智能给会合问题增加了哪项分析。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-30"></a>

## 30 · What can I change in each open-source lab?

**Q&A** · Audience questions / 听众问答

**English**  
Where can you try it yourself? Start with a payoff table in Nashpy, or give one office more information in Gambit. Open the same decision tree in Game Theory Explorer and change what the second office can see. PennyLane lets you turn a measurement dial. Mesa lets you replace a worker under identical review rules. MuJoCo then moves two simulated robots according to an already recorded decision. Each tool answers a different question about that same decision.

**中文**  
想自己试，可以从熟悉的学科入手。用 Nashpy 改收益表，在 Gambit 给乙站一条新消息；在浏览器工具 Game Theory Explorer 打开博弈树，把乙本来分不清的节点拆开。用 PennyLane 转动测量方向，用 Mesa 在相同复核规则下换执行者。最后 MuJoCo 让两个模拟机器人把已经记录的动作演一遍。每种工具都在回答这件事的一个具体问题。

*Open the lab links and ask the audience to predict the result before changing a control. / 打开本页实验，先请听众猜，再调参数。 Start the labs at the East and West gates / 从东门、西门开始，再动手改变物理资源和人员分工。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Nashpy, a Python library for two-player games](https://doi.org/10.21105/joss.00904) · [Gambit Project, finite games and PyGambit](https://www.gambit-project.org/) · [Game Theory Explorer browser editor and source](https://github.com/Martin-Antonov/GTE-ng) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668) · [MuJoCo physics engine, open source](https://github.com/google-deepmind/mujoco) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-31"></a>

## 31 · Which game-theoretic solution do we compute?

**Q&A** · Audience questions / 听众问答

**English**  
The solution is a team optimum for a common-payoff Bayesian game. Enumerating the 16 classical policies gives the team optimum. Nashpy checks whether unilateral deviations pay. A global optimizer is a Bayesian Nash equilibrium in the feasible strategy space; other equilibria can score less. Perfect Bayesian equilibrium would additionally specify beliefs and sequentially optimal actions. Aumann's correlated equilibrium tests whether each private recommendation is worth following; an entangled correlation alone does not establish that. With identical desk preferences the best score is Pareto efficient for the desks. Applicant fairness is a separate outcome.

**中文**  
我们的解是共同收益贝叶斯博弈的团队最优。枚举 16 格求最优，再用 Nashpy 单独检查偏离。若达到全局最优，允许的任何单边改动都无法获利，因此在给定策略空间内也是贝叶斯纳什均衡；只稳定却可能低效。完美贝叶斯均衡还要给出各信息集上的信念与序贯最优。奥曼的相关均衡则检验收到指令后愿不愿服从。纠缠读数本身不能证明这点。两站同收益时最优点对两站帕累托有效；申请人是否公平要看其结果。

*Use the same optimization question for each resource menu. / 有无粒子分别求同一个优化问题。 A stable gate choice and the best team plan / 车站先问谁会偏离，再问共同收益能否更高。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fudenberg & Tirole (1991), perfect Bayesian equilibrium](https://doi.org/10.1016/0022-0531(91)90155-W) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123)

<a id="slide-32"></a>

## 32 · What does the workload–accuracy frontier show?

**Q&A** · Audience questions / 听众问答

**English**  
Read a point on one curve as a promise to the applicant and a demand on the review office. At a fixed fraction reviewed, the higher curve answers more cases correctly. At a 90 percent accuracy target, move horizontally: an ideal ready pair reduces the required referral share by 27.79 percentage points. At full review the two meet. This frontier holds for a type-independent referral lottery. Prices enter net value separately.

**中文**  
曲线上的一个点既代表给申请人的服务水平，也代表专家办公室要接多少案。同一复核比例，曲线越高，办对越多；把目标定在 90%，横着读，两种方案所需复核率相差 27.79 个百分点。若全部送审，两条线在同一位专家的 96% 处相遇。这是随机分配复核的教学前沿，采购价另计入净收益。

*Fix workload to compare vertically, then fix accuracy to compare horizontally. / 定工作量竖着比，定准确率横着比。 How often can every type of team succeed? / 像分别追踪从不同方向来的旅客，逐类检查谁能达成目标。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<a id="slide-33"></a>

## 33 · Where is the strict quantum advantage region?

**Q&A** · Audience questions / 听众问答

**English**  
Each panel holds local pair success fixed. Each curve chooses one expert accuracy. The horizontal axis is the fee for expert review and the vertical axis is the price of one ready pair. Below the relevant curve the pair beats both local classical decisions and expert review. Once the curve levels off, the classical local plan is the strongest competitor. A practical test would measure both accuracy rates, deadline reliability and costs before locating one institution on this diagram.

**中文**  
每个面板固定本地用对成功率，每条曲线固定一种专家正确率。横轴是复核费，纵轴是粒价。曲线下面才同时胜过经典本地办理和专家复核。曲线变平，意味着最强备选已经换成本地经典方案。到了真实机构，需要先测两种成功率、是否赶得上时限和相关费用，再定位这家机构处在哪个区域。

*Trace the boundary and name the binding alternative. / 指着边界说明是哪条备选路线决定它。 Which coordination resource earns its cost? / 用车站的选择逻辑收束：共同获益是否足以支付新增成本？*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb) · [Full adoption region and 90 validations](../../tutorials/adoption-theory.md#region)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Three conditional theorems and validation](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/adoption_validation/README.md) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057)
