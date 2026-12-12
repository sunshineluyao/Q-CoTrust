"""Retrain only the two matched teams in the default setting."""
import sys
from pathlib import Path
from statistics import mean

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from qcotrust.benchmark import train_and_evaluate
from qcotrust.config import load_config


def main():
    cfg = load_config(ROOT / 'configs/paper_v2.json')
    archive = pd.read_csv(ROOT / 'results/reference_v2/seed_metrics.csv')
    archive = archive[archive.suite == 'roles'].set_index(['seed', 'adapter', 'method'])
    paired = []
    errors = []
    for seed in cfg.seeds:
        for adapter in cfg.adapters:
            values = []
            for method in ('qcot_ait', 'qcot_t'):
                row = archive.loc[seed, adapter, method]
                score, _ = train_and_evaluate(
                    seed, adapter, 'local', 'high_order', 'restricted', method, cfg,
                    cfg.default_unreliable_fraction, cfg.default_visibility_center)
                values.append(score['net_utility'])
                errors.append(abs(values[-1] - row.net_utility))
            paired.append(values[0] - values[1])
    print(f'{len(errors)} fits, max archive error {max(errors):.3g}, '
          f'mean difference {mean(paired):+.8f} per case')
    if max(errors) > 1.e-8:
        raise ValueError('Retrained net score differs from the published archive.')


if __name__ == '__main__':
    main()
