# How Q-CoTrust simulates a distributed human–AI team

[Install and run](QUICKSTART.md) · [Architecture and contribution](ARCHITECTURE.md) · [Optimization results](../extensions/bounds.json)

[Run the checks](#reproduce) · [Source](../src/qcotrust/benchmark.py) · [Design](RESEARCH_MAP.md) · [Results](../results/adoption_validation/README.md) · [Teaching pilot](tutorials/robot-101/README.md)

**What does the pair add if both teams can call the same expert?** Q-CoTrust is a purpose-built, discrete-time Python benchmark. The package is called `qcotrust`. Two sites act on partial information and share one score. A simulated human or AI can execute the local instruction at each site.

| Same cases | What changes | What the comparison estimates |
| --- | --- | --- |
| 111 versus 000 | Policy, supply and oversight | Value of the entire package |
| **111 versus 001** | Policy and supply, with oversight on both sides | **Joint incremental value of A and I** |
| Eight combinations | Switch A, I and T independently | How the contribution of one role depends on the others |

## One episode, twelve decisions

| Order | State or decision | Implementation |
| --- | --- | --- |
| 1 | Generate matched case streams for work authorization, claim verification and public response. Keep site signals private in the restricted local condition. | [Task adapters](../src/qcotrust/adapters.py) |
| 2 | Apply audits that have arrived. Decay stored pairs, drop expired pairs, admit a possible arrival and quote the best quality. | [TrustTracker](../src/qcotrust/policies.py) and [PairStock](../src/qcotrust/network.py) |
| 3 | Form the conventional plan. With **T**, a contextual decision table selects local handling, a certification attempt or expert review. Ineligible requests fall back. | [Routing and eligibility](../src/qcotrust/benchmark.py) |
| 4 | On the full pair route, **I** requires a usable, certified pair and consumes it. **A** selects learned angles from the local signals and samples the joint result. A alone can evaluate correlations analytically without operating a supply system. | [Measurement policy](../src/qcotrust/policies.py) |
| 5 | A local executor may misapply an instruction. An expert instead has the configured chance of a correct review. The environment scores the team against its predefined task rule. Sampled audits feed later reliability estimates. | [Execution and reward](../src/qcotrust/benchmark.py) |

The high-order task scores whether the two output bits have the required parity. The adapter supplies the target from the private inputs. This is a synthetic coordination test. The separate robot pilot scores whether both robots arrive in the same room. No industry is presumed to use the parity rule.

**Team score per case** = outcome value (or negative loss) − worker cost − coordination cost − audit cost. Review and pair charges depend on the route. At the policy level, compare expected net scores with the best feasible alternative under the same constraints. A learned comparator does not certify a global optimum.

## What the program learns

* **A** uses a closed-form two-qubit model. For local clues x and y, correlation is ν cos(αₓ − βᵧ), where ν denotes visibility. Each marginal is uniform. Equal readings have total probability (1 + correlation)/2. The learner updates angles by gradient ascent on expected success. The local outcomes carry no message.
* **T** uses a table indexed by the observable context. During training it explores, then updates the selected entry toward the realized net reward. A separate beta model tracks execution reliability from delayed audits.
* **I** is a finite inventory process. A new pair can be used immediately. Unused pairs deteriorate between decisions. Scarcity links today's use to later availability.
* **Comparison policies** include a tabular MAPPO-style learner. The full 111 team uses a rule-based conventional fallback, learned angles and a contextual routing table. NumPy implements numerical operations and pandas aligns results by seed and condition.

[Configuration](../configs/paper_v2.json) · [Main loop](../src/qcotrust/benchmark.py) · [Role mapping](../src/qcotrust/policies.py) · [Robot pilot](../src/qcotrust/rendezvous.py)

## What the added checks establish

The original experiment used 120 training episodes and 80 new evaluation episodes per fit. The matched study used 30 seeds and three tasks. These additional checks reuse the original design and archived data. They do not expand the empirical sample.

| Check | Why use it? | Result |
| --- | --- | --- |
| [Reference retraining](../scripts/recheck_reference.py) | Compare each default 111 and 001 fit directly with its archived net score. | All 180 net scores matched within 3.34 × 10⁻¹¹. The test fails if any absolute discrepancy exceeds 10⁻⁸. |
| [SimPy](https://simpy.readthedocs.io/en/latest/) | Its discrete-event store allows a second implementation based on birth time. Replay the first evaluation stream for each seed, task and five visibility centers, requesting never, every step or every third step. | All 16,200 inventory steps matched, before and after demand. The check covers inventory only. |
| [arch](https://arch.readthedocs.io/en/latest/bootstrap/generated/arch.bootstrap.IIDBootstrap.html) | Resample each seed's whole vector of 90 paired differences together. Use the maximum absolute standardized deviation to form simultaneous 95% intervals. | 10,000 resamples reproduced all 90 mean contrasts and band endpoints within 10⁻⁸. Full system ahead in 9, classical ahead in 24, unresolved in 57. |
| [rliable](https://github.com/google-research/rliable) | The [interquartile mean](https://arxiv.org/abs/2108.13264) checks sensitivity to extreme runs. Trim seven observations per tail in each group of 30. | Default mean −0.00315, middle-16 mean −0.00435. Signs agree in 87 of 90 settings. The three changes all occur where the original bands include zero. |

The trimmed estimate is a descriptive sensitivity check. The simultaneous intervals apply to the untrimmed means. The three sign changes occur at (pair price, review fee, expert accuracy) = (0.025, 0.50, 0.96), (0.025, 0.95, 0.70) and (0.055, 1.40, 0.85). The rliable repository is archived. The optional check pins the tested release.

<a id="reproduce"></a>

## Reproduce the checks

From the repository root in an isolated Python 3.12 environment, run the following commands.

```bash
python -m pip install -r requirements.txt -r requirements-audit.txt
python scripts/recheck_reference.py
python scripts/audit_rq3.py
python scripts/check_talk.py
```

[Audit code](../scripts/audit_rq3.py) · [Expected output](../results/adoption_validation/audit_rq3.json) · [Training grid](../results/adoption_validation/trained_grid.csv) · [Original uncertainty calculation](../scripts/summarize_adoption_grid.py)

The main advantage for this question is experimental control. Synthetic workers, prespecified signals and analytical qubit probabilities let us isolate mechanisms. Field behavior, hardware performance and superiority to general-purpose simulators remain open questions.
