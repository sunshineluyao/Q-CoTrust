# Claim ledger — V7.5

| Paper claim | Evidence | Status and boundary |
|---|---|---|
| Full A+I+T improves normalized utility in the prespecified hard cell | `results/reference_v2/seed_metrics.csv`; paired summary | Supported for 30 paired synthetic seeds only |
| Analytical A, physical I, and technical-control T effects differ | complete `2^3` role suite and `role_contrasts.csv` | Supported within the benchmark; effects are not additive or deployment estimates |
| Priced I after A+T is negative at tested settings | `I | A,T` paired contrast | Supported for configured scalar stock and normalized costs |
| Best no-message deterministic K3 policy succeeds with `5/9` | `results/robot_pilot_v1/protocol_bounds.csv`; exhaustive enumeration | Exact for the stated labelled one-move game |
| Published ideal K3 Bell strategy succeeds with `7/12` | closed form plus independent implementation tests | Exact analytical strategy value; not hardware evidence |
| Quantum strategy beats no-message classical iff `ν > 8/9` | `p_Q(ν)=1/3+ν/4` | Exact under the scalar Werner interpolation only |
| A timely one-way bit reaches `2/3`, above ideal quantum | exhaustive one-way protocol enumeration | Exact; rules out “quantum beats available communication” wording |
| Resource-aware pilot requires realized `ν > .972` | configured utility span and `.085` incremental charge | Derived scenario threshold, not a procurement threshold |
| Center `1.00` yields 58.1% pair use and `+.0131` mean net gain | 30 × 20,000 finite-stock missions | Synthetic stock evidence; no robot/QPU/network population inference |
| Human supervision remains authoritative | protocol specification: preset value/risk/fallback; post-mission audit | A design interpretation, not a human-subject result |
| The work establishes field or social benefit | no such evidence collected | Explicitly unsupported |

Every quantitative paper value is generated as a macro or read from an archived
CSV. No result is transcribed from a plot.
