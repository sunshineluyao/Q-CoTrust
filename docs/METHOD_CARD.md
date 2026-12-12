# Method card

[Shared application scenario](RESEARCH_MAP.md#scenario) · [RQ1 · Proof](RESEARCH_MAP.md#rq1) · [RQ2 · Counterexamples](RESEARCH_MAP.md#rq2) · [RQ3 · Experiments](RESEARCH_MAP.md#rq3) · [Tools by purpose](TOOLS.md)

## Decision problem

Each trajectory contains repeated two-site decisions. The sites receive private binary evidence, public task value and risk, and beliefs about one synthetic human and one synthetic AI worker per site. They choose intended local actions and workers; executed actions can fail according to time-varying latent reliability.

Two payoff families are evaluated:

- separable: each executed output must match its local evidence;
- high-order: the parity of the two outputs must match an adapter-specific AND/OR function of both private inputs.

## Dynamic trust

Worker reliability can enter and recover from a compromised state. Compromised workers report inflated reliability. Trust-aware methods maintain Beta–Bernoulli beliefs from delayed partial audits. This is a reliability estimator, not a psychological trust model.

## Classical paths

- Exact local deterministic policy: enumerated under each adapter’s input distribution.
- One-bit communication: one site reveals its task bit at a normalized price.
- Pooled information: both bits are available.
- Tabular MAPPO: decentralized categorical actors and centralized tabular critic using clipped PPO.
- Strong trust-classical: exact coordination plus audit-updated worker selection.
- Central oracle: true inputs and worker reliability; upper bound only.

## Quantum role A — analytical method

Four measurement angles parameterize an entangled correlation policy. The code computes exact expected parity success and applies exact expected-reward gradients. Pair-free 100/101 centrally sample an ideal nonlocal joint distribution: shared randomness cannot implement it as a separated classical protocol. These are analytical counterfactuals, not deployable alternatives.

## Quantum role I — infrastructure

A bounded stock receives pairs stochastically. Visibility is sampled around a condition center, decays in memory, and is consumed on use. Infrastructure-only uses a fixed Bell measurement rule. A+I applies learned angles to the realized visibility. Pair generation, quality, and use incur normalized costs.

## Role T — classical technical controls

A contextual gate selects:

1. strong classical action;
2. certified quantum path;
3. institutional review.

Certification requires sufficient pair visibility when I is present. Review is costly, imperfect, and eligible only for high-risk tasks whose value is at least 1.5. Ineligible review requests fall back to the classical path. T is not a claim that quantum technology creates social trust.

## Role cube

All eight `AIT` bit patterns use the same dynamic-trust worker selector and exact classical coordination backbone. This isolates role effects and interactions. Conditional contrasts include `A | I,T`, `I | A,T`, and `T | A,I`.

## External-structure robot pilot

Two simulated agents play the published one-step labelled-`K3` rendezvous game.
They observe only their own start vertices, cannot wait, do not meet on an edge,
and receive no decision-time message. The release exhaustively enumerates all
deterministic local policies, one-way one-bit protocols, and simultaneous
one-bit-each protocols. It evaluates the published Bell-state strategy and
angles exactly, then places that strategy behind the same finite pair stock,
certification rule, costs, and classical fallback used in the main benchmark.
The human-supervision interpretation is limited to setting mission value, risk,
resource thresholds, and fallback beforehand and auditing the outcome afterward.
No robot dynamics, sensor, radio, QPU, or person is simulated.

## Intended use

Use the benchmark to study quantum adoption boundaries, resource-aware abstention, matched classical counterfactuals, and evidence requirements. Do not use it to recommend a real procurement, rank workers, or automate a consequential decision.
