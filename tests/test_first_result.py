"""The dependency-free reader check must compare the same seeds and scenarios."""

import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.check_first_result import paired_means


class FirstResultTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'configs').mkdir()
        (self.root / 'configs/paper_v2.json').write_text(
            json.dumps({'seeds': [0, 1], 'adapters': ['a', 'b']}), encoding='utf-8'
        )
        self.path = self.root / 'results/reference_v2/seed_metrics.csv'
        self.path.parent.mkdir(parents=True)
        self.rows = [('roles', seed, scenario, method, 10 * seed + offset + value)
                     for seed in range(2) for scenario, offset in [('a', 2), ('b', 5)]
                     for method, value in [('qcot_ait', 1), ('qcot_t', 2), ('trust_classical', 0)]]

    def write_rows(self, rows):
        with self.path.open('w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(('suite', 'seed', 'adapter', 'method', 'net_utility'))
            writer.writerows(rows)

    def test_pairs_by_key_and_ignores_other_suites(self):
        self.write_rows([*reversed(self.rows), ('primary', 0, 'a', 'qcot_ait', 500)])
        result, seeds, scenarios = paired_means(self.root)
        self.assertEqual((result, seeds, scenarios), ({'111--000': 1, '111--001': -1}, 2, 2))

    def test_missing_observation_fails(self):
        self.write_rows(self.rows[1:])
        with self.assertRaisesRegex(ValueError, 'every configured seed'):
            paired_means(self.root)

    def test_duplicate_observation_fails(self):
        self.write_rows([*self.rows, self.rows[0]])
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            paired_means(self.root)
