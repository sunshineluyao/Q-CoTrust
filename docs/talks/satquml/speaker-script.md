# Bilingual speaker script · 中英逐页讲稿

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University

The 15-slide main talk is paced for about nine minutes in one language. Slides 16–18 are optional answers. / 主讲共 15 页，单语约 9 分钟；16–18 页供问答。

[Slides and films](README.md) · [Printable script](Q-CoTrust-SaTQuML-Speaker-Script.pdf)

<a id="slide-1"></a>

## 01 · Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark

**0:00–0:40**

**English**  
Imagine one claim reaches two desks. At A, you are a human analyst who spots a warning. At B, an AI service sees no warning. Both must commit before your message arrives. The team wins if the two actions fit the combined evidence. I’m Luyao Zhang from Duke Kunshan University. Would giving the two desks an entangled pair in advance help? And would it help just as much if another person sat at B?

**中文**  
想象同一件核查案分给两站。你是甲站的审核员，发现了一个警报。乙站的 AI 没看到警报。你的消息还没送到，两站就要各自提交。两步合起来符合双方的证据，全队才算答对。我是昆山杜克大学的 Luyao Zhang。假如事前给两站一对纠缠粒子，各拿一半，能帮上忙吗？把乙站换成另一个人，它还能帮上同样的忙吗？

*Point to the private warning and the other desk. / 指给听众看，警报只出现在甲站。*

[Econ 101](../../tutorials/econ-101.md#private-clues) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/opening.mp4)

<a id="slide-2"></a>

## 02 · How do two desks coordinate on a claim?

**0:40–1:15**

**English**  
Schelling asked where two people who lose each other would both think to meet. A familiar landmark can settle that. Aumann asked when each player would voluntarily follow advice from a shared device. Now add two fresh clues. If neither desk sees a warning, the outputs must match. If either desk sees one, they must differ. An advance lottery can coordinate the desks, but it cannot depend on clues that have yet to arrive.

**中文**  
谢林问过，两个走散的人会不约而同地去哪里碰头？一个熟悉的地标就可能管用。奥曼问，双方各自收到建议后，什么时候都愿意照办？我们的核查案多了一步。两边都没警报，就要报相同的数；只要一边有警报，就要报不同的数。事先抽签能让两人配合，但抽签那一刻，两条新线索都还没出现。

*Point to the two outputs when the scoring rule changes. / 指着两站的输出，讲清什么时候要相同、什么时候要不同。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/econ.mp4)

<a id="slide-3"></a>

## 03 · What is a distributed human–AI system?

**1:15–1:40**

**English**  
Here is a distributed human–AI system. You commit at A. Software commits at B. Each sees only the local flag, and both actions count. Before the case, two physical readers received one qubit each from the same pair. Each flag sets its local reader. You and the AI act on the readings. Neither reading reveals the distant flag. A second human at B could do exactly this.

**中文**  
这就是分布式人机系统。甲站由你提交，乙站由软件提交。各看一条线索，两边做完才一起计分。案子来之前，两台测量仪已经各拿到同一对粒子中的一个。本地警报决定这台仪器怎么测。你和 AI 各按本地读数行动，谁也读不出对方的警报。乙站换成另一个人，照样能做。

*Play the clip. Follow one flag into its own reader. / 播放动画，沿一条线索指到它在本站使用的测量仪。*

