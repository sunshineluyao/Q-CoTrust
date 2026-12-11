# When does a shared pair earn its price? / 何时用纠缠对处理，何时请专家？

A customer disputes a duplicate charge. The merchant’s office has the receipt; the payment platform has the transaction record. Each can commit a local action before the new evidence can be pooled. They may follow an advance plan, try to send a bit, use one ready certified pair or, on an eligible claim, ask a person to review the whole file. The application's internal two-bit score is a stylized coordination task. The human reviewer, the human local worker and the person waiting for the decision have different roles.

一位顾客在等一笔疑似重复扣款的核查结果。商户端握有收据，平台端握有交易记录。各有私人线索，各要在截止前提交本地动作。AI 可以执行这一步，疑难案可以由专家接管。机构要比较的是：两站使用合格纠缠对在本地解决，和事前约定、及时消息、符合资格的人工复核，哪条可行路径对这案最有价值？这是经济场景的教学映射，项目实验使用合成任务和模拟执行者。[Game trees and software labs / 博弈树与软件](one-claim.md) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G)

<a id="team101"></a>

## What rule should we agree on before a customer arrives? / 客户来之前，两站该约好什么规则？

A customer disputes a duplicate charge. Desk A can read the merchant receipt; desk B can read the platform ledger. Each can check its own record. Neither can see the other record before committing to a local decision. In the teaching game 1 means a warning in the local record and 0 means the record was checked and clear. The grader, who scores completed cases, can use both records. A **team** shares an objective, **Bayesian** means we give possible records probabilities before they arrive, and **decentralized** means the two resulting actions must each respect the local information available. Roy Radner formalized team decisions with different information and a common payoff. John Harsanyi (1994 economics laureate) explained games with private information; fellow laureate John Nash asked whether either player could benefit by changing alone. [Radner (1962), *Annals of Mathematical Statistics*](https://doi.org/10.1214/aoms/1177704455) · [Harsanyi's Nobel lecture](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Nash’s Nobel biography](https://www.nobelprize.org/prizes/economic-sciences/1994/nash/facts/)

把两人看成一队，是因为双方都希望该案的共同净分最高。把它称为“贝叶斯”，是因为签收前不知道具体案件，只知道各类案件出现的概率。要选的是一份完整预案：我查到警报怎么办，没查到怎么办。事后知道四个事实的评分者，不等于事前能够向两端发指令的中介。

| Symbol / 符号 | Meaning / 含义 |
| --- | --- |
| $x,y\in\{0,1\}$ | Private flags in A's and B's own records. / 两站分别知道的本地警报。 |
| $\mu(x,y)$ | Prior probability of that pair of flags; $1/4$ per pair in this exercise. / 该类案件事前出现的概率。 |
| $a,b\in\{0,1\}$ | Local actions. A rule $f=(f(0),f(1))$ tells A which $a$ to choose for either flag; $k$ does the same for B. / 动作和对两种本地观察分别如何行动的完整策略。 |
| $q_\pi(a,b\mid x,y)$ | Probability of the two actions under the feasible plan $\pi$. / 给定两条本地记录，这份预案产生某种联合行动的概率。 |
| $u(a,b,x,y)$ | Common gross score, e.g. +2 for the required parity and −2.10 otherwise. / 这案两人共享的毛分。 |
| $C(\pi)$ | Expected cost per case of resources actually used, including review and pair fees. / 采用这份规则每案平均耗费的资源。 |
| $g,\Pi_g$ | Resource menu and its feasible team policies. $g=C$ permits classical local plans and shared randomness; $g=Q$ also permits a ready quantum pair under the same other rights. / 资源条件及其可实施策略集合。 |

$$J(\pi)=\sum_{x,y}\mu(x,y)\sum_{a,b}q_\pi(a,b\mid x,y)\,u(a,b,x,y)-C(\pi),\qquad
\pi_g^*\in\arg\max_{\pi\in\Pi_g}J(\pi),\quad J_g^*=J(\pi_g^*).$$

Read the sums from the inside: once the flags are fixed, average over the four possible action pairs. Then average those values across cases, and subtract average resource costs. The star denotes the highest value achievable with those resources. For a routed policy, $u$ scores the final disposition, including the review outcome; the local-action formula above is the no-referral branch. / 先在一种案件内按行动概率算平均，再给每种案件按发生概率加权，最后扣资源费。星号表示能做到的最高分。

**Pseudocode / 伪代码** (binary local decisions, no message).
```text
List the four local maps: 00, 01, 10, 11 (actions for a clear flag and a warning).
For each of the 16 pairs of maps:
    Apply A's map only to x, B's only to y.
    Average the shared score over the four cases using their prior probabilities.
Take the largest cell. A unilateral-deviation check compares its row and column alternatives.
For a ready pair, solve the two-input XOR game and check the proposed measurements.
Price each feasible route, including eligible human review. Keep the highest expected net score.
```

The **Econ Colab** forms the whole 4×4 Bayesian strategy matrix in NumPy, maximizes the worst-type score with SciPy/HiGHS, and checks a maximizing cell with Nashpy's best-response routine. Nashpy is a two-player noncooperative game library. In this example NumPy computes the team maximum, SciPy/HiGHS solves the worst-type linear program, and Nashpy only checks whether either desk benefits by deviating. The **Quantum Colab** uses PennyLane to construct and measure an attaining Bell circuit. The independent toqito XOR-game solver computes the classical and quantum bounds in the [worked example](one-claim.md); a circuit attaining a score by itself only proves achievability. The **AI Colab** uses Mesa to evaluate a specified institutional policy and a separate exact calculator to price the small menu and plot its workload frontier. Training a simulated policy supplies an achieved value; optimality of the general learned system is unverified. [Econ lab](notebooks/econ-101.ipynb) · [Quantum lab](notebooks/quantum-101.ipynb) · [AI lab](notebooks/ai-101.ipynb) · [Nashpy software paper](https://doi.org/10.21105/joss.00904) · [toqito XORGame](https://toqito.readthedocs.io/en/latest/autoapi/toqito/nonlocal_games/xor_game/index.html)

**Where the frontier research begins.** Robert Aumann (2005 economics laureate) formalized the incentive to obey advice. Anufriev, Duffy, Panchenko & Young (2026, *The Economic Journal*) experimentally ask people to design recommendations for robot decision makers. Brunner & Linden (2013, *Nature Communications*) connect Bell correlations and Bayesian games; Deshpande & Kulkarni (2026, *IEEE Transactions on Control of Network Systems*) identify binary-team structures that can benefit from entanglement. Q-CoTrust adds local human/AI execution, resource prices, and a matched review option to ask which implementable coordination arrangement pays. / 诺奖理论交代私有信息和激励，当代研究分别说明建议设计与量子团队的边界。这里再问机构真要用时，一对粒子与一次专家复核谁更值。[Aumann (1974)](https://doi.org/10.1016/0304-4068(74)90037-8) · [Anufriev et al. (2026)](https://doi.org/10.1093/ej/ueag123) · [Brunner & Linden (2013)](https://doi.org/10.1038/ncomms3057) · [Deshpande & Kulkarni (2026)](https://doi.org/10.1109/TCNS.2026.3682171)


## Method: the best feasible alternative / 方法：和同案最好的可行备选比

Let $V$ be the gain from a correct outcome, $L$ the magnitude of the loss from a mistake, and $B=V+L$ the value of turning one failure into a success. For a route $j$, let $p_j$ be the chance the **executed joint decision** meets the scoring rule, and $c_j$ its expected cost. For risk-neutral scoring,
$$U_j=Vp_j-L(1-p_j)-c_j=Bp_j-L-c_j.$$
Let $M$ be the largest expected net score among feasible conventional options. The institution can choose its local plan, attempt a message with an agreed late fallback, or use eligible review. Routing uses only information available to that decision maker at that time. A ready certified pair yields executed success $p_Q$, incurs other costs $k$, and costs $c_P$ when used. It strictly beats **all** conventional options exactly when
$$c_P < Bp_Q-L-k-M.$$
Equality is a tie. If no pair is ready, the team selects from the conventional options. If using the last pair today sacrifices future opportunities, add that opportunity cost to $k$. A better circuit raises $p_Q$; a better phone line or reviewer can raise $M$.

$V$ 是做对所得，$L$ 是做错所失，$B$ 是一次“从错变对”值多少；$M$ 是本案最好的常规选项已经能挣的净分。先扣掉其他成本，再减去 $M$，剩下的才是机构愿为一对粒子付的最高价格。库存紧张时，还要把留给下一案的价值算进去。该比较在同一时限、信息、用工和复核权下成立。

## General theorem: price an entire policy / 一般定理：为整套团队策略定价

A policy $\pi$ is a full set of rules specifying actions, staffing, communication, referral and stock use at every information set. Let $\Pi_C,\Pi_Q$ be finite feasible policy sets for the classical and pair-enabled teams. For a fixed policy, let $b_\pi$ be expected value after costs other than review and pair use, and $n_{\pi P},n_{\pi R}$ expected numbers of consumed pairs and reviews per case. Assume additive, linear prices; fixed-policy outcome and use distributions do not change under simple repricing; classical policies consume zero pairs. For $g=C,Q$,
$$J_g^*(c_P,c_R)=\max_{\pi\in\Pi_g}\{b_\pi-c_P n_{\pi P}-c_R n_{\pi R}\},\qquad \Delta=J_Q^*-J_C^*.$$
If no zero-pair policy in the quantum menu beats $J_C^*$, a consuming policy strictly beats the classical team precisely when its price lies below
$$\bar c_P(c_R)=\max_{\pi\in\Pi_Q:\ n_{\pi P}>0}\frac{b_\pi-c_Rn_{\pi R}-J_C^*(c_R)}{n_{\pi P}}.$$
If there is no consuming policy the threshold is $-\infty$. A mixture of fixed policies only averages their values. Rearranging the strict inequality for each consuming policy and taking the largest cutoff proves the result. If the pair-enabled team can freely copy every classical policy, its optimized option value is nonnegative. Separately trained policies may underperform their comparators.

$J^*$ 表示在给定价格下可行的最好政策值。$b$ 为尚未扣粒子费与复核费的净分，$n_P,n_R$ 为平均每案用对数和复核数。证明只需让每套耗对策略与最佳经典策略比较，再取可接受的最高单价。这是有限策略、线性按量计费、固定策略的结果分布不随重新定价而改变时的结论。实测学习算法找到的策略值可另行核验。[Model and implementation](../METHOD_CARD.md) · [Archived policy comparisons](../../results/camera_ready_sensitivity/summary.csv)

### Result 1. What happens when pairs get cheaper? / 子结论一：降粒价

At fixed review cost, the optimized advantage is weakly decreasing and convex in pair price. Within a region with a unique active optimum, $\partial\Delta/\partial c_P=-n^*_{QP}$. Lowering the price by 0.01 saves 0.002 per case for a frozen team using 0.20 pairs per case. A team using none saves zero. Each policy value is affine in price and their maximum has these properties. Fixed capacity, stocked quality and access to alternatives are part of the comparison. A changed supply contract may also change those quantities.

单价下降只给真正用到的对省钱，经典方案从不用对。固定一套策略按新价重算，省下的钱恰是降幅乘以耗量；允许重新择优后，这条关系分段成立。在策略切换点读两侧斜率。

### Result 2. Why can review prices work in either direction? / 子结论二：复核费影响谁

Where both optimal policies are locally fixed, $\partial\Delta/\partial c_R=n^*_{CR}-n^*_{QR}$. Both teams pay the same posted price; the one using fewer reviews gains relatively from a price increase. A dip can arise if the pair-enabled team uses more reviews below a policy switch and fewer above it. A flat review-use difference gives a flat difference under frozen-policy repricing. This is a conditional mechanism and does not predict which confidence intervals include zero.

复核涨价时，两方都要付，决定方向的是谁用得更多。对固定政策，这是精确的重标价恒等式；对最优政策，它在没有换策略的小区间内成立。若低价区量子队更常复核、高价区量子队较少复核，重新择优的相对收益可以先降后升。复核率是否真的反转、转折是否精确，是另外要用数据检验的问题。实测网格在每个价格重新训练，有抽样不确定性。

### What does 96% mean? / 96% 到底是谁的成功率？

$h=\Pr(\text{reviewer returns a correct terminal outcome}\mid\text{eligible high-risk case actually referred})$. It is a synthetic **review-branch input**. Each submitted case draws a simulated success against this probability. Review use is a separate fraction of **all** cases. In the benchmark, high risk and value at least 1.5 are required. The reviewer takes over that case. Its expected net score is $U_R=Bh-L-c_R$. In a one-case comparison at fixed executed pair accuracy and other costs, the local pair beats review if
$$c_R>B(h-p_Q)+k+c_P.$$
Raising $h$ by 0.01 raises expert value by $0.01B$. If expert review uniquely sets $M$, it lowers the reservation price for a pair by the same amount. If another conventional route strictly sets $M$, a small increase in $h$ leaves that cutoff unchanged until the best alternative switches. In an adaptive learning system changing $h$ can also change the policy. [Simulator’s review draw](../../src/qcotrust/benchmark.py) · [Review eligibility and costs](../METHOD_CARD.md)

教学例：正确得 2 分，错误扣 2.10 分，故 $B=4.10$。假定四类线索等概率、执行完美、来不及发消息、粒子已认证、粒价 0.055、其他成本为零。经典事前计划赢 75%；一对理想粒子赢 85.36%。当 $h=0.96$，复核费约 **0.4914 分**时，专家与本地用对刚好打平。费为 0.30 时专家净得 1.536，超过本地用对的 1.3446；费为 0.50 时专家净得 1.336，本地用对略高，这一案可以留在两站处理。若专家正确率提高 1 个百分点，他的预期净值增加 0.041 分。这是演示预算权衡的例子，同一机构仍可把其他案件交给专家。量子测量只能协调局部行动，材料本身的真假仍须由案件的证据和评分规则判断。

## Results: hold the pair price fixed / 实验：固定粒价读同一列

In the released simulations below, three adapters are averaged within each paired seed, then results are averaged across 30 seeds. Each policy was retrained at its prices. At **zero per-pair price** and $h=0.96$, examine the full system (111) minus the classical team with equal safeguards (001). Gross minus resource cost equals net. Percentages in the referral column use all cases as their denominator.

| Review fee | Gross score difference | Resource-cost difference | Net difference [pointwise 95% paired interval] | Cases sent to review, full / classical |
| ---: | ---: | ---: | --- | ---: |
| 0.50 | +0.01507 | +0.00500 | **+0.01007** [+0.00515, +0.01500] | 25.52% / 25.31% |
| 0.95 | +0.00062 | −0.00463 | **+0.00525** [−0.00112, +0.01200] | 22.19% / 23.42% |
| 1.40 | +0.00496 | −0.01059 | **+0.01555** [+0.00792, +0.02260] | 14.99% / 16.26% |

低费时两队送审比例非常接近，量子队稍多付资源费，但其毛收益增加足以补回。中费时两队毛收益几乎一样，少花的钱带来小的正点估计，区间含零。高费时完整系统的总资源成本平均少 0.01059，复核率也低一些。成本包含所有实际资源，不能把整笔差值都归给少送审。粒价若是 0.10 或 0.20，三种复核费下都由经典队领先。[Archived intervals](../../results/camera_ready_sensitivity/summary.csv) · [Seed-level outcomes and use](../../results/camera_ready_sensitivity/seed_metrics.csv)

**Test the shape directly / 直接检验中间是否更低。** For an exploratory paired check at zero pair fee, take each seed’s average of the low- and high-review-fee gains and subtract its middle-fee gain. The mean is **+0.00756** with a percentile interval **[−0.00013,+0.01547]** (20,000 paired resamples, generator seed 20261211). Low minus middle is +0.00481 [−0.00152,+0.01118]; high minus middle is +0.01030 [−0.00010,+0.02089]. The within-cell intervals and this across-price contrast answer different questions. This exploratory grid does not establish a general U-shape.

在复核费 0.95、粒价 0.055 的独立质量扫描中，复核质量依次设为 50%、70%、85%、96%、100%，五个“完整减经典”净分差的逐格区间均跨零。提高 $h$ 提高一次专家复核本身的预期价值；整套重训练系统能领先多少，还取决于谁被送审及其他可行路径。[Review-quality sweep](../../results/camera_ready_sensitivity/summary.csv)

Run the shape check from the repository root. / 在仓库根目录用现有数据复算。

```python
import numpy as np
import pandas as pd

data = pd.read_csv("results/camera_ready_sensitivity/seed_metrics.csv")
grid = data.query("suite == 'cost_grid' and pair_cost == 0 and review_quality == 0.96")
by_seed = grid.pivot_table(index="seed", columns=["method", "review_cost"],
                           values="net_utility", aggfunc="mean")
gain = by_seed["qcot_ait"] - by_seed["qcot_t"]
curvature = (gain[0.50] + gain[1.40]) / 2 - gain[0.95]
rng = np.random.default_rng(20261211)
resampled = rng.choice(curvature.to_numpy(), size=(20_000, len(curvature)))
print(curvature.mean(), np.quantile(resampled.mean(axis=1), [.025, .975]))
```

## Return to economics / 回到经济学

Schelling asks which plan each side can expect the other to follow. Aumann adds the signal source and the incentive to obey. AI adds a delegable local executor whose latency, reliability and cost can be measured. A shared pair expands the feasible conditional joint strategies under separated information. Coase’s organizational question is which feasible arrangement pays after execution, communication and review costs. The two technologies enter different parts of the same decision. An institution can measure whether local handling improves and whether some eligible referrals can be spared under equal rights. [Schelling and Aumann](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Aumann (1974)](https://doi.org/10.1016/0304-4068(74)90037-8) · [Coase](https://www.chicagobooth.edu/faculty/nobel-laureates/ronald-coase) · [Interactive Mesa and review exercises](notebooks/ai-101.ipynb)

## Which game-theoretic solution is this? / 解概念、效率与公平

The two desks form a **decentralized Bayesian team with a common payoff**. Before knowing the case, choose policies $\pi=(\pi_A,\pi_B)$ that map each permitted local observation to an action, subject to the deadline and the institutional rules. Bayesian means that the team averages over a specified distribution of private observations. If $U$ is the single score for an executed case after costs, the team-optimal attainable value for resource menu $g$ is $J_g^*=\max_{\pi\in\Pi_g}\mathbb E[U(\pi)]$. Both desks value this same $J_g^*$. Their utilities are recorded twice in a game tree only to show that they share preferences; the score is counted once. Quantum advantage in adoption means $J_Q^*>J_C^*$ under matched feasible alternatives. The reported training comparison substitutes achieved policy values for ideal optima. [Radner, *Team Decision Problems* (1962)](https://doi.org/10.1214/aoms/1177704455) · [Collaborative Bayesian games](https://st.ewi.tudelft.nl/~mtjspaan/publications/b2hd-Oliehoek11arxiv.html)

- **Bayesian Nash.** If the global common-payoff maximum has been attained and the relevant unilateral policy changes are feasible, no desk can gain by changing its part alone. Otherwise that change would raise the team's joint objective. Other equilibria can be inefficient. This implication does not certify that a trained policy has converged. / 全局团队最优在允许的单边偏离下自然稳定；单边稳定本身却不足以保证团队最优。
- **Aumann correlated equilibrium.** For a type-aware recommendation, a player who knows its local type $x_i$ and receives recommendation $s_i$ should prefer following it to any allowed deviation $d_i(x_i,s_i)$ in conditional expected utility (on positive-probability events). A public coin or a Bell pair can correlate readings. To claim equilibrium one must also specify the information and allowed deviations and test obedience. Quantum measurements can permit additional measurement deviations if that is the game being modeled. [Aumann (1974)](https://doi.org/10.1016/0304-4068(74)90037-8) · [Bergemann & Morris (2016)](https://doi.org/10.3982/TE1808)
- **Cooperative solution concepts.** Coalition values, division of surplus, core membership and Shapley values require a coalition model. Here the two parties already share a goal. / 案例在给定团队中选策略，没有为每个可能联盟另估价值或分配剩余。
- **Efficiency and fairness.** Feasible desk payoff vectors have the form $(J,J)$. Their highest attainable vector $(J_g^*,J_g^*)$ is Pareto efficient *within that resource menu*. This model estimates neither a customer–institution Pareto frontier nor distributive fairness. Compare review eligibility on equal terms, then independently measure access, waits, error losses and how those differ by group. / 所得是给定信息和资源下的团队净效率。要谈申请人之间的公平，需要额外的群体结果、权重或约束。

The baseline information sets are $I_A=(x,\text{public context})$ and $I_B=(y,\text{public context})$. Here $x,y$ denote what each desk can read in its **own** record. Zero means the local record was checked and no warning was found. A missing file would require its own observation and assumptions. The party controlling the gate sees only permitted public context, never both private flags in the baseline. The Bell outcome is another local bit, which sends no distant evidence. A paid timely message changes the information structure as a separate comparator. / “看到本地警报”是本地已有证据；“能否跨站及时核对”属于通信成本与时限。这两件事位于决策树不同位置。

**Perfect Bayesian equilibrium (PBE) / 完美贝叶斯均衡。** A PBE consists of a strategy and a system of beliefs at information sets. Actions must be sequentially rational given those beliefs, with beliefs obtained by Bayes' rule wherever it applies. Here the local choices are simultaneous in information terms. A referral is an institutional option, and the reviewed case is resolved by a fixed stochastic rule. Drawing the gate and a reviewer in a tree does not introduce a strategic reviewer's incentives. We have specified neither off-path beliefs nor a sequential-rationality test for the learned gate. A model in which a reviewer chooses effort or a desk strategically discloses a record would require those additions. / 复核者按给定概率完成案件；目前没有隐藏努力、战略性隐瞒或相应的路径外信念估计。因此主解概念是团队最优。 [Fudenberg & Tirole (1991), *Perfect Bayesian equilibrium and sequential equilibrium*](https://doi.org/10.1016/0022-0531(91)90155-W)

<a id="welfare"></a>

## Who gains, and how much expert work is saved? / 谁受益，要多少人工复核？

Evaluate both menus on the same four equally likely record types. The following **teaching bound** assumes perfect execution, a ready ideal pair, no timely message, identical review access, and a public review lottery independent of the two private records. The lottery refers a fraction $r$ of eligible cases; assume all cases in this example are eligible. Let $p_C=0.75$ and $p_Q=(1+1/\sqrt{2})/2$. Let $h=0.96$ be the expert's chance of resolving a referred case correctly.

| Criterion | Without a pair | With the pair available | Interpretation |
| --- | ---: | ---: | --- |
| Best gross success without referral | 75.00% | 85.36% | Average coordination success over the four equally common types. |
| Best worst-type success without referral | 75.00% | 85.36% | For each menu, the best possible minimum over the four record types. |
| Best-to-worst type gap at these equalized policies | 0 pp | 0 pp | Level improves while the equality gap stays at zero. |
| Correct cases with 25% sent to the same expert | 80.25% | 88.02% | Compare equal expert workload. |
| Smallest referral share for at least 90% correct | 71.43% | 43.63% | A reduction of 27.79 percentage points under the teaching assumptions. |

**Why the group result is exact.** A deterministic classical rule that loses on only one type is achievable for each of the four possible losing types. Mix these four rules equally, using shared randomness, and all four types succeed with probability 3/4. The Bell strategy in the Quantum 101 achieves the same 85.36% on each type. In either menu a minimum cannot exceed the uniform mean; the optimal uniform means are bounded by these two values. These constructions therefore maximize worst-type success as well as mean success. A fixed classical rule can also reach the same 75% mean with one type never succeeding. Reporting only the average would hide that choice. A common fair output flip may be added to make local marginals fair; this alone says nothing about customer welfare. [Four-setting game and exact bounds](one-claim.md) · [Brunner & Linden (2013)](https://doi.org/10.1038/ncomms3057)

![Accuracy against the fraction of cases reviewed, with and without a ready pair. At 90% accuracy the two workloads are 43.63% and 71.43%.](figures/review-workload-frontier.png)

**Accuracy–workload Pareto frontier.** At a fixed $r$, let $S_g(r)$ be the highest attainable probability of a correct joint decision. Then $S_g(r)=(1-r)p_g+rh$. The institution values fewer referrals and the applicant values a correct resolution. For $h>p_g$, increasing accuracy above $p_g$ requires more expert work. Every point $(r,S_g(r))$ on this line is undominated under these two objectives within the stated menu. The two lines meet at full referral. At the same $r<1$, their vertical gap is $(1-r)(p_Q-p_C)$. For target $t\le h$, the least referral share is $\max\{0,(t-p_g)/(h-p_g)\}$. This is an accuracy/workload outcome frontier; the monetary pair fee enters the **separate net-value calculation** below. Targeted review based on public case risk, expert error differences by type, and finite stock lead to other feasible sets.

如果只给甲乙两站重复记同一个净分，帕累托前沿就只有各自资源条件下的最高点 $(J_g^*,J_g^*)$。更有经济意义的第二张图把**申请人希望案件办对**和**机构希望节约专家时间**分为两个目标。把复核比例固定为四分之一，比较谁能办对更多；把正确率固定为九成，再比较谁需要请专家办更少的案件。这一前沿只对上述复核菜单成立。四类本地记录的最差组指标衡量案件类型之间的服务差异，人口群体的公平仍需受影响人群的分组结果、获得复核的机会、误判代价和等待时间。

**What was observed in the released runs? / 在已运行的模拟中发生了什么？** At the default prices (pair 0.055, review 0.95), average equally across the three task adapters, then the 30 paired training seeds. With identical review rights, the trained classical team records **70.53%** correct, **23.42%** referred, **0.39245** net per case. The full team with pair access records **70.98%**, **23.39%**, **0.38930**. The full policy has higher point-estimate accuracy and very slightly less expert use, yet lower point-estimate net value. Across these three objectives neither of these two observed policies dominates the other. Two achieved policies do not identify their full attainable frontier. The paired net difference is −0.00315; its 95% interval includes zero. At these prices mean success by task for classical → full is 71.86 → 72.39% (ClaimVerify), 69.68 → 70.28% (GlobalTeam), and 70.03 → 70.28% (PublicResponse). The lowest task mean rises about 0.60 percentage points. These are descriptive point estimates for simulated tasks, not demographic categories or a test of statistical significance for that minimum. [Paired study results](../../results/camera_ready_sensitivity/seed_metrics.csv) · [Method and estimand](../METHOD_CARD.md) · [Interactive welfare lab](notebooks/ai-101.ipynb)

课堂小实验：先选择“固定事前策略”，看同样 75% 的均值怎样让一种案件每次都输；再改为“四种最优规则均匀抽签”，看最差组升到 75%。最后打开量子对，并把目标正确率设为 90%。记录省下的专家时间，然后提高粒价，观察按净分作出的采购决定是否也支持采用。每一步只改变一个可核对的因素。
