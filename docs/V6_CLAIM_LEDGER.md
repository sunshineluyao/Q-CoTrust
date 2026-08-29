# V6 claim ledger

| Claim | Evidence source | Allowed wording | Prohibited inference |
|---|---|---|---|
| Hard-cell full-system contrast | `results/reference_v2/paired_contrasts.csv`; 30 paired seeds × 3 adapters | “improves over the strong classical baseline by +0.076 [0.070, 0.083] in the prespecified hard cell” | general quantum advantage |
| Pooled/high-order/restricted contrast | same | “is negative at -0.028 [-0.039, -0.018]” | universal benefit of quantum roles |
| Physical-role main effect | `results/reference_v2/role_contrasts.csv` | “I alone is near null: +0.006 [-0.001, 0.013]” | physical pairs intrinsically improve utility |
| Conditional physical role | same | “I|A,T is negative: -0.024 [-0.032, -0.016]” | entanglement is the cause of the hard-cell gain |
| Selective use | `seed_metrics.csv`; hard cell | “the full system consumes a pair on 19.6% [16.9, 22.3] of decisions” | measured hardware efficiency |
| Scope | code, configuration, method | “synthetic CPU simulation with scalar visibility and pair stock” | QPU, network-stack, density-matrix, or social-trust validation |
| Application transfer | conceptual mapping only | “candidate mapping” / “open validation requirement” | demonstrated deployment impact |

Every figure and table must preserve denominator, estimator, uncertainty, and
direction. Negative and null results are first-class evidence, not caveats hidden
in supplementary material.

