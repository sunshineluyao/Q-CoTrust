# Camera-ready evidence

The Singapore working paper derives a price- and quality-dependent adoption region. Its [90-cell validation](../results/adoption_validation/README.md) crosses pair fees, review fees and expert reliability with 30 paired seeds and simultaneous intervals. The results below document the earlier archived study. [Read the theorem and its three conditional theorems](tutorials/adoption-theory.md#region).

This extension preserves the V7.5 benchmark engine, original scenario configurations, seed-level evidence, adverse findings and null comparisons. It adds exploratory sensitivity analysis and technical checks; it does not establish practical quantum advantage, hardware performance or human trust.

The full-system contrast `111−000 = +0.076` includes classical controls. Matching those controls gives `111−001 = −0.003 [−0.009, +0.003]`. Simulated infrastructure reduces the ideal counterfactual: `111−101 = −0.024 [−0.032, −0.016]`. The `100/101` configurations are diagnostic ideal correlations and are not executable distributed alternatives without entanglement.

## Additional evidence

The cost grid crosses pair prices `0, .010, .025, .055, .100, .200` with review prices `.50, .95, 1.40` at review success `.96`. A separate review-success grid tests `.50, .70, .85, .96, 1.00` at pair/review prices `.055/.95`. Each setting uses three adapters, 30 paired seeds, and the original 120 training episodes, 80 evaluation episodes and 12-step horizon. This is not a full price-by-quality factorial.

Deduplicating pair-independent policies yields 3,240 distinct evaluations: 2,970 new fits and 270 archived default fits. The expanded table contains 6,210 rows, including the default condition in both suites. No seed or setting is excluded. Confidence intervals resample the 30 seed units after averaging adapters within each seed; 5,000 deterministic bootstrap draws give pointwise intervals. They do not establish a universal continuous price threshold.

Some cheaper-pair settings favor `111−001`. Across the tested cost grid, `111−101` remains negative, including at zero pair price, because availability and visibility remain finite. All matched review-quality intervals include zero. Every per-adapter estimate remains in the CSVs.

Exact weighted-game ceilings use all 16 deterministic classical strategies and an equatorial quantum optimization. The ideal coordination gaps are approximately 8.4–9.0 percentage points for the actual input distributions, before worker errors and resource costs. These are established XOR-game capability comparisons, not a new quantum-learning theorem.

The separate one-step labelled `K3` pilot retains `5/9` classical, `7/12` ideal Bell, `2/3` one-way-bit and `7/9` two-way-bit success. Mission value and pair price alter the cost boundary; timely classical communication remains stronger in the configured comparison. No robot, radio, participant, QPU or network measurement is used.

## Reproduce

From the repository root, follow the [environment setup](WALKTHROUGH.md#setup). The first command uses only standard Python. The gallery command also needs Inkscape.

```bash
python scripts/check_first_result.py
python -m qcotrust.cli verify --root .
python scripts/run_camera_ready_sensitivity.py --workers 4 --output build/prices
python scripts/rebuild_gallery.py
```

The sensitivity runner resumes completed checkpoints in `build/prices/`. Compare its `seed_metrics.csv` and `summary.csv` with [the archived sensitivity tables](../results/camera_ready_sensitivity/). The gallery builder regenerates the published figures and matched, complete role, cost-grid, review-quality and weighted-bound tables from the frozen inputs into `build/gallery/`. [Per-figure evidence and exports](../figures_camera_ready/README.md)

Review is eligibility-limited: only high-risk tasks with value at least 1.5 qualify. It has no shared queue or capacity quota. The stipulated expert accuracy, cost and latency assumptions require measurement before any field translation.

Independent validation receipts are in `artifacts/camera_ready_validation`. The original benchmark and pilot checksum manifests remain intact. Author-directed AI assistance is disclosed in `docs/AI_USE.md`.
