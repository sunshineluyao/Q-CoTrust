# When is an entangled pair worth buying?

[![The robots meet, the review fee changes and 90 matched settings appear.](Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/main/media/highlight/Q-CoTrust-30s.mp4)

[Full film with sound](Q-CoTrust-30s.mp4) · [English captions](narration.srt) · [Cover](cover.jpg) · [18 films](../tutorials/README.md) · [Research map](../../docs/RESEARCH_MAP.md)

| Time | What changes | Source |
| --- | --- | --- |
| 0–6 s | Two robots move into the same room in one selected branch. | [MuJoCo replay](../../docs/tutorials/robot-101/README.md) |
| 6–11.5 s | A chooses a policy, I supplies a pair and T checks the available routes. | [Role definitions](../../docs/GLOSSARY.md#the-three-switches) |
| 11.5–21 s | A 96% accurate expert becomes the best choice when review drops from 0.50 to 0.30. The pair still costs 0.055. | [Solved case](../../docs/talks/satquml/README.md#decision) |
| 21–30 s | Equal safeguards across 90 simulated settings. Each dot represents one setting, grouped by the sign of its simultaneous 95% interval. | [Trained policies](../../results/adoption_validation/README.md) |

## Rebuild the film

Run `python media/highlight/build_film.py` from the repository root with Pycairo, FFmpeg, DM Sans and Barlow Condensed installed. The [renderer](build_film.py) reads the robot replay and matched grid, computes the scores, and produces the MP4, silent looping GIF and cover. The MP4 contains an original instrumental track and selectable English captions.

[Earlier film and production files](https://github.com/sunshineluyao/Q-CoTrust/tree/a506db4b01c576e9ec5cc4a9af208e337f0d2dd6/media/highlight) · [Current PDF](../../docs/talks/satquml/Q-CoTrust-Interdisciplinary.pdf)
