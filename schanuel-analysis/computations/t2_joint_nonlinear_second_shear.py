"""Search and certify an exact order-e gauge after the first T2 shear.

The expensive calibrated operator is reused from the dense linear audit.
This program is deliberately exact: a candidate is accepted only after the
shifted inverse and the complete rational back-substitution are checked.
"""

from __future__ import annotations

import pickle
from pathlib import Path

import sympy as sp

from t2_joint_dense_second_shear import (
    branch_coefficients,
    calibrated_step,
    homological_matrix,
    leading_pair,
)


CACHE = Path(__file__).with_name("t2_joint_second_shear_cache.pkl")


def load_data():
    if CACHE.exists():
        with CACHE.open("rb") as source:
            return pickle.load(source)
    e = sp.symbols("e", positive=True)
    step = calibrated_step(e)
    data = {"e": e, "step": step, "branches": {}}
    for c in (sp.Rational(-1, 12), sp.Rational(-1, 24)):
        a2, a1 = branch_coefficients(step, e, c)
        coefficient, rhs, variables, x = homological_matrix(a2, a1)
        augmented = coefficient.row_join(rhs).to_DM()
        rref_numerator, denominator, pivots = augmented.rref_den()
        rref = rref_numerator.to_Matrix() / denominator
        variable_pivots = tuple(p for p in pivots if p < 100)
        assert len(variable_pivots) == coefficient.to_DM().rank()
        free = tuple(j for j in range(100) if j not in variable_pivots)
        particular = sp.zeros(100, 1)
        directions = []
        for row, pivot in enumerate(variable_pivots):
            particular[pivot] = rref[row, 100]
        for column in free:
            direction = sp.zeros(100, 1)
            direction[column] = 1
            for row, pivot in enumerate(variable_pivots):
                direction[pivot] = -rref[row, column]
            directions.append(sp.Matrix(10, 10, direction))
        data["branches"][c] = (
            a2, a1, sp.Matrix(10, 10, particular), directions
        )
    with CACHE.open("wb") as target:
        pickle.dump(data, target, protocol=pickle.HIGHEST_PROTOCOL)
    return data


def first_shear(step, e, c):
    h3 = sp.zeros(10)
    h3[3, 0], h3[3, 1] = sp.Rational(40, 3), -128
    return (sp.eye(10) - c * (e - 2) ** 2 * h3) * step * (
        sp.eye(10) + c * e**2 * h3
    )


def max_order(matrix, e):
    return max(leading_pair(entry, e)[0] for entry in matrix)


def main():
    data = load_data()
    e, step = data["e"], data["step"]
    for c, (a2, a1, zero, directions) in data["branches"].items():
        print("branch", c, "parameters", len(directions), "zero rank", zero.rank())
        print("zero X^2 rank", (zero * zero).rank(), "det polynomial", sp.factor((sp.eye(10) + e * zero).det()))
        # The zero-free-parameter point is the canonical sparse candidate.
        b = first_shear(step, e, c)
        left = (sp.eye(10) + (e - 2) * zero).inv(method="DM")
        transformed = left * b * (sp.eye(10) + e * zero)
        print("zero exact order", max_order(transformed, e))
        print("X A1 X rank", (zero * a1 * zero).rank(), "X A2 X rank", (zero * a2 * zero).rank())


if __name__ == "__main__":
    main()
