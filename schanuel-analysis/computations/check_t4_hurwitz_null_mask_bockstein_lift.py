"""Exact low-memory checks for the Hurwitz-null mask and lift obstruction."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HURWITZ-NULL-MASK-BOCKSTEIN-LIFT-AUDIT.md"
Z, W = sp.symbols("Z W")

PDAG = sp.expand(
    -4 * W**2 * Z**3 + 6 * W**2 * Z**2 + 15 * W**2 * Z - 9 * W**2
    - 10 * W * Z**3 - 15 * W * Z**2 - 12 * W
    + Z**3 + 3 * Z**2 + 15 * Z + 21
)
H16 = sp.expand((W**8 - 1) ** 2)
G = sp.expand(PDAG * H16)


def lowering(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def exponential_jet(poly: sp.Expr, h: int) -> int:
    total = 0
    for (i, j), coefficient in sp.Poly(poly, Z, W).terms():
        if h >= i:
            total += int(coefficient) * math.factorial(h) // math.factorial(h - i) * j ** (h - i)
    return total


def coefficient_vector(poly: sp.Expr, basis: list[tuple[int, int]]) -> sp.Matrix:
    p = sp.Poly(poly, Z, W)
    return sp.Matrix([p.coeff_monomial(Z**i * W**j) for i, j in basis])


def smith(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def matrix_rows(matrix: fmpz_mat) -> list[list[int]]:
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def row_hnf_lattice(matrix: fmpz_mat) -> list[list[int]]:
    return [row for row in matrix_rows(matrix.hnf()) if any(row)]


def jet_rows(a_degree: int, b_degree: int, order: int) -> list[list[int]]:
    return [
        [
            0 if h < i else math.factorial(h) // math.factorial(h - i) * j ** (h - i)
            for j in range(b_degree + 1)
            for i in range(a_degree + 1)
        ]
        for h in range(order)
    ]


def polynomial_vector(poly: sp.Expr, a_degree: int, b_degree: int) -> list[int]:
    p = sp.Poly(poly, Z, W)
    return [
        int(p.coeff_monomial(Z**i * W**j))
        for j in range(b_degree + 1)
        for i in range(a_degree + 1)
    ]


def fixed_residue_lifts(a_degree: int, b_degree: int, order: int) -> bool:
    """Test beta_16(G)=0 by exact equality of row-HNF image lattices."""
    rows = jet_rows(a_degree, b_degree, order)
    vector = polynomial_vector(G, a_degree, b_degree)
    jets = [sum(row[k] * vector[k] for k in range(len(vector))) for row in rows]
    assert all(value % 16 == 0 for value in jets)
    target = [-value // 16 for value in jets]
    transpose = fmpz_mat(rows).transpose()
    augmented = fmpz_mat(matrix_rows(transpose) + [target])
    return row_hnf_lattice(transpose) == row_hnf_lattice(augmented)


def check_mask_and_mark() -> None:
    assert H16 == W**16 - 2 * W**8 + 1
    assert exponential_jet(H16, 0) == 0
    for h in range(1, 65):
        assert exponential_jet(H16, h) == 16**h - 2 * 8**h
        assert exponential_jet(H16, h) % 16 == 0
    assert sp.Poly(sp.expand(H16.subs(W, 2 * W) - 1), W).all_coeffs()
    assert all(int(c) % 16 == 0 for c in sp.Poly(H16.subs(W, 2 * W) - 1, W).all_coeffs())

    assert all(exponential_jet(G, h) == 0 for h in range(8))
    assert exponential_jet(G, 8) != 0
    assert all(exponential_jet(G, h) % 16 == 0 for h in range(65))

    basis = [(i, j) for j in range(19) for i in range(4)]
    old_polys = [G, lowering(G), lowering(lowering(G))]
    new_polys = [
        sp.expand(poly.subs({Z: Z + 1, W: 2 * W}, simultaneous=True))
        for poly in old_polys
    ]
    old = sp.Matrix.hstack(*(coefficient_vector(poly, basis) for poly in old_polys))
    new = sp.Matrix.hstack(*(coefficient_vector(poly, basis) for poly in new_polys))
    full = old.row_join(new)
    assert smith(old) == (1, 1, 1)
    assert smith(new) == (1, 1, 2)
    assert smith(full) == (1, 1, 1, 1, 1, 2)
    assert all(int(entry) % 2 == 0 for entry in new[:, 2])
    chi = sp.zeros(1, len(basis))
    chi[0, basis.index((0, 1))] = 1
    assert all(int(entry) % 2 == 0 for entry in chi * full)
    assert int((chi * (new[:, 2] / 2))[0]) % 2 == 1


def check_bockstein_finite_models() -> None:
    # These are exact finite statements, not an extrapolation in A, B, or T.
    assert fixed_residue_lifts(3, 18, 18)
    assert not fixed_residue_lifts(3, 18, 19)
    assert fixed_residue_lifts(4, 22, 24)
    assert not fixed_residue_lifts(4, 22, 25)
    assert fixed_residue_lifts(5, 26, 45)


def check_budget_arithmetic() -> None:
    # D exponent, T exponent, and the formal homogeneous-Siegel exponent.
    assert sp.Rational(6, 5) + sp.Rational(3, 5) == sp.Rational(9, 5)
    assert 2 * sp.Rational(27, 20) - sp.Rational(9, 5) == sp.Rational(9, 10)
    assert sp.Rational(9, 10) < 1
    # Multiplicative masks have order 6+r+2m and bidegree (3+r,2+16m).
    for r, m in ((0, 0), (7, 3), (19, 8)):
        poly = sp.expand(Z**r * PDAG * H16**m)
        expected = 6 + r + 2 * m
        assert all(exponential_jet(poly, h) == 0 for h in range(expected))
        assert exponential_jet(poly, expected) != 0
        assert sp.degree(poly, Z) == 3 + r
        assert sp.degree(poly, W) == 2 + 16 * m


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "HURWITZ_NULL_MASK_ALL_ORIGIN_JETS_MOD16: PROVED",
        "RELATIVE_SMITH_MARK_FOR_FIXED_MASK: PROVED",
        "BOCKSTEIN_LIFT_CRITERION: PROVED",
        "MULTIPLICATIVE_MASK_ACTIVE_BUDGET: INSUFFICIENT",
        "CONGRUENCE_CONSTRAINED_HERMITE_PADE_ACTIVE_LIFT: OPEN",
        "NONORIGIN_ROY_HALO_IMPROVEMENT: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_mask_and_mark()
    check_bockstein_finite_models()
    check_budget_arithmetic()
    check_report_contract()
    print("T4_HURWITZ_NULL_MASK_BOCKSTEIN_LIFT=PASS")
    print("MASK_JETS_MOD16=ALL; RELATIVE_SMITH=(1,1,1,1,1,2)")
    print("FIXED_RESIDUE_LIFT: A3_T18=YES,A3_T19=NO,A4_T24=YES,A4_T25=NO")
    print("MULTIPLICATIVE_ACTIVE_BUDGET=INSUFFICIENT")
    print("CONSTRAINED_HERMITE_PADE_ACTIVE_LIFT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
