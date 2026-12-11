# Quantum 101 · What can two qubits do for a team? 两个量子比特能怎样帮团队配合？

**Quantum information asks which joint actions the same separated desks can physically produce.** Prepare one Bell pair in PennyLane, let each flag select a local axis, and measure. Compare the joint distribution with the classical game tree and the independent toqito XOR-game optimum. The payoffs, objective and reviewer remain the same. / 物理改变同一棵树各联合行动叶子的概率。本地知道什么、联合行动如何打分、谁有复核权仍由机构决定。 [Worked circuit and bounds](one-claim.md) · [2022 Nobel Prize in Physics](https://www.nobelprize.org/prizes/physics/2022/press-release/) · [Brunner & Linden, *Nature Communications*](https://doi.org/10.1038/ncomms3057) · [Deshpande & Kulkarni, *IEEE TCNS*, 2026](https://doi.org/10.1109/TCNS.2026.3682171)


[Course map / 导读](README.md) · [Econ 101 / 经济篇](econ-101.md) · [AI 101 / 人机篇](ai-101.md)

[Follow one claim through three game trees / 沿三棵博弈树核查同一案](one-claim.md) · [Matched staffing experiment / 人人与人机的配对实验](notebooks/ai-101.ipynb)

[Open the PennyLane Colab / 打开互动实验](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Notebook / 笔记本](notebooks/quantum-101.ipynb)

[Talk and bilingual speaker cues · slides 9–12, 27 / 演讲与逐页中英口播](../talks/satquml/README.md) · [Watch the lesson film / 观看本课动画](../../media/tutorials/Quantum-101.mp4)

Before either desk sees its private flag, give each desk one half of a specially prepared pair. When the flags arrive, each desk chooses a local measurement and records one bit. Each person’s list of bits looks like fair coin tosses. Lay the two lists side by side afterward and the chance that the bits match depends on both measurement settings. The claim-verification game rewards precisely a relation between bits. How large an effect can that have?

在两站看到各自的线索之前，先各发一个制备好的量子对的成员。线索来了，各站按自己的线索选择测量方式，记下 0 或 1。单看任何一站的记录，就像在掷公平硬币。事后把两份记录配对，却会发现“两位有多常相同”与双方的测量方式都有关。核查案奖励的正是两位之间的关系。这能改变多少得分机会？

| Questions / 导读 | What you will work out / 你能亲手算出什么 |
| --- | --- |
| [1 · What is a qubit? 什么是量子比特？](#qubit) | Read a state and a Bloch sphere. 看懂状态符号和布洛赫球。 |
| [2 · How can a pair be entangled? 两者怎样才算纠缠？](#pair) | Prepare a Bell pair and derive all four joint probabilities. 从制备到推导四种联合概率。 |
| [3 · Which probabilities earn a payoff? 哪些概率会变成收益？](#games) | Distinguish 3/4, 3/8 and 7/12, and solve the two-desk case. 分清这三个分数，再解两站核查案。 |

<a id="hundred"></a>

### Read two digits, then count a hundred trials / 先读两位，再数一百次

The first digit is the left desk’s reading, the second is the right desk’s reading. On slide 3, 01 would mean East then West. For the Bell pair, 01 means left reads 0 and right reads 1. With the same standard setting, only 00 and 11 occur, each with probability one half. A shared coin can reproduce these two outcomes at one setting. / 左右两位写的是两站读数。用同一标准设置，两边总相同，00、11 各一半。

On slide 11 keep the receipt warning and the ledger free of a warning. A correct XOR answer now requires different readings. For the prepared Bell state and the local settings used for this case, 01 and 10 together account for about **85 of every 100** in expectation. Matching readings miss the warning about **15 times**. Counts in a sampled batch vary. The benchmark’s best classical **75%** uses all four equally likely record types; always pressing different buttons would solve this one known type. / 第 11 页只重复一种案情。第 12 页才要求同一套本地策略面对全部四种等概率输入。

[Run the expected-versus-sampled comparison](notebooks/quantum-101.ipynb) · [Bell game, IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game)

<a id="qubit"></a>

## 1 · What does one measurement of one qubit tell us? 测一次量子比特能知道什么？

A classical **bit** is a written 0 or 1. A **qubit** is a quantum system with two basis states, for example two energy levels of an atom. A **basis** is a pair of distinguishable reference states for a measurement. We name the standard pair $|0\rangle$ and $|1\rangle$. The bracket $|\ \rangle$, pronounced “ket,” labels a state. The Greek letter $\psi$ (“psi”) names the state under discussion. For a **pure state**, the most specific quantum preparation, write

**比特**是记下来的 0 或 1。**量子比特**是可以用两个基态描述的量子系统，例如原子的两个能级。**基**是一组可由对应测量区分的参考态。标准的两个写作 $|0\rangle$ 和 $|1\rangle$。两边的竖线和尖括号合起来叫 ket，是写状态的记号。$\psi$ 读作 psi，是状态的名字。**纯态**表示已经给出了最完整的量子态描述：

$$
|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\qquad
|\alpha|^2+|\beta|^2=1.
$$

Here $\alpha$ (“alpha”) and $\beta$ (“beta”) are **amplitudes**, numbers that may have a phase. For a complex number $z$, $|z|$ is its magnitude. The **Born rule** says that measuring in this basis yields 0 with probability $|\alpha|^2$ and 1 with probability $|\beta|^2$. For $\alpha=\beta=1/\sqrt{2}$, both probabilities equal $1/2$. The positive square root $\sqrt{2}$ is the number whose square is 2. A single measurement gives one ordinary bit. Repeat the same preparation many times to estimate its probabilities. [Watrous, *Single systems*](#references)

$\alpha,\beta$ 读作 alpha、beta，是**概率幅**，可以带相位。对复数 $z$，$|z|$ 指它的大小，和包住状态的 ket 是两种不同的写法。**玻恩规则**说，按这个基测量时，出现 0、1 的概率分别是两个概率幅的模平方。$\sqrt{2}$ 是平方等于 2 的正数。若两幅都等于 $1/\sqrt{2}$，平方就都等于 $1/2$。一次只读出一个比特；要验证概率，须反复制备和测量。

![Bloch sphere with the Z axis vertical, X right, Y shown in projection, and a 60-degree measurement axis. A separate panel shows that either half of a Bell pair has a zero local Bloch vector.](figures/bloch-and-pair.svg)

*Reading the drawing / 读图。* A Bloch sphere is a map for **one** qubit. The north and south poles label $|0\rangle$ and $|1\rangle$. A point on the surface labels a pure state. The centre represents a maximally mixed qubit, equally likely to give either outcome on any axis. In the example we turn an axis from north toward $+X$ through $60^\circ$ in the $X$–$Z$ plane. The angle describes which test the device performs. 布洛赫球画**一个**量子比特。北极、南极是标准的两态；球面点表示纯态；球心表示完全混合态，沿任何轴测量都各半。我们只在 $X$–$Z$ 平面，从北极向 $+X$ 方向转动测量轴。标的角度是仪器的测量设定。

<details>
<summary>Why a half-angle appears / 为什么公式里出现一半的角度？</summary>

Call the measurement-axis angle $\theta$ (“theta”). The state that would certainly give result 0 on that axis has standard-basis coordinates $|0_\theta\rangle=\cos(\theta/2)|0\rangle+\sin(\theta/2)|1\rangle$. The orthogonal companion giving result 1 is $|1_\theta\rangle=-\sin(\theta/2)|0\rangle+\cos(\theta/2)|1\rangle$. Orthogonal means perfectly distinguishable by this measurement. Sine and cosine give the two coordinates of a unit circle. The half-angle makes a full pole-to-pole turn of $180^\circ$ map $|0\rangle$ to $|1\rangle$. At $60^\circ$, squaring the two coordinates gives $3/4$ and $1/4$. The formulas use Bloch-axis angles. In Python the angle unit is radians, with $\pi$ radians equal to $180^\circ$.

$\theta$（theta）是测量轴与北极方向的夹角。$|0_\theta\rangle,|1_\theta\rangle$ 是沿该轴测量时必定分别读出 0 或 1 的两个参考态，**正交**表示这次测量能把它们完全区分。正弦、余弦是单位圆上的两个坐标。为什么取半角？从北极转到南极是 $180^\circ$，参考态恰好要从 $|0\rangle$ 变成 $|1\rangle$，公式中用 $\cos90^\circ=0$、$\sin90^\circ=1$ 正好做到。代码使用弧度，$\pi$ 弧度等于 $180^\circ$。

</details>

<a id="pair"></a>

## 2 · What is entangled, and how do we calculate an outcome? 到底哪里纠缠？怎样算出测量结果？

**Build the pair.** $|00\rangle$ means A’s qubit is in $|0\rangle$ and B’s is in $|0\rangle$. The first digit always belongs to A. The four basis labels are 00, 01, 10, 11. Start with $|00\rangle$. Apply a **Hadamard gate** to A, which in this input changes $|0\rangle$ to $(|0\rangle+|1\rangle)/\sqrt2$. Then apply a **controlled-NOT gate** to the two qubits while they can interact. It flips B’s basis bit on the part with A equal to 1. The steps are

**怎样制备？** $|00\rangle$ 表示 A 和 B 的量子比特都处在 $|0\rangle$，第一位始终属于 A。两个比特共有 00、01、10、11 四个基标签。从 $|00\rangle$ 出发，先对 A 用 **Hadamard 门**，把它的 $|0\rangle$ 变成两个基态的等幅叠加。然后在两个比特还能相互作用时施加**受控非门**，在 A 为 1 的那一项翻转 B。得到：

$$
|00\rangle\ \longrightarrow\ (|00\rangle+|10\rangle)/\sqrt2\
\longrightarrow\ |\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2 .
$$

$\Phi^+$ (“Phi plus”) names this **Bell state**. A **product state** would allow a separate pure-state description for each qubit. To see why this pure pair cannot be split that way, suppose it had factors $(u|0\rangle+v|1\rangle)$ at A and $(s|0\rangle+t|1\rangle)$ at B. Their four joint amplitudes would be $us,ut,vs,vt$. Getting both $us$ and $vt$ nonzero requires all four factors to be nonzero. Then the unwanted $ut$ and $vs$ cannot vanish. This failure to factor is **entanglement** for a pure state. At either desk alone the state is maximally mixed, shown at the centre of its own Bloch ball. The full pair requires a joint state. [Watrous, *Multiple systems*](#references)

$\Phi^+$ 读作 Phi plus，是这一**贝尔态**的名字。若每个量子比特各有自己的纯态、合起来便是**乘积态**，它的四个概率幅就必须是 $us,ut,vs,vt$。这里 $u,v$ 是 A 的两幅，$s,t$ 是 B 的两幅。要让头尾的 $us,vt$ 都非零，四个因子都必须非零。可贝尔态偏偏要求中间的 $ut,vs$ 都为零，矛盾！一个纯态的两部分这样无法拆开，就是**纠缠**。单独看任一站，状态都对应本地球心；两个球心不足以说明整个两体的状态。

**What changes upon measurement?** Measuring A in the standard basis returns 0 or 1 with probability $1/2$. Conditioned on A obtaining 0, the pair after this ideal measurement is $|00\rangle$; conditioned on 1, it is $|11\rangle$. A person at B who has not received A’s result still predicts a fair bit. A classical device that hands out two copies of a coin toss also matches perfectly in the standard basis. A diagnostic is to measure both along $X$ instead. For $\Phi^+$ the results still always match. For a classical 50–50 mixture of $|00\rangle$ and $|11\rangle$, measuring both along $X$ gives independent fair bits and matches half the time. This comparison distinguishes those two preparations. Establishing a bound on **every** classical advance strategy requires several choices of local setting, as in the games below. [Bell, 1964; Watrous](#references)

**测量改变了什么？** 若 A 用标准基测得 0，则在已知该结果的条件下，测后两体处于 $|00\rangle$；测得 1 则处于 $|11\rangle$。B 没收到 A 的读数时，仍预测自己各有一半机会得到 0 或 1。装置事先给两人同一枚硬币的结果，也能在标准基模拟完全相同的读数。再把两边仪器都转到 $X$ 轴：$\Phi^+$ 仍次次相同，而随机各半制备 $|00\rangle$ 或 $|11\rangle$ 时，两边沿 $X$ 各读一个独立公平比特，只有一半相同。这项比较能区分这两种制备。若要超过所有经典事前策略的上限，就要像下文一样比较多个本地测量设置。

**Derive the two-bit probability.** Give A’s axis the angle $s$ and B’s the angle $t$ in the real $X$–$Z$ plane. In this calculation $s,t$ are angles. Put $\delta=s-t$ for their signed difference. A **projection** takes the overlap of the prepared state with the state corresponding to a particular readout. Write $\langle 0_s0_t|\Phi^+\rangle$ for the amplitude of reading 00. The two components of the Bell pair contribute before squaring. Using the basis in Question 1 gives

**推导联合概率。** 现在 $s,t$ 表示 A、B 在同一 $X$–$Z$ 平面的轴角，$\delta=s-t$ 是角差。**投影**是计算所制备的状态和某个读数对应的状态有多重合。$\langle 0_s0_t|\Phi^+\rangle$ 代表两边都读到 0 的概率幅。把第一问中基向量的两个坐标代入，贝尔态的两项先加起来，再平方：

$$
\langle 0_s0_t|\Phi^+\rangle=
\frac{\cos(s/2)\cos(t/2)+\sin(s/2)\sin(t/2)}{\sqrt2}
=\frac{\cos(\delta/2)}{\sqrt2}.
$$

The last step uses the cosine-of-a-difference identity. Squaring gives $P(00)=\tfrac12\cos^2(\delta/2)$. The same projection for 11 gives the same probability. For 01 or 10, the sine of the half-difference replaces the cosine, up to a sign that disappears when squared. The notation $P(ab\mid s,t)$ means “probability of A reading $a$ and B reading $b$, given these settings.” $\cos^2 z$ means $(\cos z)^2$.

最后一步用余弦差角公式。平方后得到 $P(00)=\tfrac12\cos^2(\delta/2)$。换 11 的基向量也得同一概率。换成 01 或 10，则概率幅中的余弦改为正弦，正负号在平方后消失。$P(ab\mid s,t)$ 的竖线读作“在两轴设为 $s,t$ 的条件下”，$a,b$ 各是一次测到的 0 或 1。$\cos^2 z$ 是把余弦值平方。

| Outcomes / 读数 | Probability **of each listed pair** / 每一种的概率 | At $\delta=60^\circ$ / 角差 60° |
| --- | --- | ---: |
| 00, 11 | $(1+\cos\delta)/4$ | 3/8 each / 各 3/8 |
| 01, 10 | $(1-\cos\delta)/4$ | 1/8 each / 各 1/8 |

Adding 00 and 11 gives $P(a=b\mid s,t)=\cos^2(\delta/2)$. Adding 01 and 11 gives $P(b=1\mid s,t)=(1-\cos\delta)/4+(1+\cos\delta)/4=1/2$ for **every** $s,t$. A cannot choose a local result to encode its flag. This is **no-signalling**. Changing the angle changes the joint score while leaving B’s local odds fixed. [Brunner & Linden, 2013](#references)

把 00 和 11 加起来，得到“两位相同”的概率。把 01 和 11 加起来，得到“B 单独读到 1”的概率；不论 A 把仪器怎么转，这个数都是 $1/2$。A 也不能指定自己测出什么来编码线索。这就是**不可传信**。角度可以改变两边合起来的得分概率，但 B 手里的比特仍然是公平的。

<details>
<summary>Can this serve as Aumann’s advice device? / 它算奥曼的相关装置吗？</summary>

It can supply correlated recommendations. With one fixed basis both desks can get the same fair bit, as with a public coin. With several private inputs, the comparison concerns the **whole family** of joint distributions over the possible input pairs. An advance classical lottery independent of the clues has the form

它可以提供相关建议。固定用同一标准基时，两人取得同一个公平比特，公共硬币也能做到。有多种私人输入时，要比较的是**一整组**规则能否同时实现。若经典装置在线索出现前抽签，且签与线索独立，其形式为：

$$
p_C(a,b\mid x,y)=\sum_{\lambda}\mu(\lambda)\,p_A(a\mid x,\lambda)\,p_B(b\mid y,\lambda).
$$

$p_C$ is the classical joint probability. The Greek letter $\lambda$ (“lambda”) denotes one draw specifying the local instructions, which may have private components. $\mu(\lambda)$ is its probability. $p_A,p_B$ are the local output probabilities given each clue and the relevant instructions. Multiplying combines the two local choices once the draw is fixed. The sum averages over draws. 其中 $\lambda$ 是一次抽签，可包含分别给两人的私人指令；$\mu$ 是该签的概率；$p_A,p_B$ 是依本地信息行动的概率。给定签后相乘，再把各签的结果加权相加，得到经典联合概率 $p_C$。

The quantum rule can be written $p_Q(a,b\mid x,y)=\mathrm{Tr}[\rho(M_{a\mid x}\otimes N_{b\mid y})]$. Here $\rho$ is the **density matrix**, a table representing the joint quantum state. $M_{a\mid x}$ and $N_{b\mid y}$ are the local measurement operators for those outcomes and settings. The tensor product $\otimes$ combines the two local tests. The trace $\mathrm{Tr}$ adds the diagonal entries of the resulting matrix and gives a probability. The explicit projection above performs this calculation for our pure Bell pair.

在量子式中，$p_Q$ 是量子联合概率；$\rho$ 是描述两体状态的**密度矩阵**；$M,N$ 分别表示本站在给定线索下检测相应结果的测量算子；$\otimes$（张量积）把两项本地测试组合起来；$\mathrm{Tr}$（迹）把所得矩阵的对角元素相加，得到概率。前面的投影推导就是这条公式在纯贝尔态上的具体计算。

An input-aware mediator who receives both clues and can reply before the deadline can sample the desired distribution directly. Equilibrium remains a separate question about incentives to follow each recommendation given one’s own clue. With conflicting payoffs or a different menu of deviations, check those incentives again. 若中介能先收齐线索再及时回复，就能直接按所需分布给建议。要称为均衡，还须结合各自线索检验双方是否愿意照办。若收益冲突或允许的偏离方式改变，这个检验也随之改变。[Obedience inequality / 服从条件](econ-101.md#advice) · [Brunner & Linden, 2013](#references)

</details>

<a id="games"></a>

## 3 · Why does a changed probability help coordination? 改变哪个概率，团队才会得分？

### Return to the same claim / 回到同一件核查案

The clues select the angles. For the equally likely binary flags and perfect execution in Econ 101, set A’s axes for flags 0,1 to $0^\circ,90^\circ$ and B’s to $-45^\circ,-135^\circ$. Call the axes selected by $x,y$ respectively $s_x,t_y$. For **match** payoffs use $(1+\cos(s_x-t_y))/2$. For **differ** payoffs use $(1-\cos(s_x-t_y))/2$. [Brunner & Linden, 2013; Watrous, *CHSH game*](#references)

让线索选择轴，而不是选择读数。沿用经济篇的教学版，四类线索等概率，执行没有差错。A 遇到 0、1 分别设 $0^\circ,90^\circ$，B 遇到 0、1 分别设 $-45^\circ,-135^\circ$。以 $s_x,t_y$ 表示对应轴。奖励相同时取相同概率，奖励不同时取其补数。

| Flags / 线索 | Axis difference $s_x-t_y$ / 角差 | To win / 要求 | Chance / 成功率 |
| --- | ---: | --- | --- |
| 00 | 45° | Match / 同 | $(1+1/\sqrt2)/2$ |
| 01 | 135° | Differ / 异 | $(1+1/\sqrt2)/2$ |
| 10 | 135° | Differ / 异 | $(1+1/\sqrt2)/2$ |
| 11 | 225° | Differ / 异 | $(1+1/\sqrt2)/2$ |

All four cases win with probability about **85.36%**. The best classical advance device wins **75%**. This OR-parity game is the CHSH game (named for Clauser, Horne, Shimony and Holt) after local bit relabelling. With a success worth $D$ more than a failure, the extra gross value here is $D[(1+1/\sqrt2)/2-3/4]\approx0.1036D$. The payoff entries and clue frequencies stayed fixed. What changed was how often the team reached a winning cell. The benchmark’s measured net values include different clue frequencies, execution errors and costs. [Study-specific weighted bounds](../../results/camera_ready_sensitivity/weighted_game_bounds.csv)

四种情形都约有 **85.36%** 的机会赢，经典事前随机装置最多 **75%**。经过各站本地重新标记比特，这就是以四位物理学家名字命名的 CHSH 游戏。设成功比分错多值 $D$ 分，理想方案就多得约 $0.1036D$ 分毛收益。给分表和线索频率都未变，变化的是落入赢的格子的概率。研究中的净收益还受实际设定的线索频率、执行差错和价格影响。

### Why do the slides say 3/8 for two different rooms? 为什么不同房间会得出 3/8？

Try the same claim with a human analyst at A and an AI service at B. Compare a queued handoff with a fast interface, and rerun either timing with two human workers. / 保持核查案不变，将乙站交给 AI，比较排队接口与快接口；再把同样的时限给两名人工执行者。[Worked human–AI comparison / 人机对照算例](ai-101.md#when-quantum-helps)

<a id="triangle-rooms"></a>

Keep the same Bell preparation. Now the [triangle scoring rule](econ-101.md#private-clues) rewards meeting after one move. Room 1 selects $0^\circ$, room 2 selects $60^\circ$, room 3 selects $120^\circ$ at either site. The bit 0 means “take the lower exit” and 1 means “take the higher exit.” Imagine A starts in 1, B in 2. Their only common destination is room 3. **Both need the higher exit**, so only readout **11** wins.

使用同一种贝尔态，换上[三间屋的判分规则](econ-101.md#private-clues)。两边在 1、2、3 号房时分别把测量轴设为 $0^\circ,60^\circ,120^\circ$。0 走较小出口，1 走较大出口。若 A 在 1 号房、B 在 2 号房，唯一共同目的地是 3 号房。两人**都必须走较大出口**，所以只有 **11** 能会合。

- $P(\text{same bits})=(1+\cos60^\circ)/2=(1+1/2)/2=3/4$. This counts **00 and 11**. 读数相同的概率是四分之三，包括两个结果。
- $P(\text{meet}\mid 1,2)=P(11)=(1+\cos60^\circ)/4=3/8$. The other matching readout, 00, sends A to 2 and B to 1. 两人同读 0 时只是对调房间；同读 1 才会一起到 3 号房。

| A,B starts / 起点 | Winning readout(s) / 能会合的读数 | Probability of meeting / 会合概率 |
| --- | --- | ---: |
| Same start / 同房出发 | 00 or 11, identical axes / 同轴，两种都行 | 1 |
| 1,2 or 2,1 | 11 / 都取大 | 3/8 |
| 2,3 or 3,2 | 00 / 都取小 | 3/8 |
| 1,3 or 3,1 | 01 or 10 respectively / 分别对应 01、10 | $(1-\cos120^\circ)/4=3/8$ |

There are nine equally likely ordered starts. Three are on the diagonal, six off it. So $P(\text{meet})=(3/9)\times1+(6/9)\times(3/8)=7/12$. The best classical no-message plan achieves $5/9$. The gain is **$1/36$**, or about 2.78 percentage points. At equal starts both strategies above always meet. A fixed classical plan may beat the pair on a particular off-diagonal start and lose on others. The comparison averages over all starts under the same information restrictions. [Tucker et al., 2024, §3.1](#references)

九种有顺序的起点组合等概率，三种同房、六种不同房。按照这两组加权，总会合率为 $7/12$。比经典无消息最优的 $5/9$ 多 **$1/36$**，约 2.78 个百分点。上面两种方案在同房出发时都会合。某一组不同房的起点上，固定经典计划也可能全赢；优势指的是相同限制下对全部起点取平均。

| Expected wins per 36 rounds / 每 36 局期望赢几次 | Same starts / 同房 | Different starts / 不同房 | Total / 合计 |
| --- | ---: | ---: | ---: |
| Both take the lower exit / 都走小出口 | 12 | 8 | **20** |
| Ready ideal Bell pair / 预分理想贝尔对 | 12 | 9 | **21** |
| A reports its intended destination on time / A 及时报告目的地 | 12 | 12 | **24** |

Across 36 rounds, expect 12 same-start rounds and 24 different-start rounds. Among different starts the lower-exit plan wins only for (2,3) and (3,2), two of six equally likely ordered pairs, giving $24\times2/6=8$. The pair wins $24\times3/8=9$ in expectation. 36 局中预计同房 12 局、不同房 24 局。不同房时，小出口计划只赢六种中的两种，期望赢 8 局；纠缠对每种都有 $3/8$ 的机会赢，期望赢 9 局。

### Where do the Nobel laureates in physics enter? 诺贝尔物理学奖得主做了什么？

John Bell (1964) derived a constraint on correlations obtainable from a local hidden-variable model. Here “local” means that a station can use its own setting and shared past information. Alain Aspect, John F. Clauser and Anton Zeilinger shared the **2022 Nobel Prize in Physics** for experiments with entangled photons, Bell-inequality violations and work establishing quantum information science. Their experiments explain why a pair can be a physical resource for correlations; the three-room task is a later protocol studied by Tucker and colleagues. [Bell, 1964; Royal Swedish Academy, 2022; Tucker et al., 2024](#references)

贝尔在 1964 年给出了限制，说明两个站点若只靠自己的测量设置与共同过去的变量，哪些相关性可以实现。阿斯佩、克劳泽和蔡林格因纠缠光子实验、验证违反贝尔不等式及开拓量子信息科学，共获 **2022 年诺贝尔物理学奖**。这些实验解释了为何物理上可以用一对量子系统来实现这样的相关性。三间屋的具体移动规则和数值来自后来 Tucker 等人的研究。

### Which Python simulator? / 选哪个 Python 框架？

For these two ideal qubits, start with **PennyLane**. Its Python circuit expresses the preparation, local axis rotations and ordered probabilities directly. Select **Qiskit Aer** when the research question shifts to hardware-specific gate errors or noisy circuit execution. The class notebook plots PennyLane outputs as you change the angles. The separate HTML animation evaluates the same closed-form law without installation. / 入门用 PennyLane，把制备、转轴和读数直接写成电路；研究具体设备的门噪声时，再用 Qiskit Aer。Colab 滑块逐次运行电路，独立网页则直接计算同一公式。

[Open PennyLane Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Offline interactive animation: download and open in a browser / 离线互动网页](bell-lab.html) · [Python circuit](../../scripts/bell_pennylane.py) · [PennyLane documentation](https://docs.pennylane.ai/en/stable/code/api/pennylane.devices.DefaultQubit.html) · [Qiskit Aer](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html)

### Try it / 动手算

```text
prepare Phi-plus, then distribute one qubit to each desk
at A: choose an axis from A’s clue, measure, return one bit
at B: choose an axis from B’s clue, measure, return one bit
after both decisions: combine the two bits to score this case
```

先制备、分发纠缠对。两站只按本地线索选轴、测量、返回一个比特。两边都交卷后才合起来打分。The Python lab calculates probabilities with NumPy state vectors and draws simulated rounds from the repository’s joint distribution on one CPU. A physical implementation would distribute entanglement in advance. [Install / 安装](README.md#lab) · [Runnable lab / 源码](../../scripts/coordination_101.py)

```bash
python scripts/coordination_101.py quantum --visibility 1 --trials 3600 --seed 17
python scripts/coordination_101.py quantum --visibility 0 --trials 3600 --seed 17
```

**Check yourself / 自测。** What would B see if A switched rooms? What happens when pair visibility is zero? 若 A 换房间，B 的本地记录会怎样？若纠缠对的可见度降到零呢？

<details><summary>Answers / 答案</summary>

B still sees a fair bit on every setting. **Visibility** $v$ is a noise parameter between 0 and 1 in the triangle model. It multiplies the ideal correlation by $v$. At $v=0$ the two output bits are independent and fair, giving overall meeting probability $1/3$. At $v=1$ it is $7/12$. Linear mixing gives $P(\text{meet})=1/3+v/4$ and the raw success rate exceeds $5/9$ only for $v>8/9$. The exact line and a finite random sample are printed separately. B 始终各半。此模型的可见度 $v$ 表示保留下来的理想相关强度，从 0 到 1。可见度为零时两位各自随机，会合率为 $1/3$；为 1 时是 $7/12$。毛成功率的门槛是 $v>8/9$，成本还要另算。[Repository probability rule / 仓库概率公式](../../src/qcotrust/rendezvous.py)

</details>

**Takeaway / 小结。** The state fixes the probabilities of outcomes for each pair of settings. Private clues choose the settings. A joint scoring rule can reward the resulting correlation while every local bit stays fair. 量子态给各组设置规定概率，私人线索决定如何设轴，联合判分规则把相关性变成收益。[Next: Does that gain survive worker errors, review and prices? 下一篇：扣掉执行差错、复核和价格后还值得吗？](ai-101.md)

<a id="references"></a>

## References / 参考文献

- Watrous, J. *Basics of Quantum Information*. IBM Quantum Learning. [Single systems](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information) · [Multiple systems and partial measurement](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/multiple-systems/quantum-information) · [CHSH game](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game)
- Bell, J. S. (1964). On the Einstein Podolsky Rosen paradox. *Physics Physique Fizika*, 1, 195–200. [DOI](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195)
- Royal Swedish Academy of Sciences (2022). *The Nobel Prize in Physics 2022*. [Official announcement](https://www.nobelprize.org/uploads/2022/10/press-physicsprize2022.pdf)
- Brunner, N., & Linden, N. (2013). Connection between Bell nonlocality and Bayesian game theory. *Nature Communications*, 4, 2057. [Publisher](https://www.nature.com/articles/ncomms3057)
- Tucker, J., Strange, P., Mironowicz, P., & Quintanilla, J. (2024). Quantum-assisted rendezvous on graphs: Explicit algorithms and quantum computer simulations. *New Journal of Physics*, 26, 093038. [Full text and equations](https://arxiv.org/html/2405.14951v3) · [DOI](https://doi.org/10.1088/1367-2630/ad78f8)
- Zhang, L. (2026). *Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark*. NeurIPS SaTQuML workshop. [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Pilot inputs](../../configs/robot_pilot_v1.json)

The circuit gives a local joint success probability. Hold that probability fixed and test how economic adoption changes with either price or expert success. 量子线路给出本地联合正确率。固定这个物理量，三条经济边界告诉我们哪些条件下值得用对。 [Three conditional regions / 三个条件区域](adoption-theory.md#slices)
