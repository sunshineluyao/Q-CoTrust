# Reproducibility guide

Start with the [guided walkthrough](WALKTHROUGH.md) or [recalculate the first result](../README.md#first-result) using only standard Python.

## Reference environment

- Python 3.12
- NumPy 2.3.5
- pandas 2.2.3
- SciPy 1.17.0
- Matplotlib 3.10.8
- CPU only; no GPU, QPU, account, credential, or network access required

## Fast verification

```bash
export PYTHONPATH=src
export MPLCONFIGDIR=/tmp/qcotrust-mpl
python -m unittest discover -s tests -v
python -m qcotrust.cli verify --root .
make smoke
```

The original 23 benchmark tests cover exact `K3` probability,
no-message and classical-message controls, weighted XOR bounds, no-signaling,
review eligibility and quality, matched classical controls, and mission-cost boundaries. Three reader-check tests cover row order, missing observations and duplicate observations.
See `CAMERA_READY_EVIDENCE.md` for the additional evidence and figure commands.

## Figure regeneration

After installing the pinned dependencies and Inkscape, `python scripts/rebuild_gallery.py` draws the eight final figures into `build/gallery/` and the derived tables into `build/gallery/tables/`. Numerical panels use original and pilot seed rows, learning traces, exact robot controls or the retrained sensitivity summaries. Concept figures use the archived editable drawings. [Figures and input files](../figures_camera_ready/README.md) · [Machine-readable map](replication-map.csv)

## Complete rerun

```bash
python -m qcotrust.cli run \
  --config configs/paper_v2.json \
  --output build/full
python scripts/run_robot_pilot_v1.py \
  --config configs/robot_pilot_v1.json \
  --output build/robots
```

The complete archived study uses 30 seeds and four suites. `run_manifest.json` records row counts, versions, platform, elapsed time, evidence scope, and exclusions.

## Determinism

- Exogenous episodes are keyed by study seed, episode index, adapter, and stress condition.
- Policy randomness is keyed separately by method and condition.
- All compared methods receive identical exogenous trajectories in a paired unit.
- Stable ordering and fixed decimal output make rerun comparison exact on the reference environment.
- `checksums.sha256` covers every file used by `verify`.

## Expected reference outputs

```text
results/reference_v2/seed_metrics.csv
results/reference_v2/learning_curves.csv
results/reference_v2/summary.csv
results/reference_v2/paired_contrasts.csv
results/reference_v2/role_contrasts.csv
results/reference_v2/config_resolved.json
results/reference_v2/run_manifest.json
results/reference_v2/result_index.json
results/reference_v2/checksums.sha256
figures_v7/*.pdf
figures_v7/*.svg
figures_v7/*.png
figures_v7/source_data_mapping_v7.json
figures_v7/concept/*_v7.{pdf,svg,png}
artifacts/visual_v7/clip-art-set/clip-art-manifest.json
results/robot_pilot_v1/protocol_bounds.csv
results/robot_pilot_v1/seed_metrics.csv
results/robot_pilot_v1/summary.csv
results/robot_pilot_v1/config_resolved.json
results/robot_pilot_v1/run_manifest.json
results/robot_pilot_v1/checksums.sha256
artifacts/robot_pilot_v1/source_data_mapping_robot_pilot_v1.json
```

## Verification on 11 December 2026

On Python 3.12 with the pinned numerical libraries, all 26 tests passed, both frozen benchmark checks passed, and the reduced simulation completed. Recomputing the seed-zero role suite reproduced all 24 rows’ numeric fields. A fresh robot pilot reproduced the exact protocol, seed and summary CSVs byte for byte. The price and review rerun reproduced all 6,210 seed-level rows and all 3,312 summary rows byte for byte. The original full four-suite study was checked against its archived checksums. Its fresh rerun here covered the seed-zero role comparison.

All eight rebuilt SVGs produced the same pixels as their committed SVG masters when rendered locally with Inkscape 1.4. Six published PNG previews also matched pixel for pixel. The robot and stress-test previews had small raster differences from the stored PNGs. The gallery embeds the published files. [Per-result index](replication-map.csv)

## Negative-path checks

Verification fails if any archived result checksum changes, a required suite is missing, the full eight-setting role schema is not present, or independent classical/Bell sanity checks fail.

The same command also rejects a changed robot-pilot checksum, invalid pilot
schema, out-of-range probability, or failure to recover the exact `5/9`,
`7/12`, `2/3`, and `7/9` protocol controls.

## Paper traceability

`scripts/make_paper_assets_v7.py` generates the main result macros and semantic tables. `scripts/make_robot_pilot_assets_v1.py` regenerates the pilot macros, figure, and source mapping from archived pilot CSVs. `scripts/make_clip_art_v7.py` deterministically generates the original vector asset family before the concept diagrams are composed. Adapters are aggregated within paired seeds before interval estimation. The code release contains SVG/PDF/PNG figures; the Overleaf package uses portable PDFs plus editable SVG masters.
