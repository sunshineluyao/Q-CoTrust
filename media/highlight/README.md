# Can two robots meet in one move?

[![A human starts the game and two humanoids each move one edge. The animated charts show the exact meeting probabilities and the separate human–AI comparison. Select the animation for the film with sound.](Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)

[Full MP4 with sound (0:30)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4) · [English captions](narration.srt) · [Still image for slides](cover.jpg) · [Workshop paper](https://openreview.net/forum?id=meGaGboi1G) · [Figure 5 and its source data](../../figures_camera_ready/README.md#fig-5)

Use the film on the **Application scenario** slide. Pause before the robots move and invite the audience to predict which communication rule gives them the best chance to meet. The film works muted. It includes a quiet original score and optional English subtitles. For a live presentation, you can speak over it.

| Time | What to watch for | Suggested live narration |
| --- | --- | --- |
| 0–8.25 s | The human starts the exercise. Each robot sees only its own corner and moves one edge. | “A human sets the rules. Two robots see only their own corners. Can they meet in one move?” |
| 8.25–16.75 s | The bars show the chance of meeting across all starting positions for three of the five rules tested. | “No message gives five in nine. An ideal quantum pair gives seven in twelve. One timely yes-or-no message gives two in three.” |
| 16.75–25.5 s | A separate simulation compares the full system with two conventional teams at the same default prices. | “Now compare human–AI teams. Give both the same checks, backup rule and access to a human reviewer, and the estimated gain nearly disappears.” |
| 25.5–30 s | The QR code opens the paper. | “What would a quantum pair be worth at your prices?” |

### Where the numbers come from

| On screen | Source in this repository | How to read it |
| --- | --- | --- |
| Chance of meeting | [Protocol probabilities](../../results/robot_pilot_v1/protocol_bounds.csv) and [the triangle rules](../../src/qcotrust/rendezvous.py) | The two start locations are independently and uniformly chosen. Both robots must move. They win by finishing at the same corner. The first and third chances shown are exact enumerations, and the ideal quantum chance follows the published strategy. The studio shows one possible success. |
| Net value after costs | [Matched role comparisons](../../results/camera_ready_sensitivity/matched_role_contrasts.csv) and [the first-result check](../../scripts/check_first_result.py) | The two rows use `adapter=all` and compare the full system with a conventional team without extra safeguards (`111--000`) or with equal safeguards (`111--001`). Each dot averages three synthetic scenarios within each of 30 paired runs. The lines show 95% intervals. |

Human oversight in the team simulation includes access to an eligible reviewer. The illustrated supervisor sets the triangle game’s rules before the move. The robots’ paths, walking motion and contact animation are illustrations. The research probabilities and comparisons come from the two linked result tables.

### Rebuild the film

Use **Blender 4.3.2**, **Node.js 24**, **FFmpeg 7.1** with the H.264 and AAC encoders, and **npm**. The project pins Wanim and the other JavaScript dependencies in the [lockfile](package-lock.json). The studio renders on a CPU. For matching titles, install Barlow Condensed Bold and Inter Regular and Bold. The renderer uses Fontconfig to find them or accepts font paths through `QCOTRUST_TITLE_FONT`, `QCOTRUST_BODY_FONT` and `QCOTRUST_BOLD_FONT`. Otherwise it uses the available sans serif. [Blender](https://www.blender.org/) · [Bullet](https://github.com/bulletphysics/bullet3) · [Wanim](https://github.com/Acfboy/Wanim) · [FFmpeg](https://ffmpeg.org/)

From the top-level Q-CoTrust folder, run these three commands.

```bash
npm ci --prefix media/highlight
blender -b -t 8 -P media/highlight/studio.py -- --out build/highlight/studio
node media/highlight/render.mjs
```

1. The [studio script](studio.py) builds the two articulated humanoids, supervisor and triangle. Blender’s Bullet engine handles the starting token landing on the control desk. The script caches 97 studio frames under `build/highlight/studio/`.
2. The [chart renderer](render.mjs) reads the two CSV tables. Wanim animates the probabilities, means and intervals. The renderer adds labels, a QR code and original sound cues, and generates the English subtitles from the same values.
3. FFmpeg produces `media/highlight/Q-CoTrust-30s.mp4` at 1920 × 1080 and 24 frames per second, plus the 800 × 450 looping GIF shown in the READMEs. The renderer also writes `cover.jpg` and `narration.srt` beside it. To change text or update a result, keep the studio frames and rerun only the Node command. Check the narration suggestions above against any new estimates.

To rebuild just the README animation from the finished MP4, run `node media/highlight/preview.mjs` from the repository root with FFmpeg installed. The [preview script](preview.mjs) needs only Node and FFmpeg.

When publishing a revised film, commit the finished MP4 first. Point the animated previews in the project, Figure 5 gallery and media READMEs to that version so their motion and sound correspond to the same edit.

For a quick layout review, run `node media/highlight/render.mjs --stills` after rendering the studio. Open `question.jpg`, `meeting.jpg`, `odds.jpg`, `safeguards.jpg` and `paper.jpg` under `build/highlight/`. To verify the evidence separately, follow the [robot pilot](../../docs/WALKTHROUGH.md#robots) and the [first-result check](../../README.md#first-result).
