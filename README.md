<div align="center">

# Q-CoTrust Adoption Benchmark

**A role-separated benchmark for responsible quantum adoption in distributed human–AI systems—and for recognizing when participation should be declined.**

`SYNTHETIC EVIDENCE` · `30 PAIRED SEEDS` · `FULL 2³ ROLE CUBE` · `K3 ROBOT PILOT` · `CPU ONLY` · `NO HARDWARE CLAIM`

</div>

## Camera-ready revision

Maintained by Luyao Zhang, Duke Kunshan University. Code: https://github.com/sunshineluyao/Q-CoTrust. Manuscript: https://github.com/sunshineluyao/NeurIPS-Quantum2.

The original full-system gain is `111−000 = +0.076`. It is a combined-system comparison. With the same classical control interface, `111−001 = −0.003 [−0.009, +0.003]`; the interval includes zero. Adding simulated infrastructure to ideal analytical correlation plus controls gives `111−101 = −0.024 [−0.032, −0.016]`. The ideal `100/101` settings are diagnostic counterfactuals and cannot be deployed at separated sites without physical entanglement.

The extension retains the original engine, configurations and archived results, adds six technical tests (23 total), and reports exploratory retraining over six pair prices × three review prices plus five review-success settings. There are 2,970 new fits, 270 reused default fits, and 6,210 expanded seed-level rows. Confidence intervals are paired across 30 seed units, averaging adapters within each seed; they are pointwise, not simultaneous. See [camera-ready evidence](docs/CAMERA_READY_EVIDENCE.md).

## What is new

Entanglement in sequential MARL and Bell/CHSH demonstrations already exist. This repository does not claim either as a first. It studies the next question: adoption.

The benchmark separates three roles that are often collapsed into one “quantum method”:

| Role | Implemented intervention | Evidence it can support | Evidence it cannot support |
|---|---|---|---|
| A — analytical method | Learned entangled correlation policy evaluated exactly | Policy-class value in the synthetic task | QPU speedup or deployability |
| I — infrastructure | Consumable noisy pair stock with generation, decay, visibility, certification, and cost | Whether analytical value survives a physical-resource model | A real quantum network |
| T — technical trust | Use/abstain/escalate gate with certification and review eligibility | Value of technical controls around adoption | Social trust, legitimacy, or accountability |

All eight A/I/T settings share the same audit-updated worker selector and strong classical coordination backbone.

V7.5 adds a literature-anchored one-step rendezvous pilot for two simulated robots on a labelled triangle. It reproduces the exact no-message classical optimum `5/9`, the published ideal Bell value `7/12`, and stronger timely classical-message controls (`2/3` with one A-to-B bit; `7/9` with one bit each way). The pilot then couples the Bell strategy to the same finite pair stock and normalized costs as the main benchmark. It is a structural application check, not a robot, radio, QPU, or human-participant experiment.

## General framework

Three stylized adapters instantiate one interface:

- `global_team`: cross-institution human–AI work authorization;
- `claim_verify`: decentralized claim and dispute verification;
- `public_response`: distributed public-interest escalation.

Each adapter has two sites with private evidence, one synthetic human and one synthetic AI worker per site, evolving true reliability, strategic over-reporting, delayed audits, task value and risk, classical communication, optional quantum roles, and eligibility-limited institutional review.

The primary causal cube is:

| Axis | Level 1 | Level 2 |
|---|---|---|
| Information | pooled | local |
| Payoff | separable | high-order parity coupling |
| Classical communication | one bit | restricted |

This framework remains useful in the all-classical `000` configuration. Quantum modules are interventions to test, not assumptions that define the application.

The intellectual contribution is the shift from asking only whether a quantum policy can coordinate to asking which role creates normalized value under matched counterfactuals. The practical implication is staged evaluation: test analytical capability, measure operational infrastructure, and preserve certification, fallback, and eligibility-limited review. These are evidence and procurement questions; the synthetic utility score is not a measurement of stakeholder welfare, legitimacy, or field benefit.

## Evidence summary

The archived study contains 30 paired seeds across:

- 3 adapters × 8 causal cells × 7 primary methods;
- 3 adapters × all 8 A/I/T role settings;
- 5 unreliable-worker levels;
- 5 pair-visibility levels.

The original estimand is paired full A+I+T minus the strong trust-aware classical backbone (111−000). The camera-ready audit foregrounds 111−001, matching the classical control interface. The expected scientific outcome is a boundary map containing positive, null, and negative regions—not universal method dominance.

CHSH is only a unit check: the tests independently recover the classical `0.75` ceiling and ideal Bell probability `0.853553…`. The evaluated application tasks use adapter-weighted input distributions.

The robot pilot separately runs 30 deterministic seeds × 20,000 missions at five pair-visibility centers. Only pair generation, decay, and inventory are stochastic; rendezvous actions are scored by exact probabilities. Under the configured high-value mission, the value-aware gate requires realized visibility above `0.972` before the modeled quantum route exceeds its incremental cost.

## Quick start

