# 101 films · 教学动画

[Watch slides 5–7 in 26 seconds / 26 秒看人机交接与计分](humanoid-handoff-and-score.mp4)

The twelve scene MP4s below are the same files embedded in PowerPoint. Each carries selectable English and Chinese subtitles. The Econ film starts with the Nobel laureates in economics and the meeting matrix. The AI film starts with the human analyst and a Unitree G1 humanoid carrying out separate actions. Each then replays the scenes listed below. / 以下十二个分镜与 PowerPoint 内嵌文件相同，均带中英字幕。经济学整课版先介绍诺贝尔经济学奖得主与会合矩阵，AI 整课版先解释分布式信息与行动权，再播放表中的案例分镜。

| Lesson film | Slide and scene | Captions |
| --- | --- | --- |
| [Econ 101](Econ-101.mp4) | Slides 2–3, then [6 · two desks](opening.mp4), [23 · advance plan](econ.mp4), [7 · one claim](claim-round.mp4) | [EN](Econ-101.en.vtt) · [中文](Econ-101.zh.vtt) |
| [Quantum 101](Quantum-101.mp4) | [9 · qubit](qubit.mp4), [10 · Bell pair](bell.mp4), [11 · local axes](measurement.mp4), [27 · rooms 1 and 2](triangle.mp4) | [EN](Quantum-101.en.vtt) · [中文](Quantum-101.zh.vtt) |
| [AI 101](AI-101.mp4) | [5 · human + Unitree G1](humanoid-handoff.mp4), [6 · same two desks](opening.mp4), then [24 · a human and an AI act on one claim](human-ai-claim.mp4), [13 · planning, pair supply and oversight](ai.mp4) | [EN](AI-101.en.vtt) · [中文](AI-101.zh.vtt) |

### Why do the actors stay in the same positions? / 为什么两页沿用同一机位？

Slides 5 and 6 split a single sequence at a matched frame. The left station changes from a generic human role to a merchant checking a receipt. The right station becomes a payment-platform AI checking a ledger. The G1 moves its shoulder, elbow and wrist through scripted poses. This visualization uses forward kinematics. Mesa models the organization. / 左边的人和右边的机器人位置不变，翻页时才把两份私人记录具体化为收据与账本。

[MuJoCo rendering script](../../scripts/render_humanoid_handoff.py) · [Unitree Robotics G1 via MuJoCo Menagerie, pinned model](https://github.com/google-deepmind/mujoco_menagerie/tree/98a70c569c4c1b6da467a20012f766ee1f8dc521/unitree_g1) · [Unitree model license](UNITREE-G1-LICENSE.txt) · [MuJoCo documentation](https://mujoco.readthedocs.io/en/stable/models.html) · [MuJoCo software paper](https://doi.org/10.1109/IROS.2012.6386109)

Download the pinned model directory with its assets. In an environment with MuJoCo, NumPy, Pillow and FFmpeg run <code>python scripts/render_humanoid_handoff.py /path/to/unitree_g1 /path/to/output</code> for the two silent scenes. The issued films have selectable English and Chinese captions. [Slide 5 EN](humanoid-handoff.en.vtt) · [中文](humanoid-handoff.zh.vtt) · [Slide 6 EN](opening.en.vtt) · [中文](opening.zh.vtt)

Slide 6 permits timely raw reporting to an OR receiver and gets all four cases right. On slide 7 the green diagonal marks a match. At the station the two destinations match. On the claim, the team’s decoded report matches the answer the records require. Ordinary XOR decodes the buttons under the benchmark rule. [Decoder and two worked examples](../../docs/tutorials/one-claim.md#decode) · [Render the score matrix](render_claim_score.py) · [Slide 7 EN](claim-round.en.vtt) · [中文](claim-round.zh.vtt) · [Original end-to-end claim tutorial GIF](../../docs/tutorials/figures/claim-round.gif) · [Slide 24 case animation source](render_human_ai.py)

In the two new Quantum 101 scenes, follow one bit from each desk and count expected correct warnings in 100 repeats. Rounded icons illustrate expected rates; the PennyLane notebook separately draws finite samples. [Exact inputs and simulation](../../docs/tutorials/quantum-101.md#hundred) · [PennyLane and FFmpeg rendering source](render_bell_readings.py)

[Price comparison on slide 14](adoption-price.mp4) · [Ninety settings on slide 18](adoption-results.mp4) · [Re-render the roles, price comparison and grouped counts](render_adoption_explainers.py). These are teaching animations using the published conditional example and simulated results.

Slide 27 uses the same exit map and settings as the [PennyLane lab](../../docs/tutorials/notebooks/quantum-101.ipynb). The [render script](render_triangle.py) creates the silent triangle video and an optional poster with Pillow, DejaVu Sans and FFmpeg. The [full talk and speaking cues](../../docs/talks/satquml/README.md) link the films to the games and the benchmark. The earlier [30-second research highlight](../highlight/README.md) follows the robot pilot and the organizational results.
