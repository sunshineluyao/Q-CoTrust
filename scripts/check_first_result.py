"""Recalculate the two default-price adoption contrasts using Python's standard library."""

import csv
import json
from math import isclose, isfinite
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
COMPARISONS = {
    '111--000': ('trust_classical', 'Classical team without safeguards'),
    '111--001': ('qcot_t', 'Classical team with equal safeguards'),
}


def paired_means(root):
    settings = json.loads((root / 'configs/paper_v2.json').read_text(encoding='utf-8'))
    methods = {method for method, _ in COMPARISONS.values()} | {'qcot_ait'}
    expected = {(seed, scenario, method) for seed in settings['seeds']
                for scenario in settings['adapters'] for method in methods}
    observations = {}
    with (root / 'results/reference_v2/seed_metrics.csv').open(newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            if row['suite'] != 'roles' or row['method'] not in methods:
                continue
            key = int(row['seed']), row['adapter'], row['method']
            value = float(row['net_utility'])
            if key in observations or not isfinite(value):
                raise ValueError(f'Duplicate or non-finite observation for {key}')
            observations[key] = value
    if observations.keys() != expected:
        raise ValueError('The role comparison requires every configured seed, scenario and method exactly once.')
    means = {}
    for contrast, (other, _) in COMPARISONS.items():
        means[contrast] = mean(
            mean(observations[seed, scenario, 'qcot_ait'] - observations[seed, scenario, other]
                 for scenario in settings['adapters']) for seed in settings['seeds']
        )
    return means, len(settings['seeds']), len(settings['adapters'])


def main():
    means, seeds, scenarios = paired_means(ROOT)
    archived = ROOT / 'results/camera_ready_sensitivity/matched_role_contrasts.csv'
    with archived.open(newline='', encoding='utf-8') as f:
        reference = {row['contrast']: row for row in csv.DictReader(f) if row['adapter'] == 'all'}
    print(f'{seeds} paired seeds, {scenarios} scenarios. Full system minus classical, net value per task.')
    for contrast, (_, label) in COMPARISONS.items():
        row = reference[contrast]
        if int(row['n_pairs']) != seeds or not isclose(means[contrast], float(row['mean']), abs_tol=1e-9, rel_tol=0):
            raise ValueError(f'The recomputed mean disagrees with the archive for {contrast}.')
        interval = f"[{float(row['ci95_low']):+.3f}, {float(row['ci95_high']):+.3f}]"
        print(f'{label}: {means[contrast]:+.3f}  (archived 95% interval {interval})')
    print('Both recomputed means match the archived estimates.')


if __name__ == '__main__':
    main()
