# Bilingual speaker script · 中英逐页讲稿

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University

Slides 1–19 tell the story in about nine minutes in one language. Slides 20–27 are for discussion. / 主讲为第 1–19 页，单语约九分钟；第 20–27 页供问答。

[Slides and films](README.md) · [Printable script](Q-CoTrust-SaTQuML-Speaker-Script.pdf) · [One claim, three trees / 一案三树](../../tutorials/one-claim.md) · [Team optimum and welfare / 团队最优与福利](../../tutorials/adoption-theory.md)

<a id="slide-1"></a>

## 01 · Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

**0:00–0:24** · Economics and the claim / 经济学与案例

**English**  
A customer asks about a duplicate charge. The merchant has the receipt; the payment platform has the ledger. By the deadline neither office can read the other's record. A human or an AI can work at either desk. I’m Luyao Zhang. What could these two offices buy that would help the person waiting for an answer?

**中文**  
一位顾客被重复扣款。商家手里是收据，支付平台手里是流水。两边都能查自己的记录，却来不及核对对方那一份。每一站都可以让人或 AI 执行。我是昆山杜克大学的 Luyao Zhang。请想一想：机构多花一笔钱，怎么买才能帮到这位等答复的人？

*Pause on the customer. / 先让听众想起等结果的人。*

[Econ 101](../../tutorials/econ-101.md#private-clues) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/opening.mp4)

Sources / 出处 · [Q-CoTrust workshop paper](https://openreview.net/forum?id=meGaGboi1G)

<a id="slide-2"></a>

## 02 · Where would two friends meet if they lost touch?

**0:24–0:50** · Economics and the claim / 经济学与案例

**English**  
Imagine two friends lose contact in a city. Thomas Schelling asked why both might choose the same landmark. Robert Aumann asked why someone would follow a recommendation. They shared the 2005 economics prize for studying conflict and cooperation. In our claim, meeting at one familiar answer is no longer enough: what the offices should do together depends on their separate records.

**中文**  
想象两个朋友在城里走散。为什么两人都可能去同一个地标？这是谢林的问题。如果第三者给出建议，你为什么愿意照做？这是奥曼的问题。两人因研究冲突与合作同获 2005 年诺贝尔经济学奖。回到扣款案，大家总选同一个答案就不够了，合适的配合方式取决于分别在两地的记录。

*Connect the two questions to the customer. / 从朋友走散自然过渡到两站办案。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/econ.mp4)

Sources / 出处 · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8)

<a id="slide-3"></a>

## 03 · What is a distributed human–AI system?

**0:50–1:15** · Economics and the claim / 经济学与案例

**English**  
What is distributed here? One decision is assembled from two acts of local authority. A checks the receipt. B checks its ledger. Each must commit before the records can be pooled. A human or software may operate each local reader. Andrew Yao, the 2000 Turing laureate, asked how much communication a joint computation needs. Our deadline makes that question tangible.

**中文**  
这里分布的究竟是什么？一项联合决定由两处有行动权的站点分别完成。甲查收据，乙查自己的流水，截止前不能把记录放在一起。两站都可以由人或软件执行。2000 年图灵奖得主姚期智研究两地一起算出一个答案最少要传多少信息。一道现实期限，让这个问题有了代价。

*Point separately to observation, executor and deadline. / 分别指出本地资料、执行者与截止时间。*

