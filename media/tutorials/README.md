# 101 films · 教学动画

The nine scene MP4s below are the same files embedded in PowerPoint. Each carries selectable English and Chinese subtitles. The Econ film starts with the laureates and the meeting matrix. The AI film starts with a diagram of distributed information and authority. Each then replays the scenes listed below. / 以下九个分镜与 PowerPoint 内嵌文件相同，均带中英字幕。经济学整课版先介绍获奖学者与会合矩阵，AI 整课版先解释分布式信息与行动权，再播放表中的案例分镜。

| Lesson film | Slide and scene | Captions |
| --- | --- | --- |
| [Econ 101](Econ-101.mp4) | Slides 2–3, then [6 · two desks](opening.mp4), [23 · advance plan](econ.mp4), [7 · one claim](claim-round.mp4) | [EN](Econ-101.en.vtt) · [中文](Econ-101.zh.vtt) |
| [Quantum 101](Quantum-101.mp4) | [9 · qubit](qubit.mp4), [10 · Bell pair](bell.mp4), [11 · local axes](measurement.mp4), [27 · rooms 1 and 2](triangle.mp4) | [EN](Quantum-101.en.vtt) · [中文](Quantum-101.zh.vtt) |
| [AI 101](AI-101.mp4) | Slide 5, then [24 · a human and an AI act on one claim](human-ai-claim.mp4), [13 · staffing, errors and review](ai.mp4) | [EN](AI-101.en.vtt) · [中文](AI-101.zh.vtt) |

The [slide 6 animation source](render_claim_opening.py) follows a message across the commitment deadline. The [slide 24 animation source](render_human_ai.py) draws both local readers, the human analyst and the AI service. The [AI 101 tutorial GIF](../../docs/tutorials/figures/human-ai-claim.gif) uses the same frames. Slide 26 and its AI notebook hold the case fixed and vary the chance that a message reaches the other desk in time. / 第 24 页动画与教程动图共用画面。第 26 页与 AI 笔记本保持案件不变，调整消息及时率。

The slide 7 clip preserves the frames and sequence of the [original tutorial GIF](../../docs/tutorials/figures/claim-round.gif). Slide 27 uses the same exit map and settings as the [PennyLane lab](../../docs/tutorials/notebooks/quantum-101.ipynb). The [render script](render_triangle.py) creates the silent triangle video and an optional poster with Pillow, DejaVu Sans and FFmpeg. The [full talk and speaking cues](../../docs/talks/satquml/README.md) link the films to the games and the benchmark. The earlier [30-second research highlight](../highlight/README.md) follows the robot pilot and the organizational results.
