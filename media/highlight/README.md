# When is an entangled pair worth buying?

[![Three disciplines, one handoff and three tests of the adoption rule.](Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/highlight/Q-CoTrust-30s.mp4)

[Full film with sound](Q-CoTrust-30s.mp4) · [English captions](narration.srt) · [Cover](cover.jpg) · [18 films](../tutorials/README.md) · [Research map](../../docs/RESEARCH_MAP.md)

| Time | What changes | Source |
| --- | --- | --- |
| 0–6 s | Economics values a meeting. AI agents choose local moves. Physics limits their correlation. | [MuJoCo replay](../../docs/tutorials/robot-101/README.md) |
| 6–10.5 s | A sets the rule, I tracks usable supply and T checks routes. | [Role definitions](../../docs/GLOSSARY.md#the-three-switches) |
| 10.5–17 s | RQ1. In one eligible office case, a review fee cut from 0.50 to 0.30 reverses the choice. | [Theorem](../../docs/RESEARCH_MAP.md#rq1) and [formal verification](../../formal/README.md) |
| 17–22.5 s | RQ2. At 96% visibility, meeting probability rises but net value falls by 0.01211 points in the robot pilot. | [Exact counterexample](../../scripts/counterexample_success.smt2) |
| 22.5–30 s | RQ3. Each dot represents one setting. Simultaneous 95% intervals classify the 90 matched comparisons. | [Results](../../results/adoption_validation/README.md) |

The office example varies the cost of review. The robot calculation fixes the quality of one available pair. The 90 settings compare trained teams on three organizational tasks. The repository adds the Lean and Z3 checks to the paper’s analysis.

## Rebuild the film

Run `python media/highlight/build_film.py` from the repository root with Pycairo, FFmpeg, DM Sans and Barlow Condensed installed. The [renderer](build_film.py) reads the robot replay and matched grid, computes the scores, and produces the MP4, silent looping GIF and cover. The MP4 contains an original instrumental track and selectable English captions.

[Earlier film and production files](https://github.com/sunshineluyao/Q-CoTrust/tree/a506db4b01c576e9ec5cc4a9af208e337f0d2dd6/media/highlight) · [Current PDF](../../docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf)