Python 3.12 is the reference runtime.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH=src
export MPLCONFIGDIR=/tmp/qcotrust-mpl
python -m unittest discover -s tests -v
python -m qcotrust.cli verify --root .
```

Regenerate all paper data figures from archived seed-level results:

```bash
python -m qcotrust.cli figures \
  --results results/reference_v2 \
  --output figures_v7
python scripts/make_clip_art_v7.py
python scripts/make_concept_figures_v7.py
python scripts/make_paper_assets_v7.py --results results/reference_v2/seed_metrics.csv --paper paper_v7
```

Regenerate the robot protocol table, finite-stock evidence, macros, and editable figure:

```bash
make robot-pilot
```

Run a fast end-to-end reviewer check:

```bash
make smoke
```

Rerun the complete experiment into `results/reference_v2`:

```bash
make reproduce
```

For a non-destructive independent rerun, pass a new output directory:

```bash
python -m qcotrust.cli run \
  --config configs/paper_v2.json \
  --output results/independent_rerun
```

## Compared methods

| Method | Purpose |
|---|---|
| Rule-based | Exact local rule using advertised reliability |
| Tabular MAPPO | Inspectable learned decentralized baseline |
| eQMARL-style ideal | Learned entangled coordinator with ideal visibility and no pair charge; intentionally optimistic |
| Trust-JMARL | Tabular learner plus delayed audit beliefs |
| Strong trust-classical | Exact coordination plus audit-updated worker selection |
| Q-CoTrust A+I+T | Selective full role system |
| Central oracle | Non-deployable upper bound with pooled truth |

Pooled information and the priced one-bit condition are additional structural classical alternatives.

## Reproducibility map

| Result | Source | Analysis | Figure/table | Status |
|---|---|---|---|---|
| Structural adoption boundary | `results/reference_v2/seed_metrics.csv`, `suite=primary` | `summary.csv`, `paired_contrasts.csv` | boundary heatmap and table | synthetic observed + derived |
| Full A/I/T cube | `suite=roles` | `role_contrasts.csv` | role panel and table | synthetic observed + derived |
| Reliability stress | `suite=trust_stress` | paired bootstrap | stress panel A | synthetic observed + derived |
| Visibility/adoption stress | `suite=fidelity_stress` | paired bootstrap | stress panels B–C | synthetic observed + derived |
| Learning curves | `learning_curves.csv` | within-seed rolling mean | learning panel | synthetic observed |
| Robot rendezvous protocol | `results/robot_pilot_v1/protocol_bounds.csv` | exhaustive deterministic enumeration + published Bell formula | robot panel B | exact analytical |
| Robot finite pair stock | `results/robot_pilot_v1/seed_metrics.csv` | paired seed summary and bootstrap intervals | robot panel C | synthetic observed + derived |

`result_index.json`, `figures_v7/source_data_mapping_v7.json`, and `artifacts/robot_pilot_v1/source_data_mapping_robot_pilot_v1.json` provide machine-readable traceability. The clip-art manifest records the provenance and checksums of every original vector asset. Separate checksum files cover the main benchmark and robot pilot. Statistical intervals aggregate adapters within paired seeds before bootstrap resampling.

## Repository map

```text
configs/                     prespecified study and smoke configurations
src/qcotrust/                adapters, policies, trust/resource model, experiments, statistics
tests/                       unit and deterministic reproduction tests
results/reference_v2/        archived seed-level evidence and checksums
results/robot_pilot_v1/      exact protocol controls and finite-stock pilot evidence
figures_v7/                  PDF/SVG/PNG figures and source-data mapping
artifacts/robot_pilot_v1/    pilot macros and machine-readable figure mapping
artifacts/visual_v7/         Spectral Quantum design system and validated original clip-art family
scripts/                     clip art, concept figures, paper tables, and release packaging
docs/                        method, data, threat, claim, and reproducibility notes
artifacts/                   audit reports and figure specifications
```

## Claim boundaries

- All empirical outcomes are synthetic simulations.
- Human and AI labels are heterogeneous synthetic worker roles; no people or deployed models were studied.
- Pilot robots are graph-state agents; no motion, sensing, radio, robot, or robot simulator was studied.
- Quantum outcomes are exact classical samples from a probability model; no QPU or network was used.
- Normalized costs are scenario parameters, not measured money, energy, latency, or carbon.
- “Trust” means audit-updated reliability and explicit controls, not interpersonal or institutional legitimacy.
- An analytical quantum benefit does not imply physical infrastructure value.
- Pre-shared entanglement carries no decision-time location message; one timely classical bit outperforms the ideal pilot strategy.
- A technically secure or certified resource does not establish the truth of evidence carried over it.

See `docs/CLAIMS_AND_LIMITATIONS.md`, `docs/METHOD_CARD.md`, `docs/DATA_CARD.md`, `docs/THREAT_MODEL.md`, and `docs/REPRODUCIBILITY.md`.

## License and citation

Code is MIT licensed. Synthetic result tables and original figures are CC BY 4.0; see `LICENSE-DATA.md`. `CITATION.cff` contains camera-ready author metadata; the original anonymous artifact remains linked above.
