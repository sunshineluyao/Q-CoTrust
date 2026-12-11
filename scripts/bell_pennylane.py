"""Simulate local X–Z measurements of a Bell pair with PennyLane."""
import argparse
import math

import pennylane as qml


@qml.qnode(qml.device("default.qubit", wires=2))
def circuit(alice, bob):
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0, 1])
    # Undo each measurement-basis rotation before computational-basis readout.
    qml.RY(-alice, wires=0)
    qml.RY(-bob, wires=1)
    return qml.probs(wires=[0, 1])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alice", type=float, default=0, help="A's axis in degrees")
    parser.add_argument("--bob", type=float, default=60, help="B's axis in degrees")
    args = parser.parse_args()
    angles = tuple(map(math.radians, (args.alice, args.bob)))
    observed = circuit(*angles)
    correlation = math.cos(angles[0] - angles[1])
    expected = [(1 + sign * correlation) / 4 for sign in (1, -1, -1, 1)]
    for label, probability, target in zip(("00", "01", "10", "11"), observed, expected):
        if not math.isclose(float(probability), target, abs_tol=1e-12):
            raise ArithmeticError(f"Born-rule mismatch for {label}")
        print(f"P({label}) = {probability:.6f}")
    print(f"P(same) = {observed[0] + observed[3]:.6f}")
    print(f"P(B=1) = {observed[1] + observed[3]:.6f}")
