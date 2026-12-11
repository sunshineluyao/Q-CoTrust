# 101 films · 教学动画

The nine scene MP4s below are the same files embedded in PowerPoint. Each carries selectable English and Chinese subtitles. The lesson films join those scenes in the order shown. / 以下九个分镜与 PowerPoint 内嵌文件相同，均带中英字幕。三个整课版按下表顺序合并。

| Lesson film | Slide and scene | Captions |
| --- | --- | --- |
| [Econ 101](Econ-101.mp4) | [1 · two desks](opening.mp4), [2 · advance plan](econ.mp4), [4 · one claim](claim-round.mp4) | [EN](Econ-101.en.vtt) · [中文](Econ-101.zh.vtt) |
| [Quantum 101](Quantum-101.mp4) | [6 · qubit](qubit.mp4), [7 · Bell pair](bell.mp4), [8 · local axes](measurement.mp4), [22 · rooms 1 and 2](triangle.mp4) | [EN](Quantum-101.en.vtt) · [中文](Quantum-101.zh.vtt) |
| [AI 101](AI-101.mp4) | [3 · a human and an AI act on one claim](human-ai-claim.mp4), [10 · staffing, errors and review](ai.mp4) | [EN](AI-101.en.vtt) · [中文](AI-101.zh.vtt) |

The [slide 1 animation source](render_claim_opening.py) follows a message across the commitment deadline. The [slide 3 animation source](render_human_ai.py) draws both local readers, the human analyst and the AI service. The [AI 101 tutorial GIF](../../docs/tutorials/figures/human-ai-claim.gif) uses the same frames. Slide 21 and its AI notebook hold the case fixed and vary the chance that a message reaches the other desk in time. / 第 3 页动画与教程动图共用画面。第 21 页与 AI 笔记本保持案件不变，调整消息及时率。

The slide 4 clip preserves the frames and sequence of the [original tutorial GIF](../../docs/tutorials/figures/claim-round.gif). Slide 22 uses the same exit map and settings as the [PennyLane lab](../../docs/tutorials/notebooks/quantum-101.ipynb). The [render script](render_triangle.py) creates the silent triangle video and an optional poster with Pillow, DejaVu Sans and FFmpeg. The [full talk and speaking cues](../../docs/talks/satquml/README.md) link the films to the games and the benchmark. The earlier [30-second research highlight](../highlight/README.md) follows the robot pilot and the organizational results.
