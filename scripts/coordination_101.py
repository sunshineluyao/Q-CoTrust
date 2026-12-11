"""Three short classroom experiments using the Q-CoTrust policies and archived results."""

import argparse
import csv
import math
import random
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from qcotrust.adapters import ADAPTERS, aggregate_target, signal_joint_probabilities
from qcotrust.boundaries import classical_xor_ceiling
from qcotrust.config import ExperimentConfig
from qcotrust.rendezvous import (
    K3_ANGLES, K3_OUTCOMES, best_classical_no_communication,
    best_classical_one_way_bit, k3_joint_probabilities, k3_quantum_success, rendezvous_win,
)

BITS = (0, 1)
CLAIM = ADAPTERS["claim_verify"]
CLAIM_A = (0.0, math.pi / 2)
CLAIM_B = (-math.pi / 4, -3 * math.pi / 4)


def bell_born_probabilities(angle_a, angle_b):
    """Project |Phi+> onto each pair of real measurement axes; return 00, 01, 10, 11."""
    def basis(angle):
        c, s = math.cos(angle / 2), math.sin(angle / 2)
        return (np.array([c, s]), np.array([-s, c]))

    state = np.array([1.0, 0.0, 0.0, 1.0]) / math.sqrt(2)
    return tuple(
        float(abs(np.vdot(np.kron(left, right), state)) ** 2)
        for left in basis(angle_a) for right in basis(angle_b)
    )


def econ_lab(on_time):
    targets = [[aggregate_target(CLAIM, x, y) for y in BITS] for x in BITS]
    uniform = np.full((2, 2), 0.25)
    prior = signal_joint_probabilities(CLAIM)
    weighted = [[prior[x, y] for y in BITS] for x in BITS]
    print("ECON / 经济学")
    separate_coins = tuple(product(BITS, repeat=2))
    common_coin = tuple((bit, bit) for bit in BITS)
    for label, pairs in (("independent / 各自掷", separate_coins), ("shared / 共同掷", common_coin)):
        meet = Fraction(sum(a == b for a, b in pairs), len(pairs))
        print(f"Two gates / 两扇门, {label}: P(meet)={meet}")
    print(f"ClaimVerify, uniform clues / 等概率线索: {classical_xor_ceiling(uniform, targets):.4f}")
    print(f"ClaimVerify, study prior / 研究设定的线索频率: {classical_xor_ceiling(weighted, targets):.4f}")
    no_message = best_classical_no_communication()[0]
    timely_bit = best_classical_one_way_bit()[0]
    print("Triangle / 三角形:", Fraction(no_message).limit_denominator(), "(no message),",
          Fraction(timely_bit).limit_denominator(), "(timely bit)")
    print(f"Try the bit / 尝试传一位: q={on_time:g}, "
          f"P(meet)={(1 - on_time) * no_message + on_time * timely_bit:.6f}")


def quantum_lab(visibility, trials, seed):
    print("QUANTUM / 量子")
    print("ClaimVerify, ideal pair and perfect execution / 理想纠缠对、无执行错误")
    for x, y in product(BITS, repeat=2):
        law = bell_born_probabilities(CLAIM_A[x], CLAIM_B[y])
        target = aggregate_target(CLAIM, x, y)
        correct = sum(p for (a, b), p in zip(K3_OUTCOMES, law) if (a ^ b) == target)
        print(f"  x={x}, y={y}: P(win)={correct:.6f}, "
              f"P(A=1)={law[2] + law[3]:.6f}, P(B=1)={law[1] + law[3]:.6f}")

    # The paper numbers rooms 1, 2, 3. Python uses indices 0, 1, 2.
    ideal = bell_born_probabilities(K3_ANGLES[0], K3_ANGLES[1])
    print("Triangle, rooms 1 and 2, ideal P(00,01,10,11) / 理想联合概率:",
          " ".join(str(Fraction(p).limit_denominator()) for p in ideal))
    print("  P(same) =", Fraction(ideal[0] + ideal[3]).limit_denominator(),
          " P(meet) = P(11) =", Fraction(ideal[3]).limit_denominator())
    rng = random.Random(seed)
    wins = 0
    for _ in range(trials):
        x, y = rng.randrange(3), rng.randrange(3)
        law = k3_joint_probabilities(x, y, visibility)
        a, b = rng.choices(K3_OUTCOMES, weights=law, k=1)[0]
        wins += rendezvous_win(x, y, a, b)
    print(f"All starts / 全部起点: v={visibility:g}, theory={k3_quantum_success(visibility):.6f}, "
          f"sample={wins}/{trials}={wins / trials:.6f} (seed={seed})")


def final_parity_success(plan_success, reliability_a, reliability_b):
    """Independent bit flips, independent of the intended plan's success."""
    return 0.5 + (plan_success - 0.5) * (2 * reliability_a - 1) * (2 * reliability_b - 1)


def ai_lab(pair_fee):
    print("AI / 人机协作")
    print("Staffing exercise / 用工算例: values include extra labor and the selected pair fee")
    for route, plan_success, fee in [("Classical / 经典", 0.75, 0), ("Pair / 纠缠对", 0.85, pair_fee)]:
        for worker, reliability, labor in [("AI", 0.8, 0), ("Human / 人", 0.95, 0.05)]:
            net = final_parity_success(plan_success, reliability, 0.8) - labor - fee
            print(f"  {route}, {worker}: {net:.3f}")
    config = ExperimentConfig()
    reward, loss = 2.0, config.failure_penalty_multiplier * 2.0 * 1.5
    quality = config.escalation_success_high_risk
    for fee in (0.50, config.escalation_cost):
        net = quality * reward - (1 - quality) * loss - fee
        print(f"Eligible case, review / 符合条件的案件复核: fee={fee:.2f}, net={net:.3f}")
    data = ROOT / "results/camera_ready_sensitivity/matched_role_contrasts.csv"
    print("Study archive / 研究存档: normalized net value per task, paired 95% interval")
    with data.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["adapter"] == "all" and row["contrast"] in {"111--000", "111--001", "111--101"}:
                print(f"  {row['contrast']}: {float(row['mean']):+.3f} "
                      f"[{float(row['ci95_low']):+.3f}, {float(row['ci95_high']):+.3f}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", choices=("econ", "quantum", "ai", "all"))
    parser.add_argument("--on-time", type=float, default=0.25, help="probability the bit arrives in time")
    parser.add_argument("--visibility", type=float, default=1.0, help="triangle pair quality, 0 to 1")
    parser.add_argument("--trials", type=int, default=3600, help="number of sampled triangle rounds")
    parser.add_argument("--seed", type=int, default=17, help="random seed for the triangle sample")
    parser.add_argument("--pair-fee", type=float, default=0, help="pair price in the staffing exercise")
    args = parser.parse_args()
    if not 0 <= args.on_time <= 1 or not 0 <= args.visibility <= 1:
        parser.error("--on-time and --visibility must lie in [0,1]")
    if args.trials < 1:
        parser.error("--trials must be positive")
    if not math.isfinite(args.pair_fee) or args.pair_fee < 0:
        parser.error("--pair-fee must be finite and nonnegative")
    if args.lesson in {"econ", "all"}:
        econ_lab(args.on_time)
    if args.lesson in {"quantum", "all"}:
        quantum_lab(args.visibility, args.trials, args.seed)
    if args.lesson in {"ai", "all"}:
        ai_lab(args.pair_fee)


if __name__ == "__main__":
    main()
