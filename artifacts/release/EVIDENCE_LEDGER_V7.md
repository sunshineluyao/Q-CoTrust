# Evidence ledger — V7 Spectral Quantum refactoring

## Governed empirical basis

| Material claim | Evidence source | Released result |
|---|---|---|
| Hard-cell full-system effect over the strong classical comparator | `results/reference_v2/seed_metrics.csv`; paired seed bootstrap | +0.076, 95% CI [+0.070, +0.083] |
| Selective resource use and escalation | Same governed hard-cell results | 19.6% pair use; 23.4% escalation |
| Pooled/high-order/restricted counterfactual | Complete causal cube | -0.028 |
| Local/high-order/one-bit counterfactual | Complete causal cube | +0.004; interval crosses zero |
| Role effects | Complete 2^3 A/I/T ablation | A only +0.091; I only +0.006; T only +0.080; I given A,T -0.024 |
| Reproducibility | Fresh independent seed-0 rerun | 252 metric rows and 480 learning rows; zero differing cells |

All 30 paired seeds remain included. The V7 work changes visual hierarchy, palette, typography, semantic vector graphics, and table styling; it does not change the frozen empirical evidence or result wording.

## Evidence and claim boundaries

- All measured outcomes are synthetic two-site simulations; no QPU, physical quantum network, field deployment, or human-subject study is represented.
- Analytical policy, simulated pair stock, and technical adoption control remain separate roles.
- Candidate application mappings and the right side of Figure 6 are hypotheses requiring new evidence.
- Figure 1 is an author-coded selected-literature synthesis, not a systematic review, citation-strength map, or priority claim.
- Solid marks denote evaluated simulation evidence; dashed paths and open endpoints denote external tests.

## Traceability

Every data figure regenerates from `seed_metrics.csv` and `learning_curves.csv`; input checksums and row counts are recorded in `figures_v7/source_data_mapping_v7.json`. The clip-art manifest records the role, evidence boundary, placement, source type, alt text, and SHA-256 checksum for all 11 original SVG assets.
