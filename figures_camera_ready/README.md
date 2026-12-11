# Paper figures and workshop poster

[![Read the workshop paper](../docs/media/button-paper.png)](https://openreview.net/forum?id=meGaGboi1G)
[![Beginner glossary](../docs/media/button-glossary.png)](../docs/GLOSSARY.md)
[![Replication guide](../docs/media/button-walk.png)](../docs/WALKTHROUGH.md#gallery)

*Responsible Quantum Adoption in Distributed Human-AI Systems: A Role-Separated Benchmark* · Luyao Zhang, Duke Kunshan University. Start with the workshop poster for the question and main result. The eight paper figures below follow the numbering in the camera-ready manuscript. Click any preview to open the full-size PDF.

[Workshop poster](#poster) · [Framework](#fig-1) · [Learning](#fig-2) · [Adoption boundary](#fig-3) · [Stress tests](#fig-4) · [Robots](#fig-5) · [Roadmap](#fig-6) · [Prices and review](#fig-7) · [Literature](#fig-8)

[Learning-method labels](../docs/GLOSSARY.md#names-on-the-figures) · [A/I/T switches](../docs/GLOSSARY.md#the-three-switches) · [What the intervals mean](../docs/GLOSSARY.md#how-to-read-the-results) · [Rebuild all eight figures](../docs/WALKTHROUGH.md#gallery) · [Inputs and outputs](../docs/replication-map.csv) · [Project README](../README.md)

<a id="poster"></a>
## Workshop poster

<a href="poster/Q-CoTrust-NeurIPS-2026-Poster.pdf"><img src="poster/Q-CoTrust-NeurIPS-2026-Poster.png" width="650" alt="Q-CoTrust workshop poster showing the framework, matched comparisons, two-robot game, open-science archive, and Sustainable Development Goals 9 and 16."></a>

[Download the original poster PDF](poster/Q-CoTrust-NeurIPS-2026-Poster.pdf) · [Full PNG preview](poster/Q-CoTrust-NeurIPS-2026-Poster.png)

The poster’s QR code opens the original benchmark and robot archive. This checkout also includes the subsequent [price and review study](../results/camera_ready_sensitivity/). The PDF is the conference artifact. The screen preview was rendered from its first and only page.

<a id="fig-1"></a>
## Figure 1. How two sites make one decision

**Conceptual framework.** Trace the arrows from private clues to a joint action. The benchmark can change the rule that links choices (A), the supply of usable pairs (I), and the checks that send a case to fallback or review (T).

[![A two-site flow diagram separates the coordination rule, finite pair supply and safeguards before joint action, fallback or review.](fig_general_framework_v7.png)](fig_general_framework_v7.pdf)

[Print PDF](fig_general_framework_v7.pdf) · [Editable SVG](fig_general_framework_v7.svg) · [Screen PNG](fig_general_framework_v7.png)

[Editable source drawing](../artifacts/camera_ready_layout/input_vectors/fig_general_framework_v7.svg) · [Method card](../docs/METHOD_CARD.md) · [Plot or layout code](../scripts/repair_concept_layout.py) · [Replication instructions](../docs/WALKTHROUGH.md#gallery)

<a id="fig-2"></a>
## Figure 2. How the teams learn

**Synthetic learning curves.** Read the left panel across training episodes, then the right panel across methods. The difficult setting combines local evidence, a payoff that depends on both choices, and restricted messages. Net value deducts modeled costs.

[![Learning curves over training episodes and paired net-value intervals for multiple methods in the difficult task.](fig_learning_and_hard_cell_v7.png)](fig_learning_and_hard_cell_v7.pdf)

[Print PDF](fig_learning_and_hard_cell_v7.pdf) · [Editable SVG](fig_learning_and_hard_cell_v7.svg) · [Screen PNG](fig_learning_and_hard_cell_v7.png)

[Episode-level learning traces](../results/reference_v2/learning_curves.csv) · [Seed-level outcomes](../results/reference_v2/seed_metrics.csv) · [Plot or layout code](../src/qcotrust/figures_v7.py) · [Replication instructions](../docs/WALKTHROUGH.md#gallery)

<a id="fig-3"></a>
## Figure 3. When the coordination rules help

**Synthetic paired contrasts.** The left panel varies information, payoffs and messaging. The right panel separates the effects of individual roles. The +0.076 full-system comparison includes the addition of safeguards. The separate matched-control table gives −0.003 with equivalent safeguards.

[![Paired interval plots across eight task conditions and across changes to the three system roles.](fig_boundary_and_roles_v7.png)](fig_boundary_and_roles_v7.pdf)

[Print PDF](fig_boundary_and_roles_v7.pdf) · [Editable SVG](fig_boundary_and_roles_v7.svg) · [Screen PNG](fig_boundary_and_roles_v7.png)

[Seed-level role and task observations](../results/reference_v2/seed_metrics.csv) · [Original role contrasts](../results/reference_v2/role_contrasts.csv) · [Matched-control table](../results/camera_ready_sensitivity/matched_role_contrasts.csv) · [Plot or layout code](../src/qcotrust/figures_v7.py) · [Replication instructions](../docs/WALKTHROUGH.md#gallery)

<a id="fig-4"></a>
## Figure 4. What happens as workers or pairs become less reliable?

**Synthetic stress tests.** Read worker unreliability from left to right in panel A. Panels B and C change pair visibility, a model parameter for the quality of the shared quantum correlations, and show both net value and how often the team uses a pair.

[![Three panels report verified task success, net value and selective pair use as modeled reliability or quality changes.](fig_stress_tests_v7.png)](fig_stress_tests_v7.pdf)

[Print PDF](fig_stress_tests_v7.pdf) · [Editable SVG](fig_stress_tests_v7.svg) · [Screen PNG](fig_stress_tests_v7.png)

[Worker and pair stress observations](../results/reference_v2/seed_metrics.csv) · [Tested parameter grid](../configs/paper_v2.json) · [Plot or layout code](../src/qcotrust/figures_v7.py) · [Replication instructions](../docs/WALKTHROUGH.md#gallery)

<a id="fig-5"></a>
## Figure 5. Can two robots meet in one move?

**Exact probabilities and a simulated pair supply.** In panel B, the chance of meeting is 5/9 for a conventional strategy with no message, 7/12 for an ideal entangled pair and 2/3 for one timely classical bit. Panel C adds finite pair supply, imperfect quality and cost.

[![A triangle rendezvous schematic, exact meeting odds for five communication rules, and simulated outcomes under finite pair supply.](fig_robot_rendezvous_pilot_v75.png)](fig_robot_rendezvous_pilot_v75.pdf)

[Print PDF](fig_robot_rendezvous_pilot_v75.pdf) · [Editable SVG](fig_robot_rendezvous_pilot_v75.svg) · [Screen PNG](fig_robot_rendezvous_pilot_v75.png)

[Exact protocol probabilities](../results/robot_pilot_v1/protocol_bounds.csv) · [Finite-supply runs](../results/robot_pilot_v1/seed_metrics.csv) · [Panel-to-input map](../artifacts/robot_pilot_v1/source_data_mapping_robot_pilot_v1.json) · [Plot or layout code](../scripts/make_robot_pilot_assets_v1.py) · [Replication instructions](../docs/WALKTHROUGH.md#robots)

**Watch the triangle game.** Two humanoids move from different corners to a common destination in one possible play. The 30-second film then shows how often three rules succeed across all possible starts.

[![Two humanoids each choose one edge of a triangle and finish at the same corner. Select the animation for the full MP4 with sound.](../media/highlight/Q-CoTrust-30s.gif)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4)

[Full MP4 with sound (0:30)](https://github.com/sunshineluyao/Q-CoTrust/raw/39f16c2336bbcc4cd83c861f77c4be3cca89a4ba/media/highlight/Q-CoTrust-30s.mp4) · [English captions](../media/highlight/narration.srt) · [How to rebuild the animation](../media/highlight/README.md#rebuild-the-film)

<a id="fig-6"></a>
## Figure 6. Which questions need new evidence?

**Research roadmap.** The drawing places the benchmark results beside work that would require hardware measurements, observations of review decisions, or evidence from affected communities. The roadmap identifies future tests.

[![A roadmap separates simulation evidence from proposed physical-network, decision-making and field studies.](fig_evidence_open_questions_v7.png)](fig_evidence_open_questions_v7.pdf)

[Print PDF](fig_evidence_open_questions_v7.pdf) · [Editable SVG](fig_evidence_open_questions_v7.svg) · [Screen PNG](fig_evidence_open_questions_v7.png)

[Editable source drawing](../artifacts/camera_ready_layout/input_vectors/fig_evidence_open_questions_v7.svg) · [Evidence boundaries](../docs/CLAIMS_AND_LIMITATIONS.md) · [Plot or layout code](../scripts/repair_concept_layout.py) · [Replication instructions](../docs/WALKTHROUGH.md#gallery)

<a id="fig-7"></a>
## Figure 7. Which pair and review prices change the choice?

**Exploratory paired sensitivity study.** Panel A compares the full system to a conventional team with the same safeguards as pair and review prices vary. Panel B varies the probability that expert review succeeds. Intervals describe individual tested settings.

[![Price and review-success plots show paired differences and a zero reference for the competing systems.](fig_camera_ready_sensitivity.png)](fig_camera_ready_sensitivity.pdf)

[Print PDF](fig_camera_ready_sensitivity.pdf) · [Editable SVG](fig_camera_ready_sensitivity.svg) · [Screen PNG](fig_camera_ready_sensitivity.png)

[Paired summaries](../results/camera_ready_sensitivity/summary.csv) · [Underlying runs](../results/camera_ready_sensitivity/seed_metrics.csv) · [Panel filters](../results/camera_ready_sensitivity/source_data_mapping_camera_ready.json) · [Plot or layout code](../scripts/build_camera_ready_evidence.py) · [Replication instructions](../docs/WALKTHROUGH.md#prices)

<a id="fig-8"></a>
## Figure 8. How learning, networks and oversight fit together

**Literature map.** The left panel locates selected work on learning to coordinate, supplying network resources, and making trust-aware decisions. The right panel records which elements each selected work covers. Horizontal positions organize the literature qualitatively.

[![A qualitative research landscape paired with a categorical comparison of selected studies.](fig_literature_positioning_v7.png)](fig_literature_positioning_v7.pdf)

[Print PDF](fig_literature_positioning_v7.pdf) · [Editable SVG](fig_literature_positioning_v7.svg) · [Screen PNG](fig_literature_positioning_v7.png)

[Editable source drawing](../artifacts/camera_ready_layout/input_vectors/fig_literature_positioning_v7.svg) · [Concept figure provenance](../figures_v7/concept/concept_figure_manifest_v7.json) · [Plot or layout code](../scripts/repair_concept_layout.py) · [Replication instructions](../docs/WALKTHROUGH.md#gallery)

[Back to the contents](../README.md#folders) · [Back to the poster](#poster)
