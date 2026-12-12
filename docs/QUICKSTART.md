# Install and reuse Q-CoTrust

[Architecture](ARCHITECTURE.md) · [Python sources](../src/qcotrust/) · [Configuration](../configs/paper_v2.json) · [Checks](SIMULATOR.md#reproduce)

Choose one of three tasks. Price one ready pair, train matched teams, or plug a local policy into the robot pilot. The simulations use a CPU and synthetic cases. No hardware credentials are required.

## 1. Install from source

Use Git and Python 3.12. Run these commands in a POSIX shell. Stay in the repository root for commands that use configs, extensions or archived results.

~~~bash
git clone https://github.com/sunshineluyao/Q-CoTrust.git
cd Q-CoTrust
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m pip check
qcotrust --help
~~~

On Windows PowerShell, use these commands after cloning and entering the directory. Activation is optional if you use the environment's executable paths.

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\qcotrust.exe price --visibility 0.96
~~~

For local development use `python -m pip install -e .`. The package installs the original benchmark and the pricing command. Optional solvers and the robot API have a separate requirements file. This guide assumes a source checkout, with access to the repository if it is private.

## 2. Change one price or quality

~~~bash
qcotrust price --visibility 0.96 --pair-price 0.055
qcotrust price --visibility 1 --pair-price 0.055
qcotrust price --visibility 0.96 --pair-price 0.04 > quote.json
~~~

| Input | Default | Meaning |
| --- | ---: | --- |
| `--visibility` | 0.96 | Strength of the specified Bell correlation, from 0 to 1 |
| `--pair-price` | 0.055 | Price charged per consumed pair |
| `--model-fee` | 0.018 | Computation charge on the pair route |
| `--certification-fee` | 0.012 | Quality check on the pair route |
| `--swing` | 4.10 | Team reward for success minus reward for failure |

The command writes one JSON object to standard output. All costs use normalized team points. A negative break-even price means even a free pair cannot recover the other charges.

| Visibility | Price | `price_at_tie` | `net_if_used` | `optional_gain` | `decision` |
| ---: | ---: | ---: | ---: | ---: | --- |
| 0.96 | 0.055 | 0.042889 | −0.012111 | 0 | keep_local |
| 1.00 | 0.055 | 0.083889 | +0.028889 | 0.028889 | use_pair |
| 0.96 | 0.040 | 0.042889 | +0.002889 | 0.002889 | use_pair |

The threshold is strict. At equality the local plan stays in place. This calculation assumes uniform independent starts, a compulsory move, no message and one ready pair. It has no expert route. See [implementation](../src/qcotrust/pricing.py) and [tests](../tests/test_price_pilot.py).

## 3. Run all eight configurations on two seeds

~~~bash
qcotrust run --config configs/paper_v2.json --seeds 0:2 --suites roles --output runs/demo
~~~

This example uses seeds 0 and 1. The command prints a JSON manifest with 48 rows, from two seeds × three tasks × eight teams. These two seeds demonstrate the interface. Use the full study for inference. Choose a fresh output directory for every run to keep the archived results intact.

| Output in `runs/demo` | How to read it |
| --- | --- |
| `seed_metrics.csv` | One task, method and seed per row. Compare net utility, success, pair use and review rates. |
| `summary.csv`, `role_contrasts.csv` | Aggregates and paired differences across configurations. Group by task before interpretation. |
| `paired_contrasts.csv`, `learning_curves.csv` | Suite-dependent outputs. The roles-only example has no learning-curve rows. |
| `config_resolved.json`, `run_manifest.json`, `result_index.json`, `checksums.sha256` | Settings, run metadata, result guide and file checksums. The CLI seed override appears in standard output and in the actual data rows. |

~~~python
import pandas as pd
df = pd.read_csv("runs/demo/seed_metrics.csv")
wide = df.pivot(index=["adapter", "seed"], columns="method", values="net_utility")
print((wide["qcot_ait"] - wide["qcot_t"]).groupby(level="adapter").mean())
~~~

To rerun the original suites with the full seed list, omit the seed and suite overrides. This is a larger job. The [90-setting training grid](../results/adoption_validation/README.md) is a separate experiment.

~~~bash
qcotrust run --config configs/paper_v2.json --output runs/full
python scripts/check_first_result.py
~~~

The last command reads the published reference scores. To change the organizational study, copy the JSON to another file, edit `quantum_pair_cost`, `escalation_cost` or `escalation_success_high_risk`, and pass the copy with `--config`. The pilot's CLI flags apply only to the price command.

## 4. Call Python or supply a new robot policy

~~~bash
python -m pip install -r requirements-benchmark.txt
python extensions/rendezvous_env.py
python extensions/solve_bounds.py
~~~

Expected checks include 576 robot episodes matching the 64 archived Mesa totals, a classical optimum of 5/9, a quantum bound of 7/12 and 525 matching option values. See [reference JSON](../extensions/bounds.json).

~~~python
from qcotrust.pricing import price_robot
from extensions.rendezvous_env import Rendezvous

print(price_robot(visibility=0.96, pair_price=0.04)["decision"])
env = Rendezvous()
obs, info = env.reset(seed=7, options={"starts": (0, 1)})
rules = {"site_0": (1, 0, 0), "site_1": (0, 1, 0)}
actions = {a: rules[a][obs[a]] for a in env.agents}
_, rewards, terminated, truncated, _ = env.step(actions)
print(rewards)  # both sites earn 1 for reaching room 2 in zero-based code
~~~

Replace either rule with a three-bit tuple. Each actor can read only its own room. The driver receives both observations for orchestration. Actions 0 and 1 select the lower and higher legal exits. Code rooms 0–2 correspond to slide rooms 1–3. Each episode terminates after the joint move. Training a policy requires a separate learner.

[Full simulator](SIMULATOR.md) · [Teaching and robotics dependencies](tutorials/robot-101/requirements.txt) · [Role controls](../src/qcotrust/policies.py) · [Audit dependencies](../requirements-audit.txt)
