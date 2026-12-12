import unittest
from fractions import Fraction
from qcotrust.pricing import price_robot
from qcotrust.rendezvous import best_classical_no_communication, k3_quantum_success


class PilotPriceTest(unittest.TestCase):
    def test_two_cases(self):
        self.assertEqual(price_robot()["decision"], "keep_local")
        self.assertEqual(price_robot()["optional_gain"], 0)
        self.assertAlmostEqual(price_robot()["net_if_used"], -109 / 9000)
        self.assertAlmostEqual(price_robot(1)["net_if_used"], 13 / 450)
        self.assertEqual(price_robot(1)["decision"], "use_pair")
        self.assertEqual(price_robot(.96, .04)["decision"], "use_pair")

    def test_exact_boundary(self):
        tie = price_robot(1, Fraction(151, 1800))
        self.assertEqual(tie["net_if_used"], 0)
        self.assertEqual(tie["decision"], "keep_local")

    def test_invalid(self):
        for kwargs in ({"visibility": -1}, {"visibility": 1.1},
                       {"pair_price": -1}, {"swing": 0}, {"model_fee": "nan"}):
            with self.assertRaises(ValueError):
                price_robot(**kwargs)

    def test_values_against_original_pilot(self):
        for vis in (0., .55, .90, .96, 1.):
            priced = price_robot(vis)
            self.assertAlmostEqual(priced["pair_success"], k3_quantum_success(vis))
            self.assertAlmostEqual(priced["local_success"], best_classical_no_communication()[0])
