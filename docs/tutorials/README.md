# Coordination 101 · 两个站点，怎样一起做对一件事？

Start with four Nobel laureates in economics and the two-entrance meeting game. Next identify who can see and who can act in a distributed human–AI team. The payment dispute applies both ideas. / 先读四位诺贝尔经济学奖得主与两扇门的会合博弈，再弄清分布式人机系统里的信息和行动权，最后进入扣款争议。[Econ history](econ-101.md#history) · [Distributed system](ai-101.md#distributed-first) · [Opening slides and bilingual notes](../talks/satquml/speaker-script.md#slide-1)

Two desks must check **one claim** before a deadline. Each sees one private flag, can delegate to a person or AI, and shares the same score. What could help them coordinate, and how much is it worth? Start with a classic meeting problem, derive what an entangled pair can physically change, then decide whether the institution should pay for it.

**同一件核查案，两个站点，一个截止时间。** 每站有一条私人线索，可以派人或 AI，最后共同得分。事先约好、及时传话、预分纠缠对、送专家复核，各能帮什么忙？先从朋友走散后如何会合学起，再算量子测量究竟改变了什么，最后算机构值不值得花钱。

![Two robot executors handle one claim. First the desks see private flags, then measure locally, execute and score the outputs.](figures/claim-round.gif)

*One possible round / 同一案的一种走法。* Desk A sees 1 and desk B sees 0. An advance classical plan must work across all possible clue pairs. Both desks have a choice of worker, and either team can ask for eligible review. The extra adoption question is whether changing the joint action probabilities pays for the pair after those alternatives are priced. / 经典事前计划须对所有私人线索都有效。双方都能选执行者并按条件复核；加上纠缠对后，联合行动的改变是否值得它的费用？

| Start here / 从这里开始 | Question / 核心问题 | Work it out / 动手内容 |
| --- | --- | --- |
| [Econ 101 · Coordination, communication and advice / 经济学](econ-101.md) | What can we agree on before a clue exists? 线索出现前能约定什么？ | A payoff matrix, a game tree, a 64-plan search and Aumann’s obedience test / 收益矩阵、博弈树、64 对计划与服从条件 |
| [Quantum 101 · From one qubit to a Bell pair / 量子](quantum-101.md) | How can fair local bits earn a higher joint score? 每人读数都随机，怎样多得分？ | A Bloch sphere, a Bell-state preparation and the derivation of 3/8 / 布洛赫球、贝尔态制备、推导 3/8 |
| [AI 101 · Distributed teams, staffing and review / 人机协作](ai-101.md) | If both teams can ask for review, what is the pair worth? 双方都能复核，纠缠对还值多少？ | Trace one case, price a worker choice and recompute matched results / 跟踪一案、计算用工门槛、复算配对结果 |

[Follow one human and one AI on a claim / 跟随一人一机办一案](ai-101.md#human-ai) · [Compare 20% and 80% on-time handoffs / 对比两种消息及时率](ai-101.md#when-quantum-helps)

[Talk slides, bilingual script and slide-by-slide films / 幻灯片、双语讲稿与分镜动画](../talks/satquml/README.md)

[Follow one claim through three game trees / 沿三棵博弈树核查同一案](one-claim.md) · [Matched staffing experiment / 人人与人机的配对实验](notebooks/ai-101.ipynb)

[Adoption region and three conditional theorems / 优势区域与三个条件区域定理](adoption-theory.md#slices) · [90 trained comparisons / 90 组配对模拟](adoption-theory.md#trained90)

### What each discipline contributes / 三门学科各答一问

| Discipline | Object we change | What the institution learns |
| --- | --- | --- |
| Economics · 经济学 | Compare feasible local strategies respecting private information; check unilateral deviations separately. | Which rule maximizes net team value, and who gains across case types? [Definition, pseudocode and an exact solution](adoption-theory.md#team101) |
| Quantum information · 量子信息 | Switch the attainable distribution of two actions by changing local measurements on a Bell pair. | When does a pair improve coordination with no timely message? [Three trees and mathematical bounds](one-claim.md) |
| Distributed AI and organization · 分布式 AI 与组织 | Change local human/AI execution, physical supply or review rights one at a time. | Does local handling justify the price and save expert work under fair access? [Prices and workload frontier](adoption-theory.md#welfare) |

### Launch a notebook / 打开独立的 Colab 实验

Choose a CPU runtime and run the cells in order. Each notebook installs its own packages and includes its teaching inputs. For a private repository, use the authorized GitHub account or download the notebook and use **File → Upload notebook** in Colab. / 每本自含输入，按顺序运行即可。私有仓库需用有权访问的账号，也可下载后在 Colab 选择「文件 → 上传笔记本」。

- [Econ · team optimum with NumPy/HiGHS and best-response checks with Nashpy](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Download / 下载](notebooks/econ-101.ipynb)
- [Quantum · PennyLane circuit and moving axes](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Download / 下载](notebooks/quantum-101.ipynb)
- [AI · Mesa organizations and MuJoCo replay](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Download / 下载](notebooks/ai-101.ipynb)

### Three numbers, three denominators / 三个数字，三种分母

| Setting / 场景 | Quantity / 问什么 | Answer / 结果 |
| --- | --- | --- |
| One triangle start, A in 1 and B in 2 / 固定两个不同起点 | Chance of meeting with a ready ideal pair / 一局内会合概率 | $3/8$. The matching readouts together have probability $3/4$, and only 11 wins. / 相同读数合计 $3/4$，只有 11 能会合。 |
| All nine equally likely triangle starts / 全部九种起点 | Average meeting probability / 总体会合率 | No message $5/9$, ideal pair $7/12$, timely one-way bit $2/3$. / 无消息、理想纠缠、及时单向一位消息。 |
| Organizational benchmark / 组织层面的模拟 | Full minus classical net value per case with equal review rights / 同等复核权下每案净收益差 | $-0.003$ with a paired 95% interval $[-0.009,+0.003]$. / 两个方案谁领先仍不确定。 |

The triangle is a physical check with a known solution. The two-desk claim is the organizational running example. In the idealized **uniform-clue claim game**, the success probabilities are 75% and 85.36%. Each number above comes with its own inputs and scoring rule. 三角形是有已知答案的物理检验。两站核查是贯穿三篇的组织问题。核查案若用等概率线索和无差错执行，经典与量子成功率分别为 75%、85.36%。[Triangle protocol data / 三角形数据](../../results/robot_pilot_v1/protocol_bounds.csv) · [Organizational data / 组织模拟结果](../../results/camera_ready_sensitivity/matched_role_contrasts.csv)

### Why put economics, physics and AI in one course? 为什么三门要放在一起？

Schelling asked how people find a common point without talking. Aumann asked when a recommendation is worth following. Coase, winner of the 1991 Nobel Prize in Economics, made the costs of coordinating economic activity central to comparisons between institutions. Andrew Yao, the 2000 ACM A.M. Turing Award recipient in computing, studied how much communication computing a joint result requires when inputs are split. The 2022 Nobel laureates in physics’ experiments established the physical basis for correlations beyond local classical descriptions. These are different questions about the same decision: what information, technology and expenditure can make the two desks’ actions fit together?

谢林问“不交谈能否碰头”，奥曼问“拿到建议愿不愿照做”，科斯提醒我们比较制度时要计算协调的代价。图灵奖得主姚期智从计算角度研究“输入分开时，要传多少信息才能得到共同结果”。2022 年诺贝尔物理学奖得主的实验解释了为何物理系统能产生超出局域经典模型的相关性。三条线最终汇入同一项决定：哪些信息、设备和费用，能让两站更好地配合？[Nobel Prize in Economics background](https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2005.pdf) · [Coase and transaction costs](https://www.chicagobooth.edu/faculty/nobel-laureates/ronald-coase) · [Yao, STOC 1979](https://doi.org/10.1145/800135.804414) · [Yao’s award](https://iiis.tsinghua.edu.cn/en/info/1020/2659.htm) · [Nobel Prize in Physics announcement](https://www.nobelprize.org/uploads/2022/10/press-physicsprize2022.pdf)

<a id="lab"></a>

## Run the open-source lab / 运行开源实验

Use Python 3.12 and a terminal in the folder containing the project’s main README. A virtual environment is a folder that keeps the lab’s Python packages together. Run the first command once, then use the activation command for your system. / 使用 Python 3.12，在项目根目录打开终端。虚拟环境是单独存放依赖的文件夹。先创建，再按操作系统激活。

```bash
python3.12 -m venv .venv
```

On macOS/Linux / 在 macOS 或 Linux 上激活：

```bash
source .venv/bin/activate
```

On Windows PowerShell, create it with `py -3.12 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`. / Windows 用户可用这两个命令创建、激活环境。

```bash
python -m pip install -r requirements.txt
python scripts/coordination_101.py all
```

The install reads the project’s pinned packages. The labs then run offline on a CPU. Python searches finite strategy spaces, NumPy projects a Bell-state vector onto pairs of local measurement axes, and the repository’s stochastic sampler reproduces a finite run. A **seed** lets you repeat a set of random draws. / 安装使用仓库锁定的依赖。随后可在普通 CPU 上离线运行。Python 枚举策略，NumPy 用状态向量算概率，再按这些概率模拟重复试验。**种子**用于重现一串随机抽样。

| Try / 改动 | Command / 命令 | Check / 观察什么 |
| --- | --- | --- |
| Late messages / 消息延迟 | `python scripts/coordination_101.py econ --on-time 0.25` | Message and ideal pair both give $7/12$ for the triangle under equal costs. / 三角形中两种方案打平。 |
| Realizations versus the mean / 单次抽样与期望 | `python scripts/coordination_101.py quantum --trials 3600 --seed 17` | Four binary clue types, two fair marginals, and sampled versus exact triangle success. / 看四类线索、本地各半、模拟值与理论值。 |
| Cost of the pair / 纠缠对收费 | `python scripts/coordination_101.py ai --pair-fee 0.049` | The two best staffing choices tie in the teaching example. / 用工算例的两个最佳配置打平。 |
| Recompute study results / 复算论文结果 | `python scripts/check_first_result.py` | Uses the 30 paired seed records to recover +0.076 and −0.003. Only standard Python is needed for this command. / 仅用 Python 标准库即可复算两项净收益差。 |

[Teaching code](../../scripts/coordination_101.py) · [Study implementation](../../src/qcotrust/) · [Full study walkthrough](../WALKTHROUGH.md) · [MIT license](../../LICENSE)

<a id="slides"></a>

## Find a question from the SaTQuML talk / 按报告问题查找

| Slides / 页 | Questions / 问题 | Tutorial / 去哪里看 |
| --- | --- | --- |
| 1–3 | Who developed coordination games, and why can two people miss? / 四位诺贝尔经济学奖得主分别问了什么？ | [History and representatives](econ-101.md#history) · [Payoff matrix](econ-101.md#players) |
| 4–5 | How do separate observations and separate authority change the team's problem? / 信息和行动权怎样分开？ | [Common-payoff team](adoption-theory.md#team101) · [Distributed human–AI system](ai-101.md#distributed-first) |
| 6–8 | What does each office see in one disputed payment? / 在扣款争议里各站看见什么？ | [Private types and game trees](one-claim.md) |
| 9–12 | What does a Bell pair change at the ends of the game tree? / 纠缠改变哪些终点概率？ | [Measurement and Bell pairs](quantum-101.md#pair) · [Local bounds](one-claim.md) |
| 13–19 | Who acts, who reviews, what are the three regions, and what did training achieve? / 执行、复核、三个优势区域与实验 | [Three conditional theorems](adoption-theory.md#slices) · [Welfare](adoption-theory.md#welfare) · [90 comparisons](adoption-theory.md#trained90) |
| 20–22 | When does changing the worker change adoption? / 换人怎样改变净收益？ | [Staffing and break-even price](ai-101.md#staffing) |
| 23–33 · Q&A | How do advice, execution, communication, the triangle and the frontiers work? / 建议、执行、通信、三角形与前沿 | [Film and question index](../talks/satquml/README.md) · [Six open tools](one-claim.md#labs) |

[Paper and workshop record](https://openreview.net/forum?id=meGaGboi1G) · [30-second robot film and captions](../../media/highlight/README.md) · [Project glossary](../GLOSSARY.md)