[AI 101](../../tutorials/ai-101.md#human-ai) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/human-ai-claim.mp4)

Sources / 出处 · [Andrew Yao, 2000 ACM Turing Award](https://iiis.tsinghua.edu.cn/en/info/1020/2660.htm) · [Yao (1979), communication complexity](https://doi.org/10.1145/800135.804414) · [Ronald Coase, 1991 economics prize](https://www.chicagobooth.edu/faculty/nobel-laureates/ronald-coase)

<a id="slide-4"></a>

## 04 · What do two desks decide about one claim?

**1:15–1:42** · Economics and the claim / 经济学与案例

**English**  
An office is a player. Its strategy says what to do for either local flag. One means it found a warning; zero means it checked its own record and found none. The two outputs should match when both records are clear and differ otherwise. This stylized scoring rule lets us measure coordination. A correct pair earns two points, a mistake loses 2.10.

**中文**  
一家办事点是一个玩家。策略是一套预案：自己查到警报怎么办，没查到怎么办。零代表查过而无警报，文件缺失是另一回事。两边都没警报时，动作要相同；至少一边有警报时，要不同。这是教学基准的协作评分规则。配合正确得 2 分，错误扣 2.10 分。

*Read the payoff matrix for one warning. / 在收益矩阵读出只有一端有警报的结果。*

[Econ 101](../../tutorials/econ-101.md#private-clues) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/claim-round.mp4)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-5"></a>

## 05 · What can each office know when it chooses?

**1:42–2:08** · Economics and the claim / 经济学与案例

**English**  
Follow one case down this tree. A sees a warning, B sees a clear record. The dotted line joins what B cannot distinguish: whether A chose zero or one. B must use the same local rule at both nodes. The four endings show both actions. A rule that always gives opposite answers wins this case and loses when both records are clear.

**中文**  
沿树走一案。甲查到警报，乙的记录查过且正常。虚线把乙无法辨认的两个决策点连起来：乙不知道甲选了零还是一，所以两处必须用同一条本地规则。四个叶子各是一对动作。约好总选相反能赢今天这一案，两端都正常时却一定输。

*Trace the information set before choosing a leaf. / 先指信息集，再指叶子。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808)

<a id="slide-6"></a>

## 06 · What does measuring one qubit tell us?

**2:08–2:42** · Quantum physics / 量子物理

**English**  
Physicists offer a different kind of shared resource. Before putting two pieces together, take one qubit. It is a system with two possible readings when we ask a particular yes-or-no question. The arrow on the sphere records how this prepared state will respond to different measurement directions. For the state shown, measure along the usual vertical direction and zero and one are equally likely. A single such reading gives either office just one local bit. Why would having two help?

**中文**  
物理学提供了另一种可以事先分好的资源。先看一个量子比特：对这个两能级系统选一种测量方式，每次只会读到 0 或 1。球上的箭头描述同一个制备状态在不同测量方向上会怎样回答。按图示状态，沿竖直方向测，两种答案各一半。单看一次，手里就一个数。那为什么两个放在一起就有意思了？

*Show the arrow and the vertical measurement direction. / 区分状态箭头与测量方向。*

[Quantum 101](../../tutorials/quantum-101.md#qubit) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/qubit.mp4)

Sources / 出处 · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html)

<a id="slide-7"></a>

## 07 · How do two qubits become an entangled Bell pair?

**2:42–3:20** · Quantum physics / 量子物理

**English**  
John Bell was a physicist who showed how to test whether shared instructions written in advance could explain distant measurements. The 2022 physics Nobel went to three experimental physicists, Alain Aspect, John Clauser and Anton Zeilinger, for work with entangled photons. Here we prepare two qubits together and give one to each office. Each local reading is unpredictable. Measure both in the same standard basis and they always agree. A shared coin could do that too. The revealing test is to let each office choose how to measure.

**中文**  
物理学家约翰·贝尔提出一个能实验检验的问题：两地的结果，能否只用出发前带好的指令解释？2022 年诺贝尔物理学奖授予做纠缠光子实验的阿兰·阿斯佩、约翰·克劳泽和安东·蔡林格。在我们的实验里，两个量子比特一起制备，甲乙各拿一半。沿同一标准方向测，每边自己没法预知结果，两边却总一致。事先共享一枚硬币也能做到这一步。要看区别，得让各站按自己的线索选测量方向。

*Explain the preparation as a shared state and invite the coin comparison. / 先欢迎“共享硬币也行”的直觉。*

[Quantum 101](../../tutorials/quantum-101.md#pair) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/bell.mp4)

Sources / 出处 · [CERN on Bell and the 2022 physics prize](https://home.cern/news/news/knowledge-sharing/cern-congratulates-winners-2022-nobel-prize-physics) · [Aspect, Clauser and Zeilinger, 2022 physics prize](https://www.nobelprize.org/prizes/physics/2022/press-release/)

<a id="slide-8"></a>

## 08 · Which endings does entanglement make more likely?

**3:20–3:57** · Quantum physics / 量子物理

**English**  
Back to the same claim. A’s warning picks one instrument setting. B’s clear file picks another. They make separate measurements. Read the four endings of our tree again. Zero-one and one-zero each occur about 42.68 percent of the time. Together the winning leaves now get 85.36 percent. A still sees a fair bit, whether B had a warning or not. Entanglement changes which pairs of answers can occur with which probabilities. The desks, their two buttons and the points printed on each leaf are the same.

**中文**  
回到那一案。甲根据警报选一个测量方向，乙根据没有警报选另一个方向，各自在本地读数。再看刚才那四片树叶：01 和 10 各占约 42.68%，加起来 85.36%。任看甲的一串读数，0 和 1 仍各半，读不出乙的警报。纠缠使两地可以采用一类新的联合策略，改变四种结果出现的概率。两个站点、各自可报的数、每片叶子上的得失，仍和刚才一样。

*Add the two winning leaves; cover one desk and ask what the other can learn. / 加两片获胜叶，再遮住一站读数。*

[Quantum 101](../../tutorials/quantum-101.md#games) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/measurement.mp4) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-9"></a>

## 09 · What can the offices coordinate without a call?

**3:57–4:25** · Economics and AI / 经济学与人机组织

**English**  
What can the offices coordinate without a call? John Harsanyi, a 1994 economics laureate, called information known privately before acting a type. With four equally likely type pairs, every classical local plan misses at least one. Drawing a plan together in advance gives at most 75 percent. Each Bell measurement depends on its own flag and reaches 85.36 percent on every type. Both offices still act separately.

**中文**  
不打电话能配合到什么程度？1994 年诺贝尔经济学奖得主海萨尼把决策者行动前私下知道的信息建模为“类型”。四种记录组合等概率时，任何一对经典本地规则至少错一种，事前一起抽签也最多赢 75%。贝尔对让每端按自己的警报选测量方式，四种记录下都能赢 85.36%，行动仍在两地分别完成。

*Point to the four record types. / 指出四种本地记录组合。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

Sources / 出处 · [Harsanyi's economics Nobel lecture, private information](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171)

<a id="slide-10"></a>

## 10 · Who acts locally, and who can review the whole claim?

**4:25–4:52** · Economics and AI / 经济学与人机组织

**English**  
Now place that device inside an institution. A stands for the analytical rule, I for infrastructure that supplies a usable pair, and T for safeguards that certify it, switch to a fallback or send an eligible case to an expert. The local worker and the reviewing expert have different jobs. Both comparison teams can choose workers and refer under the same rules.

**中文**  
把装置放回机构。A 是决定联合行动概率的分析规则，I 是提供可用纠缠对的设备，T 负责认证、切换备用方案或把合资格的整案交给专家。局部行动的执行者与接手整案的专家承担不同工作。两种团队都可以选人或 AI，也有同等的送审资格。

*Trace first a local branch, then a completed referral. / 先追本地办理，再追整案送审。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/ai.mp4) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668)

<a id="slide-11"></a>

## 11 · When should the offices pay for a pair?

**4:52–5:19** · Team theory / 团队决策理论

**English**  
What are we solving? Before either record arrives, agree on two local rules: what I will do for each flag I might see, and what you will do for yours. Weight every possible case by its probability, subtract what we spend, and choose the feasible rules with the largest common score. That is a decentralized Bayesian team optimum. A trained policy gives an achieved score.

**中文**  
我们到底求什么？案子来之前先约好两套预案：我看到自己两种警报各怎么办，你看到你的各怎么办。按每类案件出现概率算出共同平均得分，扣掉所用资源费，在办得到的规则中选净分最高的。这就是共同收益贝叶斯博弈的分散团队最优。训练出来的策略则给出它实际达到的分数。

*Say “choose rules before seeing the case.” / 强调要选的是事前策略。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Harsanyi's economics Nobel lecture, private information](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Nash, 1994 economics prize](https://www.nobelprize.org/prizes/economic-sciences/1994/nash/facts/) · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md)

<a id="slide-12"></a>

## 12 · How do pair and review prices change the gain?

**5:19–5:48** · Team theory / 团队决策理论

**English**  
Two price predictions follow. When the classical team never needs a pair, cutting its price saves the quantum team exactly what it uses while its policy holds. Review is different: both sides pay for it. If the classical team refers more, dearer review favors the team using the pair. If both refer equally often, that local price effect vanishes. A change of policy can change the slope.

**中文**  
两个价格有两种经济含义。经典队不用量子对，所以采购价格降低时，量子队按实际用量省钱。专家复核则两队都要付费；经典队送审较多时，复核越贵越有利于另一队。两队送审数一样时，这一局部效应消失。最优策略换挡，斜率也会改变。

*Read the units as uses or referrals per case. / 数量单位是每案平均用几对、送审几次。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Archived price and quality intervals](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/summary.csv)

<a id="slide-13"></a>

## 13 · When can the offices handle the case locally?

**5:48–6:16** · Team theory / 团队决策理论

**English**  
What does 96 percent mean? It is the simulated expert's probability of a correct resolution among eligible cases actually sent to that expert. In this example a ready pair costs 0.055. At a review fee of 0.30 the expert wins on expected net score. At 0.50 local handling with the pair just overtakes review. A better expert raises the price at which local handling becomes worthwhile.

**中文**  
96% 说的是模拟专家在真正送到他手里的合资格案件中，正确办结的条件概率。此例中一对粒子花 0.055 分。一次复核费为 0.30 分时请专家更值；涨到 0.50 分，本地两站用对略胜，这一案可以省下人工复核。专家若更准确，要到更高的复核价格，本地办理才值得。

*Give both denominators: per reviewed case and per submitted case. / 分清被送审案件与全部到案。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md)

<a id="slide-14"></a>

## 14 · Who gains, and how much expert work is saved?

**6:16–6:44** · Team theory / 团队决策理论

**English**  
Who benefits? In the four-type example we can protect the hardest type. Fairly mixing classical rules serves each type correctly 75 percent of the time; the ideal pair serves each at 85.36 percent. Both type gaps are zero. If the institution wants 90 percent correct and assigns review by lottery, the required expert workload drops from 71.43 to 43.63 percent. Demographic fairness needs applicant-level outcomes.

**中文**  
谁得到好处？四类记录中，经典队可以事前公平地抽取规则，让每类都办对 75%；理想纠缠对让每类都达到 85.36%。两种方案的类型差距都为零。如果规定九成案件办对，且合资格案件随机送审，所需专家处理比例从 71.43% 降到 43.63%。要判断不同人群是否公平，还要观察申请人的分组结果。

*Compare the worst-case level and the equality gap separately. / 分别比较最差组水平和组间差距。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<a id="slide-15"></a>

## 15 · With equal review rights, the net gain is near zero

**6:44–7:11** · Study results / 模拟结果

**English**  
Does the trained system deliver that theoretical gain? Against an unprotected classical benchmark the full system gains about 0.076 net points a case. Give the classical team the same review rights: across three simulated tasks and 30 paired runs, the difference becomes minus 0.003, with an interval spanning zero. Accuracy rises from 70.53 to 70.98 percent at the default prices. Equipment and safeguards cost resources.

**中文**  
训练后的系统兑现了理想优势吗？和缺少保障的经典基线比，完整系统每案多约 0.076 净分。让经典队也享有同等复核权后，三个模拟任务、30 组配对运行的差值变为 −0.003，区间跨零。默认价格下，正确率从 70.53% 到 70.98%，但设备与保障也耗资源。

*Point to the paired interval rather than only the mean. / 把手指停在配对区间。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Q-CoTrust workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Q-CoTrust model and matched controls](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/METHOD_CARD.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)

<a id="slide-16"></a>

## 16 · Why is the middle review price uncertain?

**7:11–7:40** · Study results / 模拟结果

**English**  
Keep the pair price at zero. At a low review fee the full system earns more before costs. In the middle, its gross score barely changes and the net interval crosses zero. At the high fee it spends less overall and refers fewer cases. The endpoints have positive intervals, but a direct test of the dip includes zero. We cannot infer a general U-shape from these runs.

**中文**  
固定粒价为零。在低复核费处，完整系统靠较高毛分覆盖成本；中间价格的毛分几乎一样，净差区间含零；在高费处完整系统总支出与送审比例都更低。两端各自的净差区间为正，但直接检验中间是否更低，区间跨零。现有模拟不能确立普适的 U 形定律。

*Read one fixed-price column. / 只读固定粒价的这一列。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Archived price and quality intervals](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/summary.csv) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv) · [Adoption theory and proofs](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md)