[AI 101](../../tutorials/ai-101.md#human-ai) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/human-ai-claim.mp4)

<a id="slide-4"></a>

## 04 · What do two desks decide about one claim?

**1:40–2:10**

**English**  
Watch this one claim. Desk A sees one, meaning a warning. Desk B sees zero. The rule asks for different outputs whenever either desk sees a warning. In the replay A returns zero and B returns one. Find that cell in the table. The team earns two points in total. If both had returned one, the same claim would have lost 2.10 points. We can score the case after both have acted.

**中文**  
看动画里的这一案。甲看到 1，表示有警报；乙看到 0。只要一边有警报，两边就要报不同的数。画面里甲报 0、乙报 1，对应收益表右上角，全队一共得 2 分。如果两人都报 1，就会走到右下角，全队扣 2.10 分。只有等两边做完，才知道落在哪一格。

*Follow the GitHub replay into the +2.00 cell. / 沿动画看向表格右上角的 +2.00。*

[Econ 101](../../tutorials/econ-101.md#private-clues) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Slide clip](../../../media/tutorials/claim-round.mp4)

<a id="slide-5"></a>

## 05 · How does one case reach a decision?

**2:10–2:45**

**English**  
Before the flags arrive, the institution can agree on how to route cases. The desks can use their advance plan, use a ready pair, or refer an eligible case to an expert. The expert takes over. For this high-risk case worth two points, assume review succeeds 96 percent of the time and costs half a point. Weight the possible gain and loss by their probabilities, then deduct that fee. The expected net score is 1.336.

**中文**  
线索到来之前，机构可以约好哪些案件走哪条路。可以按原计划各自执行，可以用一对已经备好的粒子，也可以让专家接手符合条件的案件。眼前这件高风险案值 2 分。假设复核有 96% 的机会答对、费用是 0.50 分，那么得分和失分按概率加权，再扣一次复核费，平均每案得到 1.336 分。

*Trace the review branch to the worked calculation. / 沿右侧复核分支读到下方算式。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-6"></a>

## 06 · What does measuring one qubit tell us?

**2:45–3:10**

**English**  
Start with one qubit. Zero and one label the two outcomes of the standard measurement. The arrow shows the state we prepared. The bars show the probabilities of those two outcomes. Alpha and beta are amplitudes. Square their magnitudes to get probabilities. When the arrow reaches the plus state on the equator, the bars are equal. One measurement still gives just one bit.

**中文**  
先看一个量子比特。标准测量只会读出 0 或 1。箭头表示制备好的状态，两根柱子表示读到这两个数的概率。希腊字母 α、β 叫概率幅，取模再平方才是概率。箭头转到赤道上这个加态时，两根柱子一样高。测一次，还是只得到一个数。

*Follow the arrow, then the bars. / 先指箭头，再指两根等高的柱子。*

[Quantum 101](../../tutorials/quantum-101.md#qubit) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/qubit.mp4)

<a id="slide-7"></a>

## 07 · How do two qubits become an entangled Bell pair?

**3:10–3:40**

**English**  
Now prepare two qubits together. Both start at zero. The Hadamard gate on A gives equal amplitudes to zero-zero and one-zero. The controlled flip changes one-zero into one-one. We have made a Bell pair. The pair has a definite joint state, but no pair of separate pure states describes it. If both desks measure in the standard basis, their readings always match. Each desk alone still sees a fair bit.

**中文**  
把两个量子比特放在一起制备，起初都是 0。先对甲做 H 门，00 和 10 的概率幅相等。再做一次受控翻转，把 10 变成 11。得到的就是贝尔对。整体状态写得出来，却拆不成甲和乙两个单独的纯态。各拿一半，用标准基测，两个读数总相同；单看任一站，0 和 1 仍各占一半。

*Point to H, then the controlled flip. A longer answer can credit Aspect, Clauser and Zeilinger for the entangled-photon experiments honored in 2022. / 先指 H 门，再指受控翻转。若有时间，可提到阿斯佩、克劳泽和蔡林格获 2022 年物理学奖的纠缠光子实验。*

[Quantum 101](../../tutorials/quantum-101.md#pair) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/bell.mp4)

<a id="slide-8"></a>

## 08 · How do local measurements change the team’s odds?

**3:40–4:15**

**English**  
Return to our claim. A sees a warning and sets its instrument at ninety degrees. B sees no warning and sets its instrument at minus forty-five. The arrows now show instrument settings. Their separation is 135 degrees. For this Bell pair, in this plane, the chance of matching is one plus the cosine of that angle, divided by two. The chance of differing is therefore about 85.4 percent. B still sees a fair bit and cannot read A’s warning.

**中文**  
回到刚才的案子。甲有警报，把仪器设在 90 度；乙没警报，设在负 45 度。这里箭头表示仪器朝向。两轴相差 135 度。对这个贝尔态，在图中平面内，读数相同的概率是“一加夹角的余弦，再除以二”。取它的补数，两人报不同的概率约为 85.4%。乙自己看到的 0 和 1 仍各半，所以读不出甲的警报。

*Hold on the final axes before giving the percentage. / 等两根轴停住，再报概率。*

[Quantum 101](../../tutorials/quantum-101.md#games) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/measurement.mp4)

<a id="slide-9"></a>

## 09 · When does a human–AI team gain from entanglement?

**4:15–4:48**

**English**  
Does AI make entanglement more useful? Hold the case fixed. A ready pair wins 85.36 percent for either team. Suppose a message reaches two people on time in eighty percent of cases. Trying the message wins ninety-five percent. Now suppose an AI commits before a queued handoff usually arrives. At twenty percent on time, messaging wins only eighty percent. The pair leads by 5.36 points. Speed up that same AI’s handoff and messaging wins again. These timings are examples.

**中文**  
有 AI，纠缠就更有用吗？用同一批案子来比。理想纠缠对给两种团队的成功率都是 85.36%。假设两人交接，八成消息能赶上，尝试发消息的成功率就是 95%。换成有排队接口的 AI，它到点就提交，只有两成消息赶上；发消息的成功率降到 80%，纠缠领先 5.36 个百分点。给同一个 AI 换上快接口，发消息又赢了。这里的及时率都是假设值。

*Compare the two human–AI rows, then match the rows with 80% on-time delivery. / 先比两行人机团队，再对照消息及时率同为 80% 的两行。*

[AI 101](../../tutorials/ai-101.md#when-quantum-helps) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-10"></a>

## 10 · Who executes the plan, and when can an expert step in?

**4:48–5:28**

**English**  
In the animation, the proposed answers are zero and one. If one worker flips its answer by mistake, we lose this case. Each desk can choose a person or an AI to execute. The benchmark changes three things separately. A changes the coordination rule. I supplies pairs of varying availability and quality. T checks what is usable, provides a fallback and allows expert review. Three on-or-off switches give eight arrangements. The Mesa notebook lets you change staffing and review on the same simulated cases.

**中文**  
动画里原本该报 0、1。如果有一位执行者出错，把自己的位翻过来，这一案就丢分。每站都可以派人或 AI。基准把三件事分别打开或关闭。A 改变协调规则，I 提供数量和质量会波动的纠缠对，T 负责把关、回退和复核。三个开关共有八种组合。在 Mesa 实验里，你可以让同一批模拟案件改用另一种人机分工，再看得分。

*Point to the flipped bit, then A, I and T. / 先指被翻转的位，再指三个开关。*

[AI 101](../../tutorials/ai-101.md#system) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Slide clip](../../../media/tutorials/ai.mp4)

<a id="slide-11"></a>

## 11 · With equal review rights, the net gain is near zero

**5:28–6:06**

**English**  
Each dot is the full system’s extra net value per task. We compare three simulated tasks under the same conditions across thirty paired runs. Against a classical team without safeguards, the gain is 0.076. Give that team the same safeguards and review rights, and the difference falls to minus 0.003. Its 95 percent interval runs from minus 0.009 to plus 0.003. Either team could lead at these prices. Against an ideal correlation with the same safeguards, the full system gives up 0.024 points.

**中文**  
每个点表示，完整系统比对照方案每案多得多少净分。三种模拟任务使用三十组配对随机条件。对方没有保障机制时，完整系统每案多 0.076 分。让对方也能把关、回退、送审，差值变成负 0.003。95% 区间从负 0.009 到正 0.003，跨过零。在这些价格和权利下，谁领先仍不确定。第三行与同样有保障的理想关联方案比较，完整系统少 0.024 分。

*Point to the first dot and the middle interval crossing zero. / 指第一行的点，再指中间跨零的区间。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-12"></a>

## 12 · The price of a pair can reverse the decision

**6:06–6:50**

**English**  
Now change the prices. Each column gives the fee per consumed pair. Each row gives the expert’s fee. Start at the top left, where review costs half a point and pairs are free. The full system leads. Stay in that row and move to a pair fee of 0.055. The classical team now leads. Across the eighteen price combinations, five favor the full system, six leave the sign uncertain and seven favor the classical team. Those are counts of the tested prices.

**中文**  
现在调价格。每一列是用掉一对粒子的收费，每一行是专家复核费。看左上角：复核花 0.50 分，粒子免费，完整系统领先。沿这一行向右走到粒子价格 0.055，领先者就换成经典队了。十八组价格里，五组完整系统领先，六组难分高下，七组经典队领先。这数的是测试过的价格组合。

*Trace the 0.50 row from 0.000 to 0.055. / 横读复核费 0.50 这一行。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-13"></a>

## 13 · A better joint plan can change whom it pays to hire

**6:50–7:36**

**English**  
A better joint plan can also change whom it pays to hire. Keep B’s reliability at eighty percent. At A, a human is more reliable than the AI but costs five hundredths of a point extra. Under the classical plan, AI gives the higher net score, 0.590. Under the pair plan, the human gives the higher score, 0.639 before the pair fee. The gap is 0.049. Charge exactly that much for the pair and the two best arrangements tie. These worker accuracies are teaching assumptions.

**中文**  
协调得更好，会不会连“该派谁”都变了？把乙的可靠率固定在 80%。甲站的人比 AI 更可靠，但每案要多花 0.05 分。经典路线选 AI 最划算，净得 0.590。纠缠路线选人最划算，扣粒子费之前得 0.639。两者相差 0.049，所以粒子恰好收 0.049 时打平。这些人和 AI 的可靠率都是算例设定。

*Read the best cell in each row, then subtract. / 各取一行的最优格，再相减。*

[AI 101](../../tutorials/ai-101.md#staffing) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-14"></a>

## 14 · How could a claims team test this in practice?

**7:36–8:18**

**English**  
What would it take to learn whether this applies to a real claims operation? Record when each desk gets its evidence and whether a message or a usable pair arrives in time. Keep track of who executes each decision and who actually reaches a reviewer. Then count the reviewer’s time and the cost of a wrong decision to the people affected. Those measurements connect investment in research infrastructure with the question of accountable institutions.

**中文**  
到了真实的核查部门，要记哪些数据才能检验这个结果？先记两站何时拿到证据、消息和可用粒子有没有赶上截止时间。再记每案由谁执行，有多少本来符合条件的人真正得到复核。最后算专家花的时间，以及判断错了以后是谁承担代价。这就把研究基础设施的投入和机构问责联系起来了。

*Use the two SDG targets to distinguish capacity and accountability. / 对照两项可持续发展目标讲投入和问责。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-15"></a>

## 15 · What would a quantum pair be worth to your team?

**8:18–9:00**

**English**  
My invitation is to bring one decision with a real deadline. Tell us when the evidence arrives, who can ask for review, and what one error costs. We can then compare a timely message, a pair, and an expert on the same cases. The middle code takes you to the talk, the films and the three notebooks for repository collaborators. The archive is on the left. If your team has a case where its preferred option changes, I’d love to hear what changed it. Thank you.

**中文**  
我想邀请大家带来一个确实有截止时间的决定。告诉我们证据什么时候到，谁有权申请复核，错一次要付出多少代价。我们就能在同一批案件上比一比，发消息、用粒子和请专家各值多少。中间的二维码通往合作者可访问的报告、动画和三本实验手册，左边是复现档案。如果你的团队遇到过“条件一变，就该换方案”的案例，我很想听听究竟是什么变了。谢谢。

*Point to the central tutorial code, then pause for questions. / 指中间的教程二维码，然后停下来听提问。*

[AI 101](../../tutorials/ai-101.md#evidence) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb)

<a id="slide-16"></a>

## 16 · When does sending one bit beat using a pair?

**Q&A**

**English**  
Here is the arithmetic behind slide nine. Call the fraction of messages arriving by the deadline q. On those cases B receives A’s flag and can always choose correctly. When the message arrives late, A reports zero and B reports one. That fallback wins three quarters. The average is 0.75 plus 0.25 times q. It ties a ready ideal pair when q is 41.42 percent. Two humans get the same cutoff. The triangle has its own scoring rule and a different cutoff, twenty-five percent.

**中文**  
第九页怎么算的？用 q 表示能赶上截止时间的消息占比。赶上了，乙收到甲的标记，两条线索齐了，每次都能答对。没赶上，甲照旧报 0，乙报 1，四类中答对三类。平均成功率就是 0.75 加 0.25 乘 q。q 等于 41.42% 时，与已备好的理想纠缠对打平。两个人也是这个门槛。三间房另有一套判分规则，它的门槛是 25%。

*Use the two-task comparison in the Econ notebook. / 在 Econ 笔记本里对照两个打平点。*

[Econ 101](../../tutorials/econ-101.md#message-deadlines) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

<a id="slide-17"></a>

## 17 · When can a shared pair beat a classical lottery?

**Q&A**

**English**  
Can a Bell pair give correlated advice? Yes. For an Aumann correlated equilibrium there is a further question. Given the instruction I receive, would I improve my expected payoff by deviating alone? In this uniform-clue game every fixed advance plan misses at least one clue pair. Mixing such plans cannot exceed three quarters. A Bell pair lets the local clue select a measurement and reaches 85.36 percent. A mediator that sees both clues and can send timely tailored advice can achieve full success. That mediator has extra information and communication.

**中文**  
贝尔对能产生相关建议吗？能。要称为奥曼的相关均衡，还要再问：我收到自己的建议后，单方面改选会不会赚更多？在这道等概率线索题里，任何一套事前经典计划都至少错一类，抽签混合也最多答对四分之三。贝尔对允许各站按本地线索选测量方式，可达 85.36%。若中介能先看到两条线索、再及时传建议，甚至可以次次答对；它多用了信息和通信。

*Point to all four columns when explaining the bound. / 解释上限时指向全部四种线索。*

[Econ 101](../../tutorials/econ-101.md#advice) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb)

<a id="slide-18"></a>

## 18 · Why do the robots meet only 3/8 of the time?

**Q&A**

**English**  
Why do we sometimes say three eighths? This is the three-room meeting game. Start A in room one and B in room two. Both must move. A zero sends A to two and B to one. They pass. Two ones send both to room three. Their local axes are sixty degrees apart. The chance of equal readouts is three quarters, split equally between zero-zero and one-one. Only one-one meets, so this start wins three eighths. Across all nine starts the pair wins seven twelfths. The best advance classical plan wins five ninths. A timely bit reaches two thirds. With the late fallback, it ties the pair at 25 percent on-time delivery.

**中文**  
为什么有时又说八分之三？这次是三间房会合。甲从 1 号房出发，乙从 2 号房出发，两人都必须走一步。都读到 0 时，甲去 2、乙去 1，只是擦肩而过。都读到 1 时，两人才会同去 3 号房。两根测量轴差 60 度，读数相同的概率是四分之三，由 00 和 11 平分。只有 11 算赢，所以这个起点的会合率是八分之三。全部九种起点平均，理想纠缠对是十二分之七，最好的经典事前计划是九分之五。一位消息若准时可达三分之二；迟到就用备用方案，及时率 25% 时与纠缠方案打平。

*Follow 00 and 11 separately, then read the nine-start average. / 分别追踪 00 和 11，最后看九种起点的平均。*

[Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) · [Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Slide clip](../../../media/tutorials/triangle.mp4)

