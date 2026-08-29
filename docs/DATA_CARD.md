# Data card: Q-CoTrust adoption benchmark

## Summary

This release contains only generated experiment data and exact protocol enumerations. It has no human-subject, organizational, financial, blockchain, emergency-response, AI-service, physical-robot, QPU, or quantum-network observations.

## Units

- One seed-level row aggregates 80 evaluation episodes for one method and condition.
- Each episode has 12 repeated two-site tasks.
- Each site has one synthetic worker labeled human and one labeled AI.
- Labels indicate different reliability and normalized cost parameters; they are not measurements of people or deployed models.
- Learning rows contain one training-episode mean for selected trainable methods in the prespecified hard condition.
- Robot-pilot seed rows aggregate 20,000 finite-pair-stock missions at one visibility center. Robot actions are scored in expectation; only pair generation, visibility, decay, and inventory are sampled.
- `protocol_bounds.csv` contains exact deterministic enumeration, a closed-form literature strategy, and a constructive full-information control; it is not observational data.

## Suites

1. `primary`: three adapters × 2×2×2 causal cube × seven methods.
2. `roles`: three adapters × all eight A/I/T role settings.
3. `trust_stress`: five unreliable-worker fractions.
4. `fidelity_stress`: five pair-visibility centers.
5. `robot_pilot_v1`: five visibility centers × 30 seeds, plus exact protocol controls.

## Variables

Key condition fields include adapter, information, payoff, communication, method, A/I/T bits, unreliable fraction, and visibility. Outcomes include net and gross utility, verified task value, success, intended coordination, resource cost, message use, analytical-policy use, pair consumption, certification, review, fallback, audit rate, trust-belief error, and used visibility.

## Generation and pairing

`src/qcotrust/adapters.py` generates exogenous trajectories from `numpy.random.SeedSequence`. Keys combine study seed, episode, adapter, stress value, and a fixed namespace. Exogenous trajectories are method independent. Policy streams are deterministic and method specific. Pairing uses the same seed and condition.

## Privacy, consent, and ethics

No personal data, scraping, crowdsourcing, copyrighted dataset, or participant interaction is involved. Consent and human-subject review are not applicable to generation. The data must not be used to infer, rank, or evaluate real workers, communities, protocols, or institutions.

## License

Generated tables and original figures: CC BY 4.0. Code: MIT.

## Limitations

- Binary evidence and actions simplify real distributed decisions.
- Adapter semantics are illustrative rather than trace calibrated.
- Trust is an audit-updated reliability belief, not social trust.
- Pair visibility is a scalar model, not measured hardware state.
- Normalized costs have no direct physical or monetary unit.
- Bootstrap intervals quantify seed variability only.
- Robot labels denote agents on a three-node graph, not physical robots or a robotics simulator.