<a id="slide-17"></a>

## 17 · A better joint plan can change whom it pays to hire

**7:40–8:05** · Study results / 模拟结果

**English**  
Why employ an AI at one desk? Either a person or software can operate the same reader. Their wages and execution errors can differ. In this staffing example a more reliable worker becomes worth hiring once the joint plan improves. The maximum worthwhile pair price is 0.049 points per case. Change reliability or wages and the team can choose differently.

**中文**  
为什么在一站用 AI？人和软件都能操作同一读数装置，但工资和执行出错率可能不同。在教学算例里，联合方案变好后，花钱聘用更可靠的执行者变得值得，两套用工方案在每案粒价 0.049 分时打平。可靠性和工资若不同，结论也会变。

*Compare the best staffing choice within each menu. / 每种资源下分别选最佳用工。*

[AI 101](../../tutorials/ai-101.md#staffing) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-18"></a>

## 18 · Does a human–AI team gain more from a pair?

**8:05–8:33** · Field test and discussion / 现场检验与讨论

**English**  
How could a real institution tell? Keep case mix and review rights fixed. Compare two humans and a human–AI team, each with and without a ready pair. Record handoff time, failures to execute, who waits, who receives review and who bears a mistaken decision. Identical handoff and worker reliability produce the same gain for both teams. A measured difference would tell us where AI matters.

**中文**  
真实机构怎样检验？固定案件和复核权，把人人、两站人机这两种团队都各做有对与无对。记录交接时间、执行错误、谁等待、谁能送审、谁承担误判损失。如果交接和可靠性一样，两种团队的量子增益也一样。测到差异之后，才知道 AI 究竟改变了哪一环。

*Describe this as a proposed field comparison. / 明确说明这是待开展的现场比较。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-19"></a>

## 19 · What would a quantum pair be worth to your team?

**8:33–9:00** · Field test and discussion / 现场检验与讨论

**English**  
Return to the customer. Schelling taught us to ask which plan people can coordinate on; Aumann, whose advice they will follow. AI changes who can execute a decision and how quickly. Entanglement changes which joint outcomes separated desks can attain. Ronald Coase, the 1991 economics laureate, supplies our closing question: once we count the costs, which arrangement earns a place in this institution?

**中文**  
回到等答复的顾客。谢林问两个人能把行动协调到哪一套方案；奥曼问建议为何值得遵从。AI 改变谁能执行以及执行多快；纠缠改变两地分别行动时能达到哪些联合结果。1991 年诺贝尔经济学奖得主科斯留给我们的组织问题是：把所有成本算进去，哪种安排真正值得这家机构采用？

*Finish on the person waiting for a correct decision. / 以等待正确决定的顾客收束。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Ronald Coase, 1991 economics prize](https://www.chicagobooth.edu/faculty/nobel-laureates/ronald-coase) · [Schelling and Aumann, 2005 economics prize](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare)

<a id="slide-20"></a>

## 20 · When does sending one bit beat using a pair?

**Q&A** · Audience questions / 听众问答

**English**  
What if we buy a phone line? A sends its own warning bit. When it arrives before the deadline, B can choose the right joint answer every time. When it is late, use the best advance plan. With four equally likely cases, timely arrival on about 41.42 percent of calls ties a ready ideal pair. With the repository’s actual simulated claim mix, the tie falls to 38.02 percent. Both calculations assume equal costs and arrival independent of the clues. That gives the institution a number it can measure directly.

**中文**  
如果把钱花在电话上呢？甲只传自己看到的那一位。赶得上，乙就能选出一定得分的答案；迟到，双方按事先的备用计划做。四类案一样常见时，约 41.42% 的电话及时，就能与备好的理想纠缠对打平。换用项目存档中的模拟案件分布，打平点降到 38.02%。两种计算都假设费用相等，及时与否独立于线索。机构可以直接去量这个及时率。

*If asked about 25%, it belongs to the three-room task on slide 22. / 25% 属于第 22 页的三房会合题。*

[Econ 101](../../tutorials/econ-101.md#message-deadlines) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Three game trees / 三棵博弈树](../../tutorials/one-claim.md)

Sources / 出处 · [Yao (1979), communication complexity](https://doi.org/10.1145/800135.804414) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-21"></a>

## 21 · What if the offices can send one bit in time?

**Q&A** · Audience questions / 听众问答

**English**  
Could we just agree to give different answers? Yes, that wins today, but loses when neither desk sees a warning. Across the four equally likely cases, the best advance plan wins 75 percent. Now try calling. Suppose a message between two people arrives on time four times out of five: the team wins 95 percent. If an automated desk commits early and only one call in five gets through in time, messaging wins 80 percent. The ready pair wins 85.36 percent for either team. Speed up the AI’s handoff and calling wins again.

**中文**  
事先约好永远报不同的数，今天确实能赢，却会输掉双方都没警报的案子。四种线索一样常见，最好的事前计划赢 75%。再试试电话。假设两人交接时五次有四次赶上，发消息就能赢 95%。如果软件提早提交，五次交接只有一次赶上，发消息只能赢 80%。备好的理想纠缠对给两队的成功率都是 85.36%。把软件接口加快，发消息又会赢回来。及时率是用来讲机制的假设。

*Keep the case fixed and compare the two handoff deadlines. / 请听众固定案件，只改交接是否赶得上。*

[AI 101](../../tutorials/ai-101.md#when-quantum-helps) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-22"></a>

## 22 · Why do the robots meet only 3/8 of the time?

**Q&A** · Audience questions / 听众问答

**English**  
For a second illustration, picture two people in rooms one and two of a triangle. Both must move. They meet only if both choose room three. Here the local measurement directions are sixty degrees apart. Equal readings occur three quarters of the time. Equal includes both zero-zero and one-one. Each has half the probability; only one-one takes both people to room three. That is three eighths for these starting rooms. Averaging over all nine starts gives seven twelfths. Always state what was averaged.

**中文**  
换个画面。两个人在三角形的 1 号房和 2 号房，都必须走一步。唯一能会合的去处是 3 号房。两根测量轴差六十度，读数相同的机会是四分之三。可“相同”包括 00 和 11，机会各半；00 是擦肩而过，只有 11 都走向 3 号房。所以这一对起点会合的概率是八分之三。把全部九种起点平均，才是十二分之七。讲概率，一定说清分母是谁。

*Point first to both matching readouts and then to the single meeting leaf. / 先看两个相同读数，再看唯一的会合叶子。*

[Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/triangle.mp4)

Sources / 出处 · [Tucker et al. (2024), quantum-assisted rendezvous on graphs](https://arxiv.org/abs/2405.14951)

<a id="slide-23"></a>

## 23 · Does the pair’s gain depend on the worker?

**Q&A** · Audience questions / 听众问答

**English**  
Here is the direct comparison that could disprove the idea that an AI always makes a pair more valuable. A human at the first desk carries out the intended bit correctly 95 percent of the time. With an equally reliable second human, using the pair adds 8.39 percentage points of success. Put an AI at the second desk: at 80 percent reliability the gain shrinks; at 95 it is identical; at 99 it grows. These are deliberately chosen teaching examples. Which number belongs to your workplace is an open measurement question.

**中文**  
这张表给出一个能推翻“有 AI，纠缠一定更有用”的检验。甲站的人有 95% 的机会把该做的动作做对，乙站若是同样可靠的人，使用纠缠对让团队正确率增加 8.39 个百分点。只换乙站：AI 若为 80%，增益就缩小；若也为 95%，就一样；若为 99%，就增大。这里的数都是我们设来讲机制的。哪一种像你的机构，要去测才知道。

*Compare each row with the human–human baseline; these are gross percentage points. / 对照人人基线，单位是正确率的百分点。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-24"></a>

## 24 · What does each field already know?

**Q&A** · Audience questions / 听众问答

**English**  
What is the frontier we inherit? Economists studying recommendations ask which information a mediator sees and why people listen. Quantum researchers already showed when distant correlations can improve games or team decisions. Organizational researchers have randomized who works with whom and who may use AI. We borrow those methods and ask one further question. Once the employer pays for the resource and gives both teams the same right to challenge a decision, when would it choose to adopt? Our simulated answers can be tested against real deadlines, costs and errors.

**中文**  
前人的成果把我们送到了哪一步？经济学研究中介能知道什么、别人为何听建议；量子与控制研究已经知道某些分布式博弈可以从纠缠获益；组织科学家做现场实验，随机安排谁与谁合作、谁能用 AI。我们借用这些成熟方法，再追问：当机构得付账、两队都能申请复核，在哪些条件下它还愿意采用量子资源？答案可以由现实里的到达时间、成本和执行差错来检验。

*Use the bibliography and the three notebooks for questions after the talk. / 提问时可从文献和三份实验复算。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123) · [Brunner and Linden (2013), Bell correlations and Bayesian games](https://doi.org/10.1038/ncomms3057) · [Deshpande and Kulkarni (2026), binary decision teams](https://doi.org/10.1109/TCNS.2026.3682171) · [Dell’Acqua et al. (2026), human and AI teamwork](https://doi.org/10.1287/orsc.2025.20702)

<a id="slide-25"></a>

## 25 · What can I change in each open-source lab?

**Q&A** · Audience questions / 听众问答

**English**  
Where can you try it yourself? Start with a payoff table in Nashpy, or give one office more information in Gambit. Open the same decision tree in Game Theory Explorer and change what the second office can see. PennyLane lets you turn a measurement dial. Mesa lets you replace a worker under identical review rules. MuJoCo then moves two simulated robots according to an already recorded decision. Each tool answers a different question about that same decision.

**中文**  
想自己试，可以从熟悉的学科入手。用 Nashpy 改收益表，在 Gambit 给乙站一条新消息；在浏览器工具 Game Theory Explorer 打开博弈树，把乙本来分不清的节点拆开。用 PennyLane 转动测量方向，用 Mesa 在相同复核规则下换执行者。最后 MuJoCo 让两个模拟机器人把已经记录的动作演一遍。每种工具都在回答这件事的一个具体问题。

*Open the lab links and ask the audience to predict the result before changing a control. / 打开本页实验，先请听众猜，再调参数。*

[Worked case / 完整案例](../../tutorials/one-claim.md) · [AI 101 Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Nashpy, a Python library for two-player games](https://doi.org/10.21105/joss.00904) · [Gambit Project, finite games and PyGambit](https://www.gambit-project.org/) · [Game Theory Explorer browser editor and source](https://github.com/Martin-Antonov/GTE-ng) · [PennyLane qubit simulator](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Mesa 3 agent-based modeling](https://doi.org/10.21105/joss.07668) · [MuJoCo physics engine, open source](https://github.com/google-deepmind/mujoco) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md)

<a id="slide-26"></a>

## 26 · Which game-theoretic solution do we compute?

**Q&A** · Audience questions / 听众问答

**English**  
The solution is a team optimum for a common-payoff Bayesian game. Enumerating the 16 classical policies gives the team optimum. Nashpy checks whether unilateral deviations pay. A global optimizer is a Bayesian Nash equilibrium in the feasible strategy space; other equilibria can score less. Perfect Bayesian equilibrium would additionally specify beliefs and sequentially optimal actions. Aumann's correlated equilibrium tests whether each private recommendation is worth following; an entangled correlation alone does not establish that. With identical desk preferences the best score is Pareto efficient for the desks. Applicant fairness is a separate outcome.

**中文**  
我们的解是共同收益贝叶斯博弈的团队最优。枚举 16 格求最优，再用 Nashpy 单独检查偏离。若达到全局最优，允许的任何单边改动都无法获利，因此在给定策略空间内也是贝叶斯纳什均衡；只稳定却可能低效。完美贝叶斯均衡还要给出各信息集上的信念与序贯最优。奥曼的相关均衡则检验收到指令后愿不愿服从。纠缠读数本身不能证明这点。两站同收益时最优点对两站帕累托有效；申请人是否公平要看其结果。

*Use the same optimization question for each resource menu. / 有无粒子分别求同一个优化问题。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Radner (1962), Team Decision Problems](https://doi.org/10.1214/aoms/1177704455) · [Fudenberg & Tirole (1991), perfect Bayesian equilibrium](https://doi.org/10.1016/0022-0531(91)90155-W) · [Aumann (1974), correlated strategies](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann and Morris (2016), information structures](https://doi.org/10.3982/TE1808) · [Anufriev et al. (2026), recommendation design](https://doi.org/10.1093/ej/ueag123)

<a id="slide-27"></a>

## 27 · What does the workload–accuracy frontier show?

**Q&A** · Audience questions / 听众问答

**English**  
Read a point on one curve as a promise to the applicant and a demand on the review office. At a fixed fraction reviewed, the higher curve answers more cases correctly. At a 90 percent accuracy target, move horizontally: an ideal ready pair reduces the required referral share by 27.79 percentage points. At full review the two meet. This frontier holds for a type-independent referral lottery. Prices enter net value separately.

**中文**  
曲线上的一个点既代表给申请人的服务水平，也代表专家办公室要接多少案。同一复核比例，曲线越高，办对越多；把目标定在 90%，横着读，两种方案所需复核率相差 27.79 个百分点。若全部送审，两条线在同一位专家的 96% 处相遇。这是随机分配复核的教学前沿，采购价另计入净收益。

*Fix workload to compare vertically, then fix accuracy to compare horizontally. / 定工作量竖着比，定准确率横着比。*

[Team optimum and proofs / 团队最优与证明](../../tutorials/adoption-theory.md) · [Econ lab](../../tutorials/notebooks/econ-101.ipynb) · [Welfare lab](../../tutorials/notebooks/ai-101.ipynb)

Sources / 出处 · [Welfare comparisons and exact frontiers](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/adoption-theory.md#welfare) · [Worked case and open-source solver](https://github.com/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/one-claim.md) · [Archived outcomes and resource use](https://github.com/sunshineluyao/Q-CoTrust/blob/main/results/camera_ready_sensitivity/seed_metrics.csv)
