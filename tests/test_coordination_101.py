"""Keep the tutorial's state-vector convention and staffing example tied to the worked cases."""

import math
import unittest
from itertools import product

import numpy as np

from qcotrust.rendezvous import K3_ANGLES, k3_joint_probabilities
from scripts.coordination_101 import CLAIM_A, CLAIM_B, bell_born_probabilities, final_parity_success


class TutorialChecks(unittest.TestCase):
    def test_born_projection_has_the_repository_room_and_bit_order(self):
        for x, y in product(range(3), repeat=2):
            born = bell_born_probabilities(K3_ANGLES[x], K3_ANGLES[y])
            np.testing.assert_allclose(born, k3_joint_probabilities(x, y), atol=1e-14)
        np.testing.assert_allclose(
            bell_born_probabilities(K3_ANGLES[0], K3_ANGLES[1]), [3/8, 1/8, 1/8, 3/8],
            atol=1e-14,
        )

    def test_direct_or_axes_win_every_type_and_leave_both_local_bits_fair(self):
        for x, y in product(range(2), repeat=2):
            p00, p01, p10, p11 = bell_born_probabilities(CLAIM_A[x], CLAIM_B[y])
            success = p01 + p10 if (x or y) else p00 + p11
            self.assertAlmostEqual(success, (1 + 1 / math.sqrt(2)) / 2)
            self.assertAlmostEqual(p10 + p11, 0.5)
            self.assertAlmostEqual(p01 + p11, 0.5)

    def test_staffing_indifference_price_after_worker_cost(self):
        classical = max(final_parity_success(0.75, r, 0.8) - cost
                        for r, cost in ((0.8, 0), (0.95, 0.05)))
        pair = max(final_parity_success(0.85, r, 0.8) - cost
                   for r, cost in ((0.8, 0), (0.95, 0.05)))
        self.assertAlmostEqual(classical, 0.590)
        self.assertAlmostEqual(pair, 0.639)
        self.assertAlmostEqual(pair - classical, 0.049)
