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

Use **Blender 4.3.2**, **Node.js 24** with **npm**, and **FFmpeg 7.1** with its H.264 and AAC encoders. The studio renders on a CPU. From the top-level Q-CoTrust folder, build the full film and its GitHub preview with one command.

```bash
make highlight
```

The target runs these three commands. You can also run them individually.

```bash
npm ci --prefix media/highlight
blender -b --factory-startup -t 8 --python-exit-code 1 -P media/highlight/studio.py -- --out build/highlight/studio
node media/highlight/render.mjs
```

1. The [studio script](studio.py) builds the two articulated humanoids, supervisor and triangle. Blender’s Bullet engine handles the starting token landing on the control desk. The script caches 97 studio frames under `build/highlight/studio/`.
2. The [chart renderer](render.mjs) reads the two CSV tables. Wanim animates the probabilities, means and intervals. The renderer adds labels, a QR code and original sound cues, and generates the English subtitles from the same values.
3. FFmpeg produces `media/highlight/Q-CoTrust-30s.mp4` at 1920 × 1080 and 24 frames per second, plus the 800 × 450 looping GIF shown in the READMEs. The renderer also writes `cover.jpg` and `narration.srt` beside it. To change text or update a result, keep the studio frames and rerun only the Node command. Check the narration suggestions above against any new estimates.

The [lockfile](package-lock.json) pins Wanim and the other JavaScript dependencies. The [fonts folder](fonts/) contains the three original font files used on screen, Barlow Condensed Bold 1.408 and Inter Regular and Bold 4.001. The renderer loads them directly. To deliberately change the type, set `QCOTRUST_TITLE_FONT`, `QCOTRUST_BODY_FONT` or `QCOTRUST_BOLD_FONT` to a font file. [Barlow font license](fonts/Barlow-OFL.txt) · [Inter font license](fonts/Inter-OFL.txt)

To rebuild just the README animation from the finished MP4, run `node media/highlight/preview.mjs` from the repository root with FFmpeg installed. The [preview script](preview.mjs) needs only Node and FFmpeg.

When publishing a revised film, commit the finished MP4 first. Point the animated previews in the project, Figure 5 gallery and media READMEs to that version so their motion and sound correspond to the same edit.

For a quick layout review, run `node media/highlight/render.mjs --stills` after rendering the studio. Open `question.jpg`, `meeting.jpg`, `odds.jpg`, `safeguards.jpg` and `paper.jpg` under `build/highlight/`. To verify the evidence separately, follow the [robot pilot](../../docs/WALKTHROUGH.md#robots) and the [first-result check](../../README.md#first-result).

### Check the rebuilt film

Run this from the project root. Look for an H.264 video stream with **720 frames** at **1920 × 1080**, an AAC audio stream and an English subtitle stream. All three run for **30 seconds**. The silent GIF has **300 frames** at **800 × 450** and the same running time.

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:stream_tags=language -of json media/highlight/Q-CoTrust-30s.mp4
```

The published MP4 has SHA-256 `dfb8b8b0b3584415e026c42f6fa15ac04b06bdbb39458eb613c7d17ea85a1a84`. Reassembling the film from the original 97 studio frames with Node.js 24.24.0, FFmpeg 7.1.6 and the bundled fonts reproduced the MP4, GIF, cover and captions byte for byte. A fresh Blender render can produce small pixel differences that change the file hash.

A clean build on eight CPU threads took about 11 minutes 32 seconds. It regenerated all 97 studio frames and all 720 video frames. The decoded audio, captions and cover matched exactly. Across the full film, the mean structural similarity index (SSIM) was 0.99897, where 1 means identical images.
