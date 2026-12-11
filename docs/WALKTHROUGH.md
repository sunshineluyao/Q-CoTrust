# Replicate Q-CoTrust

[![Check one result](media/button-check.png)](../README.md#reproduce-your-first-result)
[![Beginner glossary](media/button-glossary.png)](GLOSSARY.md)
[![Figures and poster](media/button-figures.png)](../figures_camera_ready/README.md)

Start with [the first result](../README.md#first-result) if you have Python and want to see what the experiment measures. Continue here to generate new observations, redraw the paper figures or change a study assumption. Commands run from the repository root, the directory containing `README.md` and `configs/`.

[What is a terminal, CSV or smoke test?](GLOSSARY.md#how-to-run-the-code)

[Set up](#setup) · [Verify and run a small study](#small) · [Regenerate figures](#gallery) · [Full study](#full) · [Robots](#robots) · [Prices and review](#prices) · [Directory index](#directory-index)

<a id="setup"></a>
## 1. Set up the simulation environment

The reference environment is Python 3.12 on a CPU. In a terminal, create an isolated environment, install the pinned numerical libraries, and install the project from this checkout.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install --no-deps -e .
```

On Windows PowerShell, use `py -3.12 -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the first two lines. Once the dependencies are installed, the experiments run offline. The figure gallery also uses the `inkscape` command for SVG (editable vector drawing), PDF and PNG (screen preview) exports. Reading the existing figures requires only a browser. [Pinned requirements](../requirements.txt) · [Package metadata](../pyproject.toml)

<a id="small"></a>
## 2. Verify the archive and run a small study

```bash
python -m qcotrust.cli verify --root .
python -m unittest discover -s tests -v
python -m qcotrust.cli all --config configs/smoke_v2.json --output build/smoke/results --figures build/smoke/figures
```

The first command checks the original study and robot pilot against their recorded checksums and model conditions. Look for `reference and robot-pilot verification: PASS`. The tests check, among other things, what a message can achieve and when a task qualifies for review. The last command trains and evaluates a reduced experiment. Open `build/smoke/results/seed_metrics.csv` for individual runs and `build/smoke/figures/fig_learning_and_hard_cell_v7.png` for its learning curves. This smaller configuration has its own estimates. [Smoke configuration](../configs/smoke_v2.json) · [Model tests](../tests/)

**How to read one observation.** A *scenario* identifies the application. A *seed* fixes a set of random conditions. A *method* identifies the decision rule. `net_utility` records the task value remaining after modeled costs. For the main comparison, the methods first face the same scenario and seed. The calculation averages differences over the three scenarios within each seed, then over the 30 seeds. [Read one actual row](GLOSSARY.md#how-to-read-the-results) · [Data dictionary](DATA_CARD.md) · [Paired analysis](../scripts/build_camera_ready_evidence.py)

<a id="gallery"></a>
## 3. Rebuild the eight paper figures

Install Inkscape and check that `inkscape --version` works. Run the gallery builder from the repository root.

```bash
python scripts/rebuild_gallery.py
```

Open `build/gallery/` for the eight SVG, PDF and PNG sets. `build/gallery/tables/` contains the generated matched-comparison, complete role, weighted-game, cost-grid and review-quality tables. The command stages copies of the input tables and drawings before calling the study’s figure generators. The archived results remain available for comparison. Fonts and graphics software can affect a PNG’s appearance. The workshop poster is a designed conference artifact. Its original PDF and screen preview are available in the gallery. [View each exhibit and its evidence](../figures_camera_ready/README.md) · [Machine-readable map](replication-map.csv)

<a id="full"></a>
## 4. Rerun the original study, or try a single seed

```bash
python -m qcotrust.cli run --config configs/paper_v2.json --seeds 0 --suites roles --output build/seed0
python -m qcotrust.cli run --config configs/paper_v2.json --output build/full
```

The first command gives 24 rows (three scenarios × eight role settings). To check them, match `seed`, `adapter` and `method` against the `suite=roles, seed=0` rows in the archived `seed_metrics.csv`. The second command runs all four suites and 30 seeds. The original run recorded 7,560 seed-level rows and 14,400 learning-curve rows in about 21 minutes on its recorded machine. Compare numeric tables across runs. Manifests also record the machine and elapsed time. [Original records](../results/reference_v2/) · [Original runtime and counts](../results/reference_v2/run_manifest.json) · [Independent seed-zero receipt](../results/reproduction_seed0_20261003/comparison.json)

**Which switches change?** A controls the rule linking the two choices, I controls the supply and price of usable pairs, and T controls quality checks, fallback and eligible review. A three-digit code lists these switches in A–I–T order, with `1` meaning on. `111` is the full system. `001` gives the conventional team the same safeguards. `000` leaves all three switches off. Ideal correlation with no modeled pair supply is an analytical diagnostic. Separately, the experiment varies how much information is shared, how the two decisions affect task value, and which messages can arrive. [Decode the switches](GLOSSARY.md#the-three-switches) · [Method card](METHOD_CARD.md) · [Full role comparisons](../results/reference_v2/role_contrasts.csv)

<a id="robots"></a>
## 5. Rerun the robot example

```bash
python scripts/run_robot_pilot_v1.py --config configs/robot_pilot_v1.json --output build/robots
```

Open `build/robots/protocol_bounds.csv`. Two simulated robots on a triangle each move once. Their chance of meeting is 5/9 using a conventional rule with no message, 7/12 using an ideal entangled pair, and 2/3 using one timely classical bit. A bit carries one yes-or-no message. `build/robots/seed_metrics.csv` and `summary.csv` describe the separate finite-supply simulation. It has 30 seeds and five levels of pair quality. [Reference protocol table](../results/robot_pilot_v1/protocol_bounds.csv) · [Figure 5](../figures_camera_ready/README.md#fig-5)

<a id="prices"></a>
## 6. Rerun pair prices, review prices and review success

```bash
python scripts/run_camera_ready_sensitivity.py --workers 4 --output build/prices
```

Using the original 30-seed evidence as input, this command fits 2,970 new configurations and reuses 270 default fits. The first experiment crosses six pair prices and three review prices at 96% review success. A separate experiment varies review success across five settings. The runner resumes `unique_runs.jsonl` in its chosen output directory after an interruption. Use a fresh directory for a fresh run. Compare `build/prices/seed_metrics.csv` (6,210 rows) and `build/prices/summary.csv` (3,312 rows) with the archived CSVs. [Reference sensitivity data](../results/camera_ready_sensitivity/) · [Interpretation of the intervals](CAMERA_READY_EVIDENCE.md) · [Figure 7](../figures_camera_ready/README.md#fig-7)

**Try a new assumption.** Copy `configs/paper_v2.json`, change one setting such as `quantum_pair_cost`, and give the run a new `--output` directory. Record the changed setting, the seeds, and the conventional strategy used for comparison. A field test would need its own observed prices, delivery times and review outcomes. [Scope and limitations](CLAIMS_AND_LIMITATIONS.md)

<a id="directory-index"></a>
## Directory index

The [root folder table](../README.md#folders) covers the top level. This index includes the nested paths so a reader can trace an output to its inputs or to the code that made it.

| Directory | What it contributes |
| --- | --- |
| [.github/](../.github/) → [workflows/](../.github/workflows/) | Checks the rendered README buttons and tables, runs the model tests, verifies the archive and regenerates plots. |
| [configs/](../configs/) | Holds the original study, reduced smoke study and robot configurations. |
| [src/](../src/) → [qcotrust/](../src/qcotrust/) | Contains the executable Python package, experiment design, simulation, analysis and plotting. |
| [scripts/](../scripts/) | Contains entry points for the first result, pilot, sensitivity study, diagrams, figure exports and packaging. |
| [tests/](../tests/) | Checks numerical bounds, simulated behavior, study configurations and deterministic reproduction. |
| [results/](../results/) → [reference_v2/](../results/reference_v2/) | Original seed observations, learning traces, paired comparisons, resolved configuration and checksums. |
| [results/robot_pilot_v1/](../results/robot_pilot_v1/) | Exact meeting probabilities plus seed observations, summaries and checksums for finite pair supply. |
| [results/camera_ready_sensitivity/](../results/camera_ready_sensitivity/) | Retrained price/review runs, matched comparisons, summaries, analytic bounds and source mappings. |
| [results/reproduction_seed0_20261003/](../results/reproduction_seed0_20261003/) | Independent original-engine role rerun for seed zero and the comparison receipt. |
| [figures_camera_ready/](../figures_camera_ready/README.md) → [poster/](../figures_camera_ready/poster/) | The eight numbered paper figures in three formats, plus the workshop poster PDF and PNG. |
| [media/](../media/) → [highlight/](../media/highlight/README.md) → [fonts/](../media/highlight/fonts/) | The 30-second film, captions, 3D scene, chart renderer and original typefaces. Run `make highlight` from the project root. [Rebuild the film from two archived tables](../media/highlight/README.md#rebuild-the-film). |
| [figures_v7/](../figures_v7/README.md) → [concept/](../figures_v7/concept/) | Earlier data plots and design versions of the framework, evidence boundaries and literature map. |
| [artifacts/](../artifacts/) → [camera_ready_layout/](../artifacts/camera_ready_layout/) → [input_vectors/](../artifacts/camera_ready_layout/input_vectors/) | The figure manifest and three source drawings for final concept-figure layout. |
| [artifacts/camera_ready_validation/](../artifacts/camera_ready_validation/) | Recorded independent numeric checks, rendered-figure audits and manuscript build checks. |
| [artifacts/release/](../artifacts/release/) | Historical claim and figure audits, manifests and reproducibility receipts. |
| [artifacts/robot_pilot_v1/](../artifacts/robot_pilot_v1/) | Maps the robot figure to input tables and provides generated paper macros. |
| [artifacts/visual_v7/](../artifacts/visual_v7/) → [clip-art-set/](../artifacts/visual_v7/clip-art-set/) | Scientific design specification, icon manifest, color proof and contact sheet. |
| [clip-art-set/assets/](../artifacts/visual_v7/clip-art-set/assets/) · [clip-art-set/previews/](../artifacts/visual_v7/clip-art-set/previews/) | Editable icon sources and their screen previews. |
| [docs/](./) → [media/](media/) | Beginner glossary, research notes and walkthrough, plus the README hero and editable SVG sources for the PNG navigation buttons. |

`build/` appears locally after running the commands. Keeping generated results there makes it easy to compare them with the committed reference data. [Return to the project](../README.md)
