# When does a shared pair earn its price? / 何时用纠缠对处理，何时请专家？

A customer disputes a duplicate charge. The merchant’s office has the receipt; the payment platform has the transaction record. Each can commit a local action before the new evidence can be pooled. They may follow an advance plan, try to send a bit, use one ready certified pair or, on an eligible claim, ask a person to review the whole file. The application's internal two-bit score is a stylized coordination task. The human reviewer, the human local worker and the person waiting for the decision have different roles.

一位顾客在等一笔疑似重复扣款的核查结果。商户端握有收据，平台端握有交易记录。各有私人线索，各要在截止前提交本地动作。AI 可以执行这一步，疑难案可以由专家接管。机构要比较的是：两站使用合格纠缠对在本地解决，和事前约定、及时消息、符合资格的人工复核，哪条可行路径对这案最有价值？这是经济场景的教学映射，项目实验使用合成任务和模拟执行者。[Game trees and software labs / 博弈树与软件](one-claim.md) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G)

<a id="team101"></a>

## What rule should we agree on before a customer arrives? / 客户来之前，两站该约好什么规则？

A customer disputes a duplicate charge. Desk A can read the merchant receipt; desk B can read the platform ledger. Each can check its own record. Neither can see the other record before committing to a local decision. In the teaching game 1 means a warning in the local record and 0 means the record showed no warning. The grader, who scores completed cases, can use both records. A **team** shares an objective, **Bayesian** means we give possible records probabilities before they arrive, and **decentralized** means the two resulting actions must each respect the local information available. Roy Radner formalized team decisions with different information and a common payoff. John Harsanyi (1994 Nobel laureate in economics) explained games with private information; fellow laureate John Nash asked whether either player could benefit by changing alone. [Radner (1962), *Annals of Mathematical Statistics*](https://doi.org/10.1214/aoms/1177704455) · [Harsanyi's Nobel lecture in economics](https://www.nobelprize.org/prizes/economic-sciences/1994/harsanyi/lecture/) · [Nash’s Nobel biography](https://www.nobelprize.org/prizes/economic-sciences/1994/nash/facts/)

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

**Where the frontier research begins.** Robert Aumann (2005 Nobel laureate in economics) formalized the incentive to obey advice. Anufriev, Duffy, Panchenko & Young (2026, *The Economic Journal*) experimentally ask people to design recommendations for robot decision makers. Brunner & Linden (2013, *Nature Communications*) connect Bell correlations and Bayesian games; Deshpande & Kulkarni (2026, *IEEE Transactions on Control of Network Systems*) identify binary-team structures that can benefit from entanglement. Q-CoTrust adds local human/AI execution, resource prices, and a matched review option to ask which implementable coordination arrangement pays. / 诺贝尔经济学奖得主的理论交代私有信息和激励，当代研究分别说明建议设计与量子团队的边界。这里再问机构真要用时，一对粒子与一次专家复核谁更值。[Aumann (1974)](https://doi.org/10.1016/0304-4068(74)90037-8) · [Anufriev et al. (2026)](https://doi.org/10.1093/ej/ueag123) · [Brunner & Linden (2013)](https://doi.org/10.1038/ncomms3057) · [Deshpande & Kulkarni (2026)](https://doi.org/10.1109/TCNS.2026.3682171)


## Method: the best feasible alternative / 方法：和同案最好的可行备选比

Let $V$ be the gain from a correct outcome, $L$ the magnitude of the loss from a mistake, and $B=V+L$ the value of turning one failure into a success. For a route $j$, let $p_j$ be the chance the **executed joint decision** meets the scoring rule, and $c_j$ its expected cost. For risk-neutral scoring,
$$U_j=Vp_j-L(1-p_j)-c_j=Bp_j-L-c_j.$$
Let $M$ be the largest expected net score among feasible conventional options. The institution can choose its local plan, attempt a message with an agreed late fallback, or use eligible review. Routing uses only information available to that decision maker at that time. A ready certified pair yields executed success $p_Q$, incurs other costs $k$, and costs $c_P$ when used. It strictly beats **all** conventional options exactly when
$$c_P < Bp_Q-L-k-M.$$
Equality is a tie. If no pair is ready, the team selects from the conventional options. If using the last pair today sacrifices future opportunities, add that opportunity cost to $k$. A better circuit raises $p_Q$; a better phone line or reviewer can raise $M$.

$V$ 是做对所得，$L$ 是做错所失，$B$ 是一次“从错变对”值多少；$M$ 是本案最好的常规选项已经能挣的净分。先扣掉其他成本，再减去 $M$，剩下的才是机构愿为一对粒子付的最高价格。库存紧张时，还要把留给下一案的价值算进去。该比较在同一时限、信息、用工和复核权下成立。

<a id="region"></a>

## Theorem 1 · Where can a pair strictly improve outcomes? / 总定理：在哪个区域存在量子净优势？

The merchant checks its own receipt; the platform checks its own ledger. An organization chooses feasible local rules, executors and review before it knows the joint records. Let $c_P$ be the cost per pair consumed and $c_R$ the price per review. A policy $\pi$ earns expected base score $b_\pi$ after all other costs, uses $n_{\pi P}$ pairs and sends $n_{\pi R}$ cases to review per submitted case. The vector $\eta$ holds the case mix, availability, deadlines, local reliability and reviewer quality fixed. Let $\Pi_C$ be the conventional policies and $\Pi_Q$ the menu that also permits a pair. Assume finite menus, equal conventional rights, and additive per-use prices. For a **fixed** policy and $\eta$, repricing does not change its physical outcomes or consumption. Let $J_g^*$ be its menu’s best expected net value and $\Delta^*=J_Q^*-J_C^*$.

**Existence condition.** A strictly beneficial use of a pair exists if and only if there is at least one feasible policy $\pi\in\Pi_Q$ with $n_{\pi P}>0$ such that **for every** conventional policy $\rho\in\Pi_C$,
$$ n_{\pi P}c_P+(n_{\pi R}-n_{\rho R})c_R < b_\pi-b_\rho. $$
This is a union of intersections of half-planes at fixed $\eta$. The region can be empty. At fixed $c_R$ its slice is $0\le c_P<\tau(c_R,\eta)$, where
$$\tau=\max_{\pi\in\Pi_Q:n_{\pi P}>0}\frac{b_\pi-c_Rn_{\pi R}-J_C^*(c_R,\eta)}{n_{\pi P}}.$$
If the set is empty take $\tau=-\infty$. A nonnegative price with strict gain exists exactly when $\tau>0$. The feasible boundary gives a tie. **Proof.** Subtract a conventional policy's net score from a pair-consuming policy's net score. Each strict comparison gives a half-plane. One consuming policy must satisfy all comparisons; take the union over these candidates. Dividing by its positive consumption gives the price bound. Randomizing over these policies averages their values. [Radner, 1962](https://doi.org/10.1214/aoms/1177704455) · [Milgrom & Segal, 2002](https://doi.org/10.1111/1468-0262.00296) · [Brunner & Linden, 2013](https://doi.org/10.1038/ncomms3057)

两站付得起粒子还不够。必须至少有一套真正耗对、且尊重两端信息限制的策略，能够同时超过所有有相同复核权、用工权和时限的经典方案。严格大于才有净优势，等号表示打平，可行区域也可能为空。若使用粒子是可选项，最优团队总可退回经典策略；实际训练算法可能达不到这个最优值。

<a id="slices"></a>

### Three conditional theorems / 三个条件区域定理

The merchant and platform can handle an eligible case locally by a classical rule, use one ready pair locally, or pay for expert review. No message can reach the other site by the deadline. The three routes have the same other costs. Let $B>0$ be the value of turning one failure into one success, $p_C$ the best classical local success probability, $p_Q$ the executed pair route's success probability, and $h$ the expert's success probability **conditional on actual referral**. The three parameters of interest are the pair price $c_P\ge0$, review fee $c_R\ge0$ and $0\le h\le1$. Hold $B,p_C,p_Q$ fixed throughout. Define $D=B(p_Q-p_C)$, the pair's extra gross value over classical local handling.

先问两道题。用对能否胜过经典本地办理？需要 $c_P<D$。用对能否胜过送专家？需要 $c_P<c_R+B(p_Q-h)$。同一案件须同时满足两项。以下三个子定理对同一组不等式分别解一个未知量。每行只改变左列的量。

| Theorem / 变化的参数 | Hold fixed / 固定 | Exactly where strict advantage holds / 严格量子优势的区域 |
| --- | --- | --- |
| **1a · Pair price / 每对价格** | Review fee $c_R$, expert success $h$ | Let $P=\min\{D,c_R+B(p_Q-h)\}$. All $c_P\ge0$ with $c_P<P$. The interval is nonempty exactly if $D>0$ and $c_R>B(h-p_Q)$. 粒价同时低于两个可支付上限，才值得用对。 |
| **1b · Review fee / 每次复核费** | Pair price $c_P$, expert success $h$ | If $c_P\ge D$, the set is empty. Otherwise all $c_R\ge0$ with $c_R>R$, where $R=c_P+B(h-p_Q)$. $R<0$ includes zero, and $R=0$ excludes zero. 经典本地关过了以后，复核费超过这个门槛，才值得放弃送审。 |
| **1c · Expert success / 已送审案件的专家正确率** | Pair price $c_P$, review fee $c_R$ | If $c_P\ge D$, the set is empty. Otherwise all $h\in[0,1]$ with $h<H$, where $H=p_Q+(c_R-c_P)/B$. For $H>1$ the pair beats even a perfect expert; $H=1$ excludes 1. $H\le0$ gives no feasible success rate. 在两种价格下，专家正确率低于此界，用对有严格净优势。 |

**Proof / 证明。** Write the common failure loss as $L$. Subtract $Bp_C-L$ and $Bh-L-c_R$, in turn, from $Bp_Q-L-c_P$. Keeping both differences positive gives the three rows by elementary rearrangement. Equality on a binding comparison gives a tie. Outside the strict region optional access adds zero to the optimum because the team can still choose the best classical route. The third coordinate is the expert accuracy used in the experiments. If local pair accuracy itself is the unknown, the same comparison gives $p_Q>\max\{p_C+c_P/B,h+(c_P-c_R)/B\}$ at fixed prices and expert quality.

![Three conditional ranges through one case and a separate two-band review example. Green means a consuming policy strictly beats every classical alternative. Open endpoints exclude ties.](figures/conditional-adoption-slices.png)

**Read all three at the same claim.** Take $B=4.10$, $p_C=.75$ and $p_Q=(1+1/\sqrt{2})/2$. Start at $(c_P,c_R,h)=(.055,.50,.96)$. In row 1a the price ceiling is about $.063569$; changing only the price to $.10$ loses the advantage. In row 1b the review floor is about $.491431$; changing only the review fee to $.30$ loses it. In row 1c the expert ceiling is about $.962090$; changing only expert success to $1$ loses it. Calculations use the unrounded boundaries. / 从同一个点出发，每次只改一个数就能跨出优势区。$96\%$ 指已经送到专家手上的高风险案件中专家办对的概率。

**How to test one of the three hypotheses / 判定伪代码**

~~~text
D ← B × (pair local success − classical local success)
For the chosen two fixed inputs, return the remaining parameter values:
    pair price     → all nonnegative prices below min(D, review fee + B × (pair success − expert success))
    review fee     → empty if pair price ≥ D, else all nonnegative fees above pair price + B × (expert success − pair success)
    expert success → empty if pair price ≥ D, else all probabilities below pair success + (review fee − pair price) / B
~~~

**When different teams refer different cases / 多种送审策略。** Keep $c_P,h$ fixed. For one pair-using policy $\pi$ and conventional plan $\rho$, write $d=b_\pi-b_\rho-c_Pn_{\pi P}$ and $m=n_{\pi R}-n_{\rho R}$. Keep review fees $r\ge0$ satisfying $mr<d$. Positive $m$ gives an upper bound, negative $m$ a lower bound, and zero requires $d>0$. Intersect over classical competitors and take the union over pair-using policies. At $c_P=.05$ and fixed $h$, suppose one classical policy scores $1-.40r$ and the two consuming policies score $1.16-.60r$ and $.685-.10r$. Direct comparison gives $[0,.80)\cup(1.05,\infty)$. Between the bands the classical option is optimal, including ties at the two endpoints. The low-fee route reviews more cases than the classical team; the high-fee route reviews fewer. 这是两个分离的优势区的构造例。下方 90 格训练结果另行检验所选算法是否出现这种形状。

With a finite menu the general pair-price ceiling remains $\tau(c_R,\eta)$ above. For the general success slice, let each policy's score and resource use depend on $h$ and keep the $h$ values where a consuming policy beats every conventional policy. With terminal review and fixed per-policy consumption, a base score $a_\pi+s_\pi h$ gives the comparison $(s_\pi-s_\rho)h>a_\rho-a_\pi+c_Pn_{\pi P}+c_R(n_{\pi R}-n_{\rho R})$. A positive coefficient gives a lower bound, a negative coefficient an upper bound, and zero requires the right side to be negative. Intersection over alternatives followed by union over consuming policies gives intervals clipped to $[0,1]$. If review results change future behavior, evaluate the full dependence on $h$. A single cutoff requires the assumptions above. [Team decision theory](https://doi.org/10.1214/aoms/1177704455) · [Bell correlations in Bayesian games](https://www.nature.com/articles/ncomms3057) · [Policy-envelope derivatives](https://doi.org/10.1111/1468-0262.00296)


![The permissible pair price lies below the selected curve; the left and right panels use different executed pair success probabilities.](figures/exact-adoption-region.png)

**One case, six price/quality combinations / 一案六种条件。** Take $V=2$, $L=2.10$, $B=4.10$, four equally frequent private types, perfect local execution and no timely message. Column five is the gain from **using** a pair over the best conventional alternative. A team free to decline the pair takes the positive part. These are normalized score units rather than market prices.

| Pair price | Review fee | Expert success $h$ | Pair success $p_Q$ | Signed margin | Best route |
| ---: | ---: | ---: | ---: | ---: | --- |
| .055 | .30 | .85 | .85355 | +.25957 | Local pair / 本地用对 |
| .055 | .30 | .96 | .85355 | −.19143 | Expert / 送审 |
| .055 | .50 | .96 | .85355 | +.00857 | Local pair |
| .200 | .50 | .96 | .85355 | −.13643 | Expert |
| .055 | .95 | .96 | .80052 | +.15213 | Local pair |
| .055 | .95 | .96 | .74749 | −.06530 | Local classical / 本地经典 |

**Numerical check.** Seven pair prices × five review fees × five expert accuracies × three visibilities give **525** conditions. All 525 threshold predictions agree with independent enumeration of the 16 classical plans plus the given Bell and review routes. A separate simulation of 30 × 4,096 private flag pairs, Born-rule measurements and expert outcomes evaluates the preselected policies; maximum absolute deviation from exact expected gain is **0.00413** net points per case. The same held-out seeds are paired across conditions. [Exact cases](../../results/adoption_validation/theory_grid.csv) · [Verification code](../../scripts/verify_adoption_theorem.py)

**Why a dip is possible.** As a constructive finite-menu example let the classical policy earn $1-.40c_R$. With pair expense already deducted, two available consuming policies earn $1.21-.60c_R$ and $.735-.10c_R$; the classical route is also available. The best consuming route switches at $c_R=.95$. At $.50,.95,1.40$ the optional net gains are $.110,.020,.155$. These are constructed payoffs illustrating Corollary 2. A real or simulated pattern requires a direct test of cross-price contrasts.

<a id="trained90"></a>

## Which regions did trained policies reach? / 已训练的策略在哪些条件下领先？

The full system (111) and equally safeguarded classical system (001) face **six pair prices × three review fees × five conditional expert accuracies**. Each cell averages the same three simulated tasks within each of 30 paired seeds. We reused 2,610 unique archived fits and trained 6,840 missing fits for the full Cartesian design, using the original 120 training episodes, 80 evaluation episodes and 12-step horizon. Every one of the 22 distinct archived cell means reproduces to reported precision. Expert accuracy is conditional on referral; each cell's observed success averages over all routes. [Data, assumptions and running instructions](../../results/adoption_validation/README.md)

![Ninety experimental settings. Purple means the classical system leads, teal the full system leads, and gray the simultaneous 95 percent interval includes zero.](figures/trained-price-quality-grid.png)

| Comparison, all 90 settings | Full leads | Classical leads | Interval includes zero |
| --- | ---: | ---: | ---: |
| Pointwise 95% paired seed bootstrap | 27 | 30 | 33 |
| Simultaneous 95% family across 90 mean differences | 9 | 24 | 57 |

全部 9 个同时区间为正的组合都位于粒价 0 或 .010。全部 24 个同时区间为负的组合都位于粒价 .100 或 .200。粒价为零时 15 个点估计全部为正；粒价为 .100 和 .200 时，共 30 个点估计全部为负。57 个区间跨零的组合保留不确定性。这些是所选网格的结果，不能据此推断真实机构采用概率。

- Fix $c_R=.50,h=.50$. Raising $c_P$ from 0 to .20 changes learned full-minus-classical net score from +.01833 (simultaneous interval +.00106 to +.03560) to −.02974 (−.04636 to −.01312).
- Fix $c_P=0,c_R=.50$. Changing expert accuracy from .50 to 1.00 changes the learned contrast from +.01833 to +.00844 per case.
- Fix $c_P=0,h=.96$. The low, middle and high review fees yield +.01007, +.00525 and +.01555. The average of the two endpoints minus the middle is +.00756 (pointwise interval −.00029 to +.01550 using 10,000 shared resamples). Across the 30 pair-price/quality slices, none has *both* endpoint-minus-middle contrasts above zero using a joint family of 90 shape contrasts. This design does not resolve a universal U-shape.

The working paper puts the region and its three corollaries first. The earlier default $(.055,.95,.96)$ remains one reproducibility anchor. The trained system can lose net value even when a fair mathematical team given optional pair access could retain every classical policy. [Working manuscript and editable source](../working-paper/README.md) · [Cell means and intervals](../../results/adoption_validation/trained_grid.csv) · [Direct shape contrasts](../../results/adoption_validation/review_shape.csv) · [Interactive AI lab](notebooks/ai-101.ipynb)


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
