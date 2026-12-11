# One claim, three game trees / 同一案，三棵博弈树

A resident is waiting for a claim to be checked. Two offices hold different pieces of evidence. A sees a contradiction, B sees none, and the deadline comes before the next call. Suppose that a correct joint decision earns the team 2 points and a mistake costs 2.10. What would it be worth to buy a reliable phone line, a shared quantum resource or a reviewer’s time? ClaimVerify is a teaching benchmark. The two output bits are an internal coordination code. They do not designate which office approves or rejects the resident.

一位申请人正等着两个站点核查同一份材料。甲发现矛盾，乙没有，电话却赶不上截止时间。两站的两位输出是实验里的内部协作编码。判对了全队得 2 分，判错了全队扣 2.10 分。机构下一笔预算该花在通信、量子资源还是人工复核？以下沿同一案区分经典信息约束、量子测量与组织决策。[Slides 8, 11, 13 and 22 / 对应幻灯片](../talks/satquml/README.md)

[Team-optimal local rules, Pareto frontiers and paid review / 团队解、帕累托前沿与有偿复核](adoption-theory.md)

## 1. Who knows what when they choose? / 谁在做决定时知道什么？

Thomas Schelling and Robert Aumann shared the 2005 Nobel Prize in Economics for work on conflict and cooperation. Schelling asked what meeting place two people might both think of after getting separated. Aumann asked why a person receiving advice would voluntarily follow it. Their ideas distinguish a common convention, shared randomness and an incentive to obey. Andrew Yao, the computer scientist who received the 2000 ACM Turing Award, studied how much communication separated inputs require. His question suggests a useful comparison: give the same offices a chance to send just one bit. [Nobel Prize in Economics](https://www.nobelprize.org/prizes/economic-sciences/2005/press-release/) · [Yao’s communication paper](https://doi.org/10.1145/800135.804414)

谢林问走散的人会约在哪里，奥曼问收到建议后为什么愿意遵从。两人同获 2005 年诺贝尔经济学奖。计算机科学家、2000 年图灵奖得主姚期智把焦点转向通信：两条线索分别在两地，完成合作究竟需要传多少信息？当代信息经济学还问建议者能看到哪些信息。2026 年发表的实验让参与者为理性的机器人行动者设计建议装置，可借鉴其中的激励检验与开放复现材料。[Bergemann & Morris, 2016](https://doi.org/10.3982/TE1808) · [Anufriev et al., 2026](https://doi.org/10.1093/ej/ueag123) · [Replication archive / 复现材料](https://doi.org/10.5281/zenodo.22831259)

A **player** is a decision maker. A **strategy** maps each possible private observation to an action. A **payoff** is the score attached to a finished outcome. An **information set** joins decision points the player cannot tell apart. The claim task has private bits $x,y$ (1 means warning) and output bits $a,b$. The team must match if both flags are zero and differ otherwise. In symbols, it wins when $a\oplus b=x\lor y$: the left side means “the two outputs differ,” and the right means “there is at least one warning.”

玩家是做决定的一方，策略是“每一种我可能看到的线索，对应我会怎么做”的完整计划；收益是结局的得失。一个信息集包含当前玩家分不清的节点。下图只展开甲看到 1、乙看到 0 的情形。乙的两个决策点连在同一信息集里；乙看不到甲刚选什么，也看不到甲的线索。甲同样只知道自己的线索。四种线索组合都必须使用同一对本地策略。

<a id="decode"></a>

### From choosing a gate to reporting a warning / 从同门会合到报对警示

At the station **A and B are the two travelers**, and **a and b are their choices**. Write East as 0 and West as 1. They meet when their choices match. At the two desks, keep the same notation. Now **x and y are the warnings in the receipt and ledger**. The team’s factual question is whether either record warns. “No warning” means neither record showed this flag. The records could still be incomplete. / 车站要求两人选同门。核查案要求团队报对“有无警示”。甲乙是站点，小写 a、b 始终是两方动作，x、y 只表示所见。对本案的观察标记判对，不等于查明真实欺诈。

**Match the green diagonal / 相同就赢。** At the station, compare the two destinations. In ClaimVerify, compare the required answer with the reported answer. Warning/warning and no warning/no warning win. The evidence fixes the row before the team report is scored. OR asks whether either record warns. XOR (exclusive OR) asks whether two buttons differ. Both are classical logic. / 车站比较两人的目的地，核查比较证据要求的答案与实际报告。两者各自相同就赢。只有两份记录合起来才能确定核查表的行。[Classical XOR truth table, NIST](https://csrc.nist.gov/glossary/term/exclusive_OR) · [Same-destination robot game](quantum-101.md#games)

**Why not send both flags and take OR?** Yes. If the merchant can send its warning bit to an authorized platform in time, the platform already has the ledger bit. It can correctly report “warning” whenever either record warns, on every input. An inability to send a complete receipt does not establish that one warning bit cannot be sent. / 平台已有自己的账本，只需商户那一位及时送到，四种都正确。

| Receipt / 收据 | Ledger / 账本 | Correct OR / 应报告 | Buttons that earn the reward with fixed XOR / 固定异或时得分的选择 |
| --- | --- | --- | --- |
| No warning | No warning | No warning / 无警示 | Same / 相同 · 00 or 11 |
| No warning | Warning | Warning / 有警示 | Different / 不同 · 01 or 10 |
| Warning | No warning | Warning / 有警示 | Different / 不同 · 01 or 10 |
| Warning | Warning | Warning / 有警示 | Different / 不同 · 01 or 10 |

**Why can different buttons win?** In the fixed-XOR benchmark, the pair of buttons encodes one team answer: different means “warning”, same means “no warning”. If both records warn and both desks truthfully submit 1, an OR receiver returns 1 (correct) and a fixed XOR receiver returns 0 (miss). If neither record warns, different buttons cause a false warning. The benchmark scores the decoded answer against the observed records. It awards the same points to the team. In the high-risk teaching example a correct answer earns +2 and a wrong answer earns −2.10, before resource fees. / 把两方的动作用 XOR 读成一句话，再和两份记录对照。可能错的是这句话。不同本身没有奖励；同样的两个按钮换一种案情，可能从对变错。

The station requires $a\oplus b=0$. ClaimVerify requires $a\oplus b=x\lor y$. The second condition is a modeling assumption. One bit per desk, records kept private and using an AI do not imply fixed XOR. With uniform inputs, perfect execution, no timely message and no review, the same fixed-XOR interface yields 75% for the best classical strategy and about 85.36% for the ideal pair. Timely pooling with OR gives 100%, under any distribution of warning flags.

**A documented reason to use XOR.** In a retrospective human–AI breast-screening study, one center referred a case for arbitration if the two readers disagreed about recall for either breast (XOR per breast, then OR across breasts). Another referred any recall recommendation (OR). These rules answer “do we disagree?” and “did anyone recommend recall?” Both are ordinary classical comparisons. This study did not evaluate ClaimVerify, quantum devices or payments. / 一家中心关心同侧乳房的召回意见有没有分歧；另一家关心有没有人建议召回。论文没有验证支付平台必须用异或。[Warren et al., *Nature Cancer*, 2026](https://doi.org/10.1038/s43018-026-01128-z) · [Arbitration methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035470/)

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

四个目标奇偶值合起来为奇，而任何两套本地指令都让每个动作出现两次，合起来必为偶，所以事前计划至少错一类，混合计划仍然如此。若中介知道两边线索并能及时给指令，就能协调全部四类。若两方利益不同，还应检验收到指令的人愿不愿服从。

## 2. Which endings become more likely? / 纠缠改变了哪些结局的概率？

John Bell was a physicist who showed how to distinguish correlations obtainable from a classical shared plan from those predicted by quantum mechanics. Alain Aspect, John Clauser and Anton Zeilinger shared the 2022 Nobel Prize in Physics for experiments with entangled photons and Bell inequalities and for advancing quantum information science. Brunner and Linden connected Bell nonlocality to Bayesian games in 2013. Deshpande and Kulkarni subsequently studied advantages in binary decision teams. These are starting points for the present institutional question. [Nobel Prize](https://www.nobelprize.org/prizes/physics/2022/press-release/) · [Brunner & Linden, 2013](https://doi.org/10.1038/ncomms3057) · [Deshpande & Kulkarni, 2026](https://doi.org/10.1109/TCNS.2026.3682171)

贝尔提出了经典本地计划能达到什么相关程度的可检验界限。荣获 2022 年诺贝尔物理学奖的三位实验物理学家阿斯佩、克劳泽和蔡林格等人用纠缠光子检验了相关预测。量子比特是可选测量方式的两能级量子系统。先把两个量子比特制成一个共同状态，分给两站各半。每站用本地线索选测量方向，读到 0 或 1。在下图的同一案中，角度相差 135°。两站各自看到 0 的概率始终为一半。

```mermaid
flowchart TD
    S["Flags (1,0); one ready Bell pair"] --> M["A measures at 90°, B at −45°"]
    M -->|7.32%| L0["00 loses 2.10"]
    M -->|42.68%| L1["01 earns 2"]
    M -->|42.68%| L2["10 earns 2"]
    M -->|7.32%| L3["11 loses 2.10"]
```

The drawn fork summarizes the joint distribution **after** the two local measurements. It gives neither site access to the other site’s measurement or result. With the Bell state $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$ and real measurement axes separated by $\theta$, the probability of different bits is $(1-\cos\theta)/2$. At 135°, the two winning leaves total 85.36%. Across **all four** flag types this strategy also wins 85.36%. The fixed classical plan “always differ” wins this particular type with certainty but misses all 00 clues. For a fair-bit classical comparison, mix equally over four optimal local plans with different failed types and apply a common fair flip to both outputs. It wins 75% on each type. Both devices now have identical fair local marginals. The Bell device sends no private clue.

树上的分叉汇总两地测量完成后的联合概率。给两个站点各增加一个本地可选的测量策略，就改变了到达四个叶子的概率。玩家、动作标签和给定叶子上的毛收益仍按第一棵树计分。若要比较净收益，再扣实际发生的设备、用工或复核费用。对任意一地单独观察，远方的线索仍然无法读出。

### Compute the best strategy as an independent check / 用独立求解器复核最优值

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

| Clue frequencies / 线索分布 | Best advance plan | Ideal quantum optimum | One-bit on-time probability at a tie |
| --- | ---: | ---: | ---: |
| Uniform / 等概率 | 75.00% | 85.36% | 41.42% |
| Archived ClaimVerify / 存档核查案 | 76.46% | 85.41% | 38.02% |

If the bit arrives in time, A outputs zero and B computes the required parity. When late, use the best compatible advance plan: always differ suffices for uniform cases; for the archived prior, A outputs zero and B outputs its own flag, missing only the least frequent type (1,0). With on-time probability $q$ independent of type, perfect execution, equal cost and a ready ideal pair, message success is $p_C+q(1-p_C)$. Here $p_C$ denotes no-message classical success. Equating with ideal pair success $p_Q$ gives the last column. The triangle game has different rules. / 经典备选策略随案件分布调整；线索等概率的打平点不能直接用于现场。

## 3. What might change when an AI fills a desk? / 换成 AI 何时才值得买量子资源？

A distributed human–AI system has local decision makers observing different evidence, human or software executors implementing the local decisions, and an institution that sets deadlines and review rights. The classical benchmark also uses human or AI workers, audit information and eligible review. A person with a local measurement interface could use the very same quantum strategy. A mixed team may be a useful setting because its execution, timing and routing can be measured. Whether these features make entanglement more valuable is an empirical question.

分布式人机系统中，各站点各看一部分，各自发指令；本地的人或 AI 执行。机构事先定好时限、用工和哪些案可送专家。以下是机构可以观察的分支，路由只使用当时已知且获准使用的信息。图里的“专家”接手整案；本地执行者只管本地一步。平等复核意味着两种协调方案都有相同的申请资格。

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

一对学生或两台程序都可以执行同一测量规则。先固定甲站为人，让乙站分别用人或 AI，每队各试一次经典方案、一次量子方案，再比较各自的增量。单把身份标签换掉没有物理效应。若乙站执行可靠性、及时通信、配对成本或专家可达性发生变化，净收益可能上升或下降。2026 年有现场实验把团队构成与 AI 使用交叉随机分配，本案例借用这种实验设计；下表来自明确的假设。[Dell’Acqua et al., 2026](https://doi.org/10.1287/orsc.2025.20702) · [Mesa 3](https://doi.org/10.21105/joss.07668) · [Mesa experiment / 交互实验](notebooks/ai-101.ipynb)

For a pencil calculation, score a correct case as one. Assume no messages or review, equal fees and independent execution flips. If the intended plan wins with probability $p$, its executed success is $1/2+(p-1/2)(2r_A-1)(2r_B-1)$, where $r_A,r_B$ are the probabilities that each worker follows their intended bit. Two flipped bits preserve parity; one flip reverses it. Keep A human at 95%.

| Team / 团队 | B executes correctly | Gross gain of pair over advance plan | Change from two humans |
| --- | ---: | ---: | ---: |
| Two humans / 人人 | 95% | +8.39 percentage points | — |
| Human and AI / 人机 | 80% | +5.59 pp | −2.80 pp |
| Human and AI / 人机 | 95% | +8.39 pp | 0.00 pp |
| Human and AI / 人机 | 99% | +9.13 pp | +0.75 pp |

These rates are hypothetical. In a field study, block on claim difficulty, compare people and AI under identical rights, measure actual timeliness and record the harm from an error and access to a reviewer. The paper’s archived three-task simulation gives a separate estimate. With equal safeguards the net difference was −0.003 points per case (paired 95% interval −0.009 to +0.003). / 在真实机构里应测量参数，尤其记录谁承担出错代价、谁真正等到复核。模拟正确率的百分点和存档结果中的净收益分数是两个不同的指标。

## References / 参考文献

- Aumann, R. J. (1974). Subjectivity and correlation in randomized strategies. *Journal of Mathematical Economics*, 1, 67–96. [DOI](https://doi.org/10.1016/0304-4068(74)90037-8)
- Bergemann, D., & Morris, S. (2016). Bayes correlated equilibrium and the comparison of information structures in games. *Theoretical Economics*, 11, 487–522. [DOI](https://doi.org/10.3982/TE1808)
- Anufriev, M., Duffy, J., Panchenko, V., & Young, B. (2026). Recommendation Design: Can Mediators Implement Correlated Equilibria? *The Economic Journal*, advance publication. [Paper](https://doi.org/10.1093/ej/ueag123) · [Replication package](https://doi.org/10.5281/zenodo.22831259)
- Brunner, N., & Linden, N. (2013). Connection between Bell nonlocality and Bayesian game theory. *Nature Communications*, 4, 2057. [DOI](https://doi.org/10.1038/ncomms3057)
- Deshpande, S., & Kulkarni, A. A. (2026). The Quantum Advantage in Binary Teams and the Coordination Dilemma. *IEEE Transactions on Control of Network Systems*. [DOI](https://doi.org/10.1109/TCNS.2026.3682171)
- Dell’Acqua, F., et al. (2026). The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork. *Organization Science*. [DOI](https://doi.org/10.1287/orsc.2025.20702)
- ter Hoeven, E., et al. (2025). Mesa 3: Agent-based modeling with Python in 2025. *Journal of Open Source Software*, 10, 7668. [DOI](https://doi.org/10.21105/joss.07668)

<a id="labs"></a>

## What does each open-source tool let me change? / 每种开源工具属于哪个学科，能让我改什么？

| Software and field / 软件与学科 | What researchers use it for / 常见用途 | Try it on this claim / 本案例中亲手做什么 |
| --- | --- | --- |
| **Nashpy** · computational economics / 计算经济学 | Solve two-player payoff matrices for Nash equilibria / 求双人矩阵博弈的均衡。 | Raise the reward for meeting at gate 0 from 1 to 3. The two pure conventions survive; the mixed probability of gate 0 moves from 1/2 to 1/4. [Econ Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Knight & Campbell, JOSS (2018)](https://doi.org/10.21105/joss.00904) · [Code](https://github.com/drvinceknight/Nashpy) |
| **Gambit / PyGambit** · computational game theory / 计算博弈论 | Represent and solve finite strategic and extensive-form games / 建模并求解有行动顺序和信息约束的有限博弈。 | Switch on a timely bit from A to B. B’s information sets go from 2 to 4, and optimal joint success from 75% to 100%. [Colab](notebooks/econ-101.ipynb) · [Private EFG](examples/claim-private.efg) · [Timely-bit EFG](examples/claim-timely-bit.efg) · [Gambit Project](https://www.gambit-project.org/) · [Code](https://github.com/gambitproject/gambit) |
| **Game Theory Explorer** · game theory / 博弈论图形编辑器（浏览器） | Draw and modify game trees and information sets / 用图直接编辑玩家能区分的节点。 | Open the supplied file. Follow 01 to +2. Separate B’s two linked decision points to make A’s action observable. B then has four complete plans instead of two. This fixes the flags to (1,0). [Starter file](examples/claim-one-warning.gte) · [Browser editor](https://gametheoryexplorer.org/) · [Source](https://github.com/Martin-Antonov/GTE-ng) · [Savani & von Stengel, software paper](https://livrepository.liverpool.ac.uk/2005759/) |
| **PennyLane** · quantum information / 量子信息 | Prepare circuits, choose measurement settings and compute outcome probabilities / 制备量子态并计算测量概率。 | Hold one axis fixed, then rotate the other. Compare winning leaves 01 and 10 at separations of 0°, 90° and 135° (total 0%, 50%, 85.36%). The four-setting policy must still work on every clue pair. [Quantum Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Bergholm et al., software paper](https://arxiv.org/abs/1811.04968) · [Code](https://github.com/PennyLaneAI/pennylane) |
| **Mesa** · agent-based modeling / 基于智能体的组织与社会仿真 | Simulate individual agents, institutional rules and aggregate outcomes / 模拟个体决策如何汇成组织结果。 | Change B’s execution reliability. Keep the case draws and actual review decisions matched. Compare the gain from the pair within each staffing arrangement. [AI Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Mesa 3, JOSS (2025)](https://doi.org/10.21105/joss.07668) · [Code](https://github.com/projectmesa/mesa) |
| **MuJoCo** · robotics and dynamics / 机器人与动力学 | Simulate physical systems and motion / 仿真执行动作。 | The AI lab takes an actual unreferred Mesa case and animates two robot actuators carrying out its recorded bits. Replay or scrub the motion and compare the contacts with the case log. The organizational score is computed in Mesa. [AI Colab, animated replay](notebooks/ai-101.ipynb) · [Todorov, Erez & Tassa (2012)](https://doi.org/10.1109/IROS.2012.6386109) · [Code](https://github.com/google-deepmind/mujoco) |

**Independent physics check / 独立的量子校验。** The executable toqito example above computes the optimum for each distribution. The PennyLane circuit demonstrates an attainable strategy. / toqito 回答“上界在哪”，PennyLane 回答“这套电路实际达到哪里”。[toqito](https://github.com/vprusso/toqito)
