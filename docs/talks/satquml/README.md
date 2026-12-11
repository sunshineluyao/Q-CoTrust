# SaTQuML talk · 现场报告

**Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark**  
Luyao Zhang · Duke Kunshan University · NeurIPS 2026 SaTQuML

Slides 1–19 tell the story in about nine minutes in one language. Slides 20–28 are for discussion. / 主讲为第 1–19 页，单语约九分钟；第 20–28 页供问答。

[PowerPoint with nine embedded films](Q-CoTrust-SaTQuML-Slides.pptx) · [Slides as PDF](Q-CoTrust-SaTQuML-Slides.pdf) · [Bilingual speaker script (PDF)](Q-CoTrust-SaTQuML-Speaker-Script.pdf) · [English and Chinese script by slide](speaker-script.md)

### Watch, then run the same example / 先观看，再复算

| 101 | Lesson / 教程 | Lab / 实验 | Film / 动画 |
| --- | --- | --- | --- |
| Econ | [Economic coordination / 经济协调](../../tutorials/econ-101.md) | [Nashpy in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/econ-101.ipynb) · [Notebook](../../tutorials/notebooks/econ-101.ipynb) | [Econ 101 MP4](../../../media/tutorials/Econ-101.mp4) · [EN](../../../media/tutorials/Econ-101.en.vtt) · [中文](../../../media/tutorials/Econ-101.zh.vtt) |
| Quantum | [Bell pairs / 量子纠缠](../../tutorials/quantum-101.md) | [PennyLane in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/quantum-101.ipynb) · [Notebook](../../tutorials/notebooks/quantum-101.ipynb) | [Quantum 101 MP4](../../../media/tutorials/Quantum-101.mp4) · [EN](../../../media/tutorials/Quantum-101.en.vtt) · [中文](../../../media/tutorials/Quantum-101.zh.vtt) |
| AI | [Distributed human–AI decisions / 分布式人机决策](../../tutorials/ai-101.md) | [Mesa + MuJoCo in Colab](https://colab.research.google.com/github/sunshineluyao/Q-CoTrust/blob/main/docs/tutorials/notebooks/ai-101.ipynb) · [Notebook](../../tutorials/notebooks/ai-101.ipynb) | [AI 101 MP4](../../../media/tutorials/AI-101.mp4) · [EN](../../../media/tutorials/AI-101.en.vtt) · [中文](../../../media/tutorials/AI-101.zh.vtt) |

The slide clips and the three compilations carry selectable English and Chinese captions. A PDF reader shows a still image. Select the image on an animated slide to open its clip. Colab’s GitHub links use an authorized account for this private repository. You can also download any notebook and use **File → Upload notebook**. / 每段影片内有中英两条可选字幕。PDF 中点击动画画面即可打开对应片段。私有仓库的直达链接需要授权，也可把下载的笔记本上传到 Colab。

[Theory, prices, fairness and Pareto frontiers / 理论、价格、公平与帕累托前沿](../../tutorials/adoption-theory.md)

[Which values of one parameter work when the other two are fixed?](../../tutorials/adoption-theory.md#slices)

### Slide guide / 按页查找

| Page / 页 | Talk / 演讲 | Reproduce / 复算 | Watch / 观看 |
| ---: | --- | --- | --- |
| 1 | [Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark](speaker-script.md#slide-1) | [Econ 101](../../tutorials/econ-101.md#private-clues) | [Two desks see different flags / 两站看到不同线索](../../../media/tutorials/opening.mp4) |
| 2 | [Where would two friends meet if they lost touch?](speaker-script.md#slide-2) | [Econ 101](../../tutorials/econ-101.md#advice) | [One advance plan / 一套事前计划](../../../media/tutorials/econ.mp4) |
| 3 | [What is a distributed human–AI system?](speaker-script.md#slide-3) | [AI 101](../../tutorials/ai-101.md#human-ai) | [A human at A, an AI at B / 甲站由人执行，乙站由 AI 执行](../../../media/tutorials/human-ai-claim.mp4) |
| 4 | [What do two desks decide about one claim?](speaker-script.md#slide-4) | [Econ 101](../../tutorials/econ-101.md#private-clues) | [One completed claim / 核查案逐步回放](../../../media/tutorials/claim-round.mp4) |
| 5 | [What can each office know when it chooses?](speaker-script.md#slide-5) | [AI 101](../../tutorials/ai-101.md#system) | — |
| 6 | [What does measuring one qubit tell us?](speaker-script.md#slide-6) | [Quantum 101](../../tutorials/quantum-101.md#qubit) | [One qubit / 一个量子比特](../../../media/tutorials/qubit.mp4) |
| 7 | [How do two qubits become an entangled Bell pair?](speaker-script.md#slide-7) | [Quantum 101](../../tutorials/quantum-101.md#pair) | [Prepare a Bell pair / 制备贝尔对](../../../media/tutorials/bell.mp4) |
| 8 | [Which endings does entanglement make more likely?](speaker-script.md#slide-8) | [Quantum 101](../../tutorials/quantum-101.md#games) | [Choose the local axes / 本地选择测量轴](../../../media/tutorials/measurement.mp4) |
| 9 | [What can the offices coordinate without a call?](speaker-script.md#slide-9) | [Econ 101](../../tutorials/econ-101.md#advice) | — |
| 10 | [Who acts locally, and who can review the whole claim?](speaker-script.md#slide-10) | [AI 101](../../tutorials/ai-101.md#system) | [An execution error / 一次执行差错](../../../media/tutorials/ai.mp4) |
| 11 | [Where does a pair strictly improve team value?](speaker-script.md#slide-11) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |
| 12 | [Which values of one parameter favor the pair?](speaker-script.md#slide-12) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |
| 13 | [When does a better expert change the decision?](speaker-script.md#slide-13) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |
| 14 | [Who gains, and how much expert work is saved?](speaker-script.md#slide-14) | [Theory and derivation](../../tutorials/adoption-theory.md#welfare) | — |
| 15 | [What happened across all 90 trained settings?](speaker-script.md#slide-15) | [90 experiments and direct shape tests](../../../results/adoption_validation/README.md) | — |
| 16 | [Why is the middle review price uncertain?](speaker-script.md#slide-16) | [90 experiments and direct shape tests](../../../results/adoption_validation/README.md) | — |
| 17 | [A better joint plan can change whom it pays to hire](speaker-script.md#slide-17) | [AI 101](../../tutorials/ai-101.md#staffing) | — |
| 18 | [Does a human–AI team gain more from a pair?](speaker-script.md#slide-18) | [AI 101](../../tutorials/ai-101.md#evidence) | — |
| 19 | [What would a quantum pair be worth to your team?](speaker-script.md#slide-19) | [AI 101](../../tutorials/ai-101.md#evidence) | — |
| 20 | [When does sending one bit beat using a pair?](speaker-script.md#slide-20) | [Econ 101](../../tutorials/econ-101.md#message-deadlines) | — |
| 21 | [What if the offices can send one bit in time?](speaker-script.md#slide-21) | [AI 101](../../tutorials/ai-101.md#when-quantum-helps) | — |
| 22 | [Why do the robots meet only 3/8 of the time?](speaker-script.md#slide-22) | [Quantum 101](../../tutorials/quantum-101.md#triangle-rooms) | [Three rooms / 三间房会合](../../../media/tutorials/triangle.mp4) |
| 23 | [Does the pair’s gain depend on the worker?](speaker-script.md#slide-23) | [Matched human–human and human–AI lab](../../tutorials/notebooks/ai-101.ipynb) | — |
| 24 | [What does each field already know?](speaker-script.md#slide-24) | [Research and open-source methods](../../tutorials/one-claim.md#references--参考文献) | — |
| 25 | [What can I change in each open-source lab?](speaker-script.md#slide-25) | [Six live demos and software citations](../../tutorials/one-claim.md#labs) | — |
| 26 | [Which game-theoretic solution do we compute?](speaker-script.md#slide-26) | [Theory and derivation](../../tutorials/adoption-theory.md) | — |
| 27 | [What does the workload–accuracy frontier show?](speaker-script.md#slide-27) | [Theory and derivation](../../tutorials/adoption-theory.md#welfare) | — |
| 28 | [Where is the strict quantum advantage region?](speaker-script.md#slide-28) | [Theory and derivation](../../tutorials/adoption-theory.md#region) | — |

[Adoption region and 90 trained comparisons](../../tutorials/adoption-theory.md#region) · [Editable working paper](../../working-paper/README.md)

### Which number belongs to which question? / 每个数回答哪道题？

| Setting / 条件 | Quantity / 指标 | Result / 结果 |
| --- | --- | --- |
| ClaimVerify, uniform input pairs, perfect execution (slides 8–9 and 20–21) | Gross success; equal-cost message tie with a ready pair | 75% classical, 85.36% ideal pair. The attempted bit ties at 41.42% on time. |
| Matched teams, hypothetical handoff rates (slide 21) / 同案假设及时率 | Try one bit or use a ready pair | At 20% on time, the pair leads by 5.36 percentage points. At 80%, the message leads by 9.64 points. Identical timing gives identical success for two humans and a human–AI team. / 及时率相同时，两种团队的结果相同。 |
| Triangle, fixed ordered starts (1,2), 60° apart (slide 22) | Equal readouts versus a meeting in room 3 | Equal readouts = 3/4. Only 11 meets = 3/8. |
| Triangle, nine equally likely starts (slide 22) | Average meeting probability; equal-cost message tie | 5/9 no message, 7/12 ideal pair, 2/3 always-timely bit. The attempted bit ties at 25% on time. |
| Historical reference setting for three simulated tasks (the full grid is on slide 15) | Full minus classical net value per case with equal safeguards | −0.003 with paired 95% interval [−0.009,+0.003]. |
| Worked staffing exercise (slide 17) | Pair fee at which the best staffing plans tie | 0.049 point, using 0.75 and 0.85 as the intended success rates. |

[Archived organizational results](../../../results/camera_ready_sensitivity/matched_role_contrasts.csv) · [Triangle protocol controls](../../../results/robot_pilot_v1/protocol_bounds.csv) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G)

To check a subsequent edit, run `python scripts/check_talk_sync.py` from the repository root. It compares each slide’s English and Chinese notes with the script and its embedded movie bytes with the linked scene. / 后续改稿可用这一条命令逐页检查中英讲稿与影片。
