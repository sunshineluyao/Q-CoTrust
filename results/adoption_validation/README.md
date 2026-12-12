# Adoption region, three conditional parameter regions and validation

[Reading path](../../README.md#route) · [5 · Results](../../README.md#results) · [Next → 6 · Intellectual merits](../../README.md#merits)

The general question is whether a consuming, information-feasible policy can beat every conventional policy with the same deadline and review rights. The theorem gives a set of inequalities. One posted price locates one institution in that set. [Proof and 101](../../docs/tutorials/adoption-theory.md#region) · [Working paper and source](../../docs/working-paper/README.md)

| Exercise | What varies | What is evaluated |
| --- | --- | --- |
| Solved, eligible ClaimVerify case | Seven pair fees, five review fees, five expert accuracies and three Bell visibilities, making 525 cases | Direct enumeration checks the one-case adoption formula. A separate sample of 30 × 4,096 uniform flag pairs, Bell measurements and expert outcomes evaluates the selected policies. |
| Full learned system (111) versus classical with equal safeguards (001) | Six pair prices × three review prices × five high-risk expert accuracies, making 90 cells | Three adapters and 30 paired seeds per cell. Each unique method fit used 120 training episodes, 80 evaluation episodes, and 12 steps per episode. |

The original sensitivity release covers 18 cost-grid cells at expert accuracy .96 and five expert accuracies at a single price pair. They overlap in one cell. We reuse 2,610 unique matched-method fits and train 6,840 missing fits with the unchanged benchmark engine. The 9,450 distinct fits supply both policies at every cell. Classical policies consume zero pairs, so an identical classical fit can be used across pair prices. The 22 overlapping archived net-gain means agree to the published decimal precision. The source engine, input configuration and archived records are those at [a933870](https://github.com/sunshineluyao/Q-CoTrust/tree/a933870a78a0e12a9ac8454aee27919a8f3ee9fd). Prices are normalized points per resource use. Demographic and field-hardware outcomes are outside these data.

## Read one cell

Aggregate within seed by giving ClaimVerify, GlobalTeam and PublicResponse equal weight. A net gain means the trained 111 score minus the 001 score; negative values are retained. Each interval is two-sided. The pointwise interval uses 5,000 percentile bootstrap draws. The 90-cell simultaneous band uses 10,000 resamples of the same seed indices for every cell and the 95th percentile of the maximum absolute centered deviation divided by the original seed standard error. The separate family of 90 shape contrasts uses the same method for endpoint averages and individual endpoint-minus-middle differences. The two families have independent random seeds. These approximate intervals describe between-seed variability in the synthetic benchmark.

| File | Contents |
| --- | --- |
| [trained_grid.csv](trained_grid.csv) | All 90 net differences, two kinds of intervals, mean gross gain, cost difference, achieved accuracy gain and resource use. |
| [paired_seeds.csv.gz](paired_seeds.csv.gz) | 30 adapter-averaged differences per cell. |
| [unique_fits.csv.gz](unique_fits.csv.gz) | 9,450 distinct method, adapter and seed results; a source flag separates archived and newly trained fits. |
| [review_shape.csv](review_shape.csv) | Direct paired tests of the middle review fee versus the endpoints at each price and accuracy. |
| [theory_grid.csv](theory_grid.csv) and [checks](theory_checks.json) | Signed consumption margins, optional adoption gains, optimal routes, simulated gains and Monte Carlo errors in the one-case model. |
| [manifest.json](manifest.json) | Parameter values, run counts and training budget. |

## Conditional slices
For each of 525 cases we held two coordinates fixed and classified the third by Theorems 1a–1c. All three indicators agree with the independently enumerated route values. The checks include exact break-even equalities, an empty region, the upper probability endpoint, and a disconnected interval for a different policy menu. [Membership data](conditional_slices.csv) · [Three conditional theorems and diagrams](../../docs/tutorials/adoption-theory.md#slices)

The conditional-slice CSV gives the pair-price ceiling, review-fee floor and expert-accuracy ceiling before intersection with each parameter's domain. For the review and accuracy slices, first require the local-gate column to be true. Every boundary comparison is strict.

## Reproduce

Run from the repository root in Python 3.12 after installing the project requirements. The price sweeps use the CPU. The training script keeps a row-level checkpoint in the chosen output directory; a rerun resumes there. The plots use the output of the simultaneous-band calculation.

```sh
python -m pip install -r requirements.txt
PYTHONPATH=src python scripts/validate_adoption_grid.py --workers 4 --out results/adoption_validation
python scripts/summarize_adoption_grid.py --out results/adoption_validation
python scripts/verify_adoption_theorem.py --out results/adoption_validation
python scripts/conditional_adoption_regions.py --data results/adoption_validation --figures docs/tutorials/figures
python scripts/plot_adoption_regions.py --data results/adoption_validation --figures docs/tutorials/figures
```

[Reading path](../../README.md#route) · [5 · Results](../../README.md#results) · [Next → 6 · Intellectual merits](../../README.md#merits)
