# Reproducibility guide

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

The test suite contains 23 tests, including exact `K3` probability,
no-message and classical-message controls, weighted XOR bounds, no-signaling,
review eligibility and quality, matched classical controls, and mission-cost boundaries.
See `CAMERA_READY_EVIDENCE.md` for the additional evidence and figure commands.

## Figure regeneration

```bash
python -m qcotrust.cli figures \
  --results results/reference_v2 \
  --output figures_v7
python scripts/make_clip_art_v7.py
python scripts/make_concept_figures_v7.py
python scripts/make_robot_pilot_assets_v1.py
```

Data figures are generated only from `seed_metrics.csv` and `learning_curves.csv`. Concept figures contain no numeric experimental result and have an explicit evidence note.

## Complete rerun

```bash
python -m qcotrust.cli run \
  --config configs/paper_v2.json \
  --output results/independent_rerun
python scripts/run_robot_pilot_v1.py \
  --config configs/robot_pilot_v1.json \
  --output results/independent_robot_pilot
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

## Negative-path checks

Verification fails if any archived result checksum changes, a required suite is missing, the full eight-setting role schema is not present, or independent classical/Bell sanity checks fail.

The same command also rejects a changed robot-pilot checksum, invalid pilot
schema, out-of-range probability, or failure to recover the exact `5/9`,
`7/12`, `2/3`, and `7/9` protocol controls.

## Paper traceability

`scripts/make_paper_assets_v7.py` generates the main result macros and semantic tables. `scripts/make_robot_pilot_assets_v1.py` regenerates the pilot macros, figure, and source mapping from archived pilot CSVs. `scripts/make_clip_art_v7.py` deterministically generates the original vector asset family before the concept diagrams are composed. Adapters are aggregated within paired seeds before interval estimation. The code release contains SVG/PDF/PNG figures; the Overleaf package uses portable PDFs plus editable SVG masters.
