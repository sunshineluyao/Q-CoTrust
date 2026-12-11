# Archived benchmark results

The Singapore working paper derives a price- and quality-dependent adoption region. Its [90-cell validation](../results/adoption_validation/README.md) crosses pair fees, review fees and expert reliability with 30 paired seeds and simultaneous intervals. The results below document the earlier archived study. [Read the theorem and its three conditional theorems](tutorials/adoption-theory.md#region).

Evidence source: `results/reference_v2/seed_metrics.csv`; 30 paired seeds,
7,560 seed-level rows, and no exclusions. Intervals are nonparametric 95%
seed-bootstrap intervals with 5,000 resamples. Adapter aggregates cluster all
three adapters within seed.

## Prespecified hard cell

The hard cell combines local information, a high-order joint payoff, restricted
classical communication, dynamic reliability, costly review, and a consumable
noisy pair stock.

| Method | Net utility | Task success | Pair use |
|---|---:|---:|---:|
| Rule-based | 0.229 [0.221, 0.237] | 0.592 [0.589, 0.594] | 0.000 |
| Tabular MAPPO | 0.115 [0.100, 0.130] | 0.549 [0.543, 0.555] | 0.000 |
| eQMARL-style ideal | 0.303 [0.292, 0.314] | 0.619 [0.615, 0.624] | 1.000 |
| Trust-JMARL | 0.106 [0.088, 0.125] | 0.549 [0.542, 0.556] | 0.000 |
| Strong trust-classical | 0.313 [0.305, 0.321] | 0.628 [0.625, 0.630] | 0.000 |
| Full A+I+T | 0.389 [0.382, 0.397] | 0.710 [0.706, 0.714] | 0.196 [0.168, 0.223] |
| Central oracle | 1.295 [1.292, 1.298] | 1.000 | 0.000 |

Full A+I+T minus strong trust-classical is **+0.076
[+0.070, +0.083]**. The full system consumes a physical pair on 19.6%
[16.9, 22.3] of tasks and escalates 23.4% [22.3, 24.3]. The ideal-entanglement
baseline is intentionally optimistic because it pays no pair-stock charge.

## Structural boundary

Full A+I+T minus strong trust-classical, averaged over adapters:

| Information | Payoff | Classical communication | Paired net-utility difference |
|---|---|---|---:|
| pooled | separable | one bit | +0.009 [+0.002, +0.016] |
| pooled | separable | restricted | +0.007 [−0.000, +0.014] |
| pooled | high-order | one bit | −0.021 [−0.029, −0.014] |
| pooled | high-order | restricted | −0.028 [−0.039, −0.018] |
| local | separable | one bit | +0.036 [+0.028, +0.044] |
| local | separable | restricted | +0.006 [−0.001, +0.013] |
| local | high-order | one bit | +0.004 [−0.004, +0.012] |
| local | high-order | restricted | +0.076 [+0.070, +0.083] |

Only the local/high-order/restricted cell combines a sizable positive contrast
with meaningful pair use. The local/separable/one-bit contrast uses a pair on
only 0.6% [0.3, 0.9] of tasks, so that gain comes from technical review/fallback,
not quantum coordination.

## Complete A/I/T role cube

Relative to common setting `000`:

- analytical A alone: +0.091 [+0.083, +0.099];
- physical infrastructure I alone: +0.006 [−0.001, +0.013];
- technical-control T alone: +0.080 [+0.072, +0.088];
- A added after I+T: −0.005 [−0.011, +0.001];
- I added after A+T: −0.024 [−0.032, −0.016];
- T added after A+I: +0.081 [+0.072, +0.089];
- full `111` minus `000`: +0.076 [+0.070, +0.084].

The analytical policy class is useful in the hard cell, but the priced physical
pair model does not preserve that value at the tested quality and cost. Technical
controls contribute independently and must not be attributed to entanglement.

## Correct interpretation

These results identify a conditional synthetic adoption region. They do not
establish computational, hardware, energy, or social-trust advantage. Dynamic
trust increases stakes and makes certification/review useful; it is not itself a
necessary condition for quantum coordination. CHSH is a code-path check only.

## External-structure pilot: one-step robot rendezvous

The pilot follows the published labelled-`K3`, no-wait, no-edge-meeting,
check-later protocol. Two simulated robots start independently and uniformly,
observe only their own vertex, and make one synchronous move.

| Protocol | Decision-time classical bits | Success probability | Evidence |
|---|---:|---:|---|
| Best no-message classical policy | 0 | 0.555556 (`5/9`) | exhaustive deterministic enumeration |
| Published ideal Bell strategy | 0 | 0.583333 (`7/12`) | closed form + independent implementation |
| Best one-way one-bit protocol | 1 | 0.666667 (`2/3`) | exhaustive deterministic enumeration |
| Best simultaneous one-bit-each protocol | 2 | 0.777778 (`7/9`) | exhaustive deterministic enumeration |
| Full labelled-location sharing | 4 | 1.000000 | constructive upper control |

Under scalar visibility, the Bell strategy has
`p_Q(ν) = 1/3 + ν/4`; it beats the no-message classical optimum only for
`ν > 8/9`. With pilot value `2`, risk `1`, failure multiplier `0.70`, and the
main benchmark's total incremental quantum charge `0.085`, the value-aware
threshold is `ν > 0.972`. At visibility center `0.96`, selective pair use is
2.81% and mean net gain is +0.000190 per mission; at center `1.00`, pair use is
58.06% and mean net gain is +0.013062. These are simulated resource-accounting
results, not robot or hardware measurements.
