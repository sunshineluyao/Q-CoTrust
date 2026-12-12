"""Additional numerical optimization checks. Rebuilds no learned-policy estimates."""
from itertools import product
from pathlib import Path
import json
import math
import sys

import cvxpy as cp
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcotrust.rendezvous import best_classical_no_communication, k3_quantum_success


def solve(expression, constraints, solver):
    problem = cp.Problem(cp.Maximize(expression), constraints)
    kwargs = {"tol_gap_abs": 1e-10, "tol_feas": 1e-10, "tol_gap_rel": 1e-10} if solver == "CLARABEL" else {}
    value = problem.solve(solver=solver, **kwargs)
    if problem.status != cp.OPTIMAL:
        raise ArithmeticError((solver, problem.status))
    return float(value)


def robot():
    # Build the payoff tensor from adjacency, independently of the pilot implementation.
    neighbors = [[j for j in range(3) if j != i] for i in range(3)]
    W = np.zeros((3, 3, 2, 2))
    for x, y, a, b in np.ndindex(W.shape):
        W[x, y, a, b] = neighbors[x][a] == neighbors[y][b]
    rules = list(product(range(2), repeat=3))
    payoffs = np.array([sum(W[x, y, f[x], g[y]] for x, y in product(range(3), repeat=2))
                        for f, g in product(rules, repeat=2)]) / 9
    mixture = cp.Variable(64, nonneg=True)
    classic = solve(payoffs @ mixture, [cp.sum(mixture) == 1], "HIGHS")
    # Fourier expansion for binary local actions. Marginal terms cancel for uniform starts.
    signs = np.array([1, -1])
    assert np.all(np.einsum('xyab,a->x', W, signs) == 0)
    assert np.all(np.einsum('xyab,b->y', W, signs) == 0)
    corr = np.einsum('xyab,a,b->xy', W, signs, signs) / 36
    offset = W.sum() / 36
    # A 6x6 Gram relaxation bounds all binary quantum correlations in this game.
    gram = cp.Variable((6, 6), symmetric=True)
    ceiling = solve(offset + cp.sum(cp.multiply(corr, gram[:3, 3:])),
                    [gram >> 0, cp.diag(gram) == 1], "CLARABEL")
    # Analytic certificate: 36*corr = 3I - vv^T. Largest eigenvalue is 3.
    v = np.array([1, -1, 1])
    np.testing.assert_allclose(36 * corr, 3 * np.eye(3) - np.outer(v, v))
    np.testing.assert_allclose([classic, ceiling], [5/9, 7/12], atol=1e-8, rtol=0)
    np.testing.assert_allclose([classic, ceiling], [best_classical_no_communication()[0],
                               k3_quantum_success()], atol=1e-8, rtol=0)
    trace = pd.read_csv(ROOT / "docs/tutorials/robot-101/bell-actions.csv")
    assert len(trace) == 36
    attained = (trace.meet * trace.conditional_probability).sum() / 9
    assert abs(attained - ceiling) < 1e-8
    cfg = json.loads((ROOT / "configs/paper_v2.json").read_text())
    fixed = cfg["quantum_model_cost"] + cfg["certification_cost"]
    price = cfg["quantum_pair_cost"]
    def premium(vis):
        return 4.10 * (k3_quantum_success(vis) - classic) - fixed
    return {"classical_lp": round(classic, 9), "quantum_sdp": round(ceiling, 9),
            "pennylane_witness": round(float(attained), 9),
            "model_fee": cfg["quantum_model_cost"], "certification_fee": cfg["certification_cost"],
            "pair_price": price, "break_even_visibility": round(4 * (classic + (fixed+price)/4.1 - 1/3), 9),
            "by_visibility": {str(nu): {"max_pair_price_at_tie": round(premium(nu), 9),
                                         "net_if_used": round(premium(nu)-price, 9)}
                              for nu in (.96, 1.)}}


def claim():
    # One independent simplex per case, no learned team policies or shared budgets.
    data = pd.read_csv(ROOT / "results/adoption_validation/theory_grid.csv")
    assert len(data) == 525
    scores = np.column_stack([np.full(len(data), 4.1*.75-2.1),
                             4.1 * data.review_success-2.1-data.review_price,
                             4.1 * (.5+data.pair_visibility/(2*math.sqrt(2)))-2.1-data.pair_price])
    def optimized(k):
        lottery = cp.Variable((len(data), k), nonneg=True)
        obj = cp.sum(cp.multiply(lottery, scores[:, :k]), axis=1)
        solve(cp.sum(obj), [cp.sum(lottery, axis=1) == 1], "HIGHS")
        return obj.value
    base, expanded = optimized(2), optimized(3)
    diff = expanded - base
    np.testing.assert_allclose(base, data[['net_classical', 'net_review']].max(axis=1), atol=1e-9, rtol=0)
    np.testing.assert_allclose(diff, data.optional_pair_gain, atol=1e-9, rtol=0)
    np.testing.assert_array_equal(diff > 1e-9, data.pair_minus_best_alternative > 1e-9)
    return {"settings": len(data), "strict_gains": int((diff > 1e-9).sum()),
            "matched_option_values": int((abs(diff - data.optional_pair_gain) < 1e-9).sum())}


if __name__ == "__main__":
    print(json.dumps({"robot": robot(), "eligible_case": claim()}, indent=2))
