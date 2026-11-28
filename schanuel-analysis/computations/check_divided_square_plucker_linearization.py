"""Exact checks for integral divided-square Pluecker linearization."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "DIVIDED-SQUARE-PLUCKER-LINEARIZATION-AUDIT.md"


def wedge(u: sp.Matrix, v: sp.Matrix) -> sp.Matrix:
    return sp.Matrix([
        u[i] * v[j] - u[j] * v[i]
        for i in range(u.rows) for j in range(i + 1, u.rows)
    ])


def divided_square_vector(c: sp.Matrix) -> sp.Matrix:
    values = [c[i] ** 2 for i in range(c.rows)]
    values.extend(c[i] * c[j] for i in range(c.rows) for j in range(i + 1, c.rows))
    return sp.Matrix(values)


def linearization(A: sp.Matrix, B: sp.Matrix) -> sp.Matrix:
    d = A.cols
    columns = [wedge(A[:, i], B[:, i]) for i in range(d)]
    columns.extend(
        wedge(A[:, i], B[:, j]) + wedge(A[:, j], B[:, i])
        for i in range(d) for j in range(i + 1, d)
    )
    return sp.Matrix.hstack(*columns)


def main() -> None:
    samples = (
        (
            sp.Matrix([[1, 2, 0], [0, -1, 3], [2, 1, 1], [1, 0, -2]]),
            sp.Matrix([[0, 1, 2], [2, 0, -1], [1, 3, 0], [-1, 1, 1]]),
            sp.Matrix([2, -3, 1]),
        ),
        (
            sp.Matrix([[2, -1], [1, 3], [0, 2]]),
            sp.Matrix([[1, 2], [-2, 1], [3, 0]]),
            sp.Matrix([-4, 5]),
        ),
    )
    for A, B, c in samples:
        L = linearization(A, B)
        gamma = divided_square_vector(c)
        assert L * gamma == wedge(A * c, B * c)
        assert L.cols == A.cols * (A.cols + 1) // 2
        assert L.rows == A.rows * (A.rows - 1) // 2
        H = sp.eye(L.rows)
        G = L.T * H * L
        assert (gamma.T * G * gamma)[0] == (wedge(A * c, B * c).T * wedge(A * c, B * c))[0]
        for t in (-3, 2):
            gamma_t = divided_square_vector(t * c)
            assert gamma_t == t * t * gamma
            assert (gamma_t.T * G * gamma_t)[0] == t**4 * (gamma.T * G * gamma)[0]

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "integral Gamma^2 Pluecker linearization                  PROVED",
        "no division by two / no localization                     PROVED",
        "quartic raw scaling becomes quadratic Gamma^2 Gram       PROVED",
        "actual T4 -> Gamma^2 source comparison                     OPEN",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
    ):
        assert token in text

    print({
        "integral_divided_square_identity": "PASS",
        "denominator": 1,
        "quartic_to_quadratic_scaling": "PASS",
        "DIVIDED_SQUARE_PLUCKER_LINEARIZATION": "PASS",
    })


if __name__ == "__main__":
    main()
