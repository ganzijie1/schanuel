"""Low-memory checks for the linear multi-auxiliary Roy exterior lemma."""

from itertools import combinations
from math import prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    # An injective integral sampling map and a non-primitive independent pair.
    E = sp.Matrix(
        [
            [1, 0, 1, 0],
            [0, 1, 1, 0],
            [1, 1, 0, 1],
            [1, -1, 1, 2],
            [2, 1, -1, 1],
        ]
    )
    assert E.rank() == 4
    X = sp.Matrix.hstack(sp.Matrix([2, 0, 2, 0]), sp.Matrix([0, 2, 0, 2]))
    assert X.rank() == 2
    Y = E * X
    minors = [Y.extract(rows, range(2)).det() for rows in combinations(range(5), 2)]
    assert any(value != 0 for value in minors)

    # The Pluecker content is four; primitive division divides every image minor.
    x_minors = [X.extract(rows, range(2)).det() for rows in combinations(range(4), 2)]
    content = sp.gcd_list(x_minors)
    assert content == 4
    assert all(value % content == 0 for value in minors)
    primitive_minors = [value // content for value in minors]
    assert any(value != 0 for value in primitive_minors)

    # Coordinate Hadamard bound: |det| <= product of the two row norms.
    for rows, determinant in zip(combinations(range(5), 2), minors):
        row_norm_squares = [sum(Y[i, j] ** 2 for j in range(2)) for i in rows]
        assert determinant ** 2 <= prod(row_norm_squares)

    text = (ROOT / "T4-LINEAR-MULTIAUXILIARY-ROY-EXTERIOR-PROVIDER-AUDIT.md").read_text(
        encoding="utf-8"
    )
    markers = (
        "RAW_LINEAR_MULTIAUXILIARY_ROY_EXTERIOR:          PROVED",
        "ADAPTIVE_NONZERO_ROW_MINOR:                      PROVED",
        "PRIMITIVE_PLUCKER_DIVISION_PRESERVES_SMALLNESS:  PROVED",
        "ONE_FUNCTION_PRINCIPAL_POWER_USED:               FALSE",
        "FIXED_SYMMETRIC_RELATION_LABEL_PLACEMENT:        OPEN",
        "ACTUAL_T4_TOTALIZATION_SURVIVAL:                 OPEN",
        "SCHANUEL_PROVED:                                 FALSE",
    )
    for marker in markers:
        assert marker in text, marker
    print("PASS: linear multi-auxiliary Roy exterior provider")


if __name__ == "__main__":
    main()
