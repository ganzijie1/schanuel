"""All-parameter separation of local T2 data from the actual orbit.

The central compatibility rows K_B and the invariant quotient rows QG_d
are transverse for every legal parameter.  Sparse bordered determinants
prove this without forming a symbolic 20 by 20 inverse.  Linear algebra
then produces, for every B, four-planes satisfying the same quotient-rank
condition as the actual orbit while being annihilated by K_B.  Thus no
collection of the currently proved local rank statements can imply central
transversality; an orbit-specific theorem is logically indispensable.
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from t2_defect_quotient_minor import QUOTIENT
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_local_mode_pair_determinant import (
    expected_factorization,
    selected_mode_block,
)


CHART = (0, 1, 2, 4)


def selector(rows: tuple[int, int]) -> sp.Matrix:
    result = sp.zeros(2, 20)
    result[0, rows[0]] = 1
    result[1, rows[1]] = 1
    return result


def bordered_minor(j: sp.Symbol, parity: str) -> sp.Expr:
    """Compute det([K;QG][:,CHART]) by one sparse Schur complement."""
    if parity == "odd":
        left_mode = 2 * j - 2
        coordinate_rows = (18, 19)
    elif parity == "even":
        left_mode = 2 * j
        coordinate_rows = (8, 9)
    else:
        raise ValueError(parity)

    left = selected_mode_block(j, left_mode).row_join(
        selected_mode_block(j, left_mode + 1)
    )
    right = selected_mode_block(j, left_mode + 2)
    quotient_chart = (
        QUOTIENT * diagonal_powers(j, UPPER_COL_J)
    )[:, list(CHART)]

    # If S=-left^{-1} right, then K consists of the selected two rows of S.
    # The Schur complement of ``left`` is [K;QG] on the fixed chart, up to
    # the harmless sign from the displayed block convention.
    bordered = left.row_join(right[:, list(CHART)])
    bordered = bordered.col_join(
        selector(coordinate_rows).row_join(sp.zeros(2, 4))
    )
    bordered = bordered.col_join(
        sp.zeros(2, 20).row_join(quotient_chart)
    )
    determinant = DomainMatrix.from_Matrix(
        bordered
    ).to_field().det().as_expr()
    local_determinant = expected_factorization(
        j, left_mode, left_mode + 1
    )
    return sp.factor(determinant / local_determinant)


def positive_after_shift(polynomial: sp.Expr, j: sp.Symbol, start: int) -> bool:
    x = sp.symbols("x", nonnegative=True)
    return all(
        coefficient > 0
        for coefficient in sp.Poly(
            sp.expand(polynomial.subs(j, x + start)), x
        ).all_coeffs()
    )


def verify_abstract_countermodel() -> None:
    """A coordinate model of the all-B linear-algebra construction.

    Once rank K=2 and rank[K;A]=4, a basis change puts the pair into this
    form.  The chosen four-plane lies in ker K but A has rank two on it.
    """
    K = sp.zeros(2, 10)
    K[:, 0:2] = sp.eye(2)
    A = sp.zeros(2, 10)
    A[:, 2:4] = sp.eye(2)
    U = sp.zeros(10, 4)
    U[2:6, :] = sp.eye(4)
    assert K.rank() == 2
    assert K.col_join(A).rank() == 4
    assert U.rank() == 4
    assert K * U == sp.zeros(2, 4)
    assert (A * U).rank() == 2


def main() -> None:
    root = __import__("pathlib").Path(__file__).resolve().parents[1]
    report = (root / "T2-CENTRAL-LOCAL-DATA-SEPARATION-THEOREM.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "LOCAL TRANSVERSALITY: CLOSED",
        "ACTUAL ORBIT TRANSVERSALITY: OPEN",
        "rank(K_B U_B)=2",
        "orbit-specific",
    ):
        assert anchor in report

    j = sp.symbols("j", integer=True, positive=True)
    odd = bordered_minor(j, "odd")
    even = bordered_minor(j, "even")
    odd_expected = (
        32 * (j - 1) ** 2 * (12*j**3 - 24*j**2 + 18*j - 5) ** 2
        / (3 * j**3 * (2*j - 1) * (4*j - 3) ** 2
           * (4*j**2 - 6*j + 3) * (6*j**2 - 9*j + 4)
           * (24*j**2 - 36*j + 13))
    )
    even_expected = (
        4 * (2*j + 1) ** 2 * (12*j**3 + 12*j**2 + 6*j + 1) ** 2
        / (3 * j**4 * (4*j + 1) ** 2 * (4*j**2 + 2*j + 1)
           * (6*j**2 + 3*j + 1) * (24*j**2 + 12*j + 1))
    )
    assert sp.cancel(odd - odd_expected) == 0
    assert sp.cancel(even - even_expected) == 0

    odd_num, odd_den = sp.fraction(odd_expected)
    even_num, even_den = sp.fraction(even_expected)
    assert positive_after_shift(odd_num, j, 3)
    assert positive_after_shift(odd_den, j, 3)
    assert positive_after_shift(even_num, j, 3)
    assert positive_after_shift(even_den, j, 3)
    verify_abstract_countermodel()

    print({
        "fixed_chart": CHART,
        "odd_parameter": "B=2j-1, j>=3",
        "odd_minor": odd,
        "even_parameter": "B=2j, j>=3",
        "even_minor": even,
        "rank_K": 2,
        "rank_K_stacked_QG": 4,
        "all_parameter_local_counterplanes_exist": True,
        "actual_orbit_transversality_proved": False,
        "T2_CENTRAL_LOCAL_DATA_SEPARATION": "PASS",
    })


if __name__ == "__main__":
    main()
