"""Post-paper checks of the stock model and matched RQ3 contrasts. No retraining."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import simpy
from arch.bootstrap import IIDBootstrap
from rliable.metrics import aggregate_iqm

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from qcotrust.adapters import generate_episode
from qcotrust.config import load_config
from qcotrust.network import PairStock


def stock_check(config, scenario, center, period):
    """Replay exogenous inputs. SimPy stores birth times instead of decaying in place."""
    env = simpy.Environment()
    store = simpy.FilterStore(env, capacity=config.maximum_pair_stock)
    source = PairStock(config, center)

    def value(item):
        born, initial = item
        return initial * config.pair_memory_decay ** (env.now - born)

    def check():
        np.testing.assert_allclose(sorted(source.stock), sorted(map(value, store.items)),
                                   atol=1e-12, rtol=0)

    def process():
        for t, (u, v) in enumerate(zip(scenario.pair_generation_uniform,
                                        scenario.pair_visibility_uniform, strict=True)):
            source.advance(u, v)
            for item in list(store.items):
                if value(item) < config.minimum_usable_visibility:
                    yield store.get(lambda x: x == item)
            if u < config.pair_generation_probability and len(store.items) < store.capacity:
                quality = center + (2 * v - 1) * config.pair_visibility_half_width
                yield store.put((env.now, min(1., max(0., quality))))
            check()
            quote = source.quote()
            best = max(map(value, store.items), default=0.)
            assert quote.available == bool(store.items) and abs(quote.visibility - best) < 1e-12
            if period and t % period == 0:
                if quote.available and quote.visibility >= config.minimum_certified_visibility:
                    source.consume(quote)
                if store.items and best >= config.minimum_certified_visibility:
                    yield store.get(lambda x: value(x) == best)
            check()
            yield env.timeout(1)

    env.process(process())
    env.run()
    assert env.now == config.horizon
    return env.now


def main():
    cfg = load_config(ROOT / 'configs/paper_v2.json')
    ticks = sum(stock_check(cfg, generate_episode(seed, 100_000, task, cfg), center, period)
                for seed in cfg.seeds for task in cfg.adapters for center in cfg.visibility_centers
                for period in (0, 1, 3))
    folder = ROOT / 'results/adoption_validation'
    keys = ['pair_cost', 'review_cost', 'review_quality']
    paired = pd.read_csv(folder / 'paired_seeds.csv.gz').pivot(
        index='seed', columns=keys, values='net_utility')
    grid = pd.read_csv(folder / 'trained_grid.csv').set_index(keys).loc[paired.columns]
    data = paired.to_numpy()
    assert data.shape == (30, 90) and np.isfinite(data).all()
    mean = data.mean(axis=0)
    se = data.std(axis=0, ddof=1) / np.sqrt(len(data))
    assert (se > 0).all()
    # Each bootstrap draw preserves the 90 contrasts for each sampled seed.
    bs = IIDBootstrap(data, seed=20261212)
    maxima = [np.max(np.abs((args[0].mean(axis=0) - mean) / se))
              for args, _ in bs.bootstrap(10000)]
    critical = np.quantile(maxima, .95)
    lo, hi = mean - critical * se, mean + critical * se
    for estimates, field in [(mean, 'net_gain'), (lo, 'sim95_low'), (hi, 'sim95_high')]:
        np.testing.assert_allclose(estimates, grid[field], atol=1e-8, rtol=0)
    iqm = np.array([aggregate_iqm(data[:, [column]]) for column in range(data.shape[1])])
    i = paired.columns.get_loc((.055, .95, .96))
    result = dict(stock_steps=ticks, bootstrap_draws=10000, cells=len(mean),
                  full_leads=int(sum(lo > 0)), classical_leads=int(sum(hi < 0)),
                  unresolved=int(sum((lo <= 0) & (hi >= 0))),
                  same_sign_mean_iqm=int(sum(np.sign(iqm) == np.sign(mean))),
                  default_mean=round(float(mean[i]), 8), default_iqm=round(float(iqm[i]), 8))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
