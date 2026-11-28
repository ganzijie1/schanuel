"""Exact finite-difference/Pascal normal-form checks for the corner weight."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpq_mat, fmpz_mat

from check_t4_h3_corner_weight_central_binomial import jet_matrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-SHIFT-PASCAL-RICCATI-CORNER-AUDIT.md"


def pascal_upper(s: int) -> sp.Matrix:
    return sp.Matrix(s, s, lambda k, j: comb(j, k) if k <= j else 0)


def normalized_block(order: int, s: int, node: int) -> sp.Matrix:
    return sp.Matrix(
        order,
        s,
        lambda h, r: sp.Rational(node ** (h - r), factorial(h - r)) if h >= r else 0,
    )


def difference_block(order: int, s: int, k: int) -> sp.Matrix:
    return sp.Matrix(
        order,
        s,
        lambda h, r: (
            sp.Rational(factorial(k) * int(sp.functions.combinatorial.numbers.stirling(h - r, k, kind=2)), factorial(h - r))
            if h >= r + k
            else 0
        ),
    )


def check_pascal_normal_form() -> None:
    for s in range(2, 8):
        order = s * s // 2
        p = pascal_upper(s)
        d = p.inv()
        a = sp.Matrix.hstack(*(normalized_block(order, s, j) for j in range(s)))
        c = sp.Matrix.hstack(*(difference_block(order, s, k) for k in range(s)))
        p_big = sp.kronecker_product(p, sp.eye(s))
        assert a == c * p_big

        h = p * p.T
        q = h.inv()
        expected_q = sp.Matrix(
            s, s, lambda k, ell: (-1) ** (k + ell) * comb(k + ell, k)
        )
        assert q == expected_q
        assert a * a.T == c * sp.kronecker_product(h, sp.eye(s)) * c.T

        # The final original-node coefficient is invariant under the upper
        # triangular control transform y=P x.
        for r in range(s):
            e = sp.zeros(1, s * s)
            e[0, (s - 1) * s + r] = 1
            assert (e * sp.kronecker_product(d, sp.eye(s))) == e

        # Sign-reorientation gives the symmetric Pascal Gram K=L L^T.
        signs = sp.diag(*[(-1) ** k for k in range(s)])
        kgram = signs * q * signs
        lower = sp.Matrix(s, s, lambda i, j: comb(i, j) if j <= i else 0)
        assert kgram == lower * lower.T

        if s >= 2:
            n = s - 1
            leading = kgram[:n, :n]
            edge = kgram[:n, n]
            regression = leading.inv() * edge
            expected = sp.Matrix([(-1) ** (n - 1 - k) * comb(n, k) for k in range(n)])
            assert regression == expected
            assert kgram[n, n] - (edge.T * regression)[0] == 1


def check_reflection_in_difference_basis() -> None:
    for s in range(2, 8):
        n = s - 1
        p = pascal_upper(s)
        reverse = sp.zeros(s)
        for j in range(s):
            reverse[n - j, j] = 1
        for r in range(s):
            node_action = (-1) ** r * reverse
            action = p * node_action * p.inv()
            expected = sp.Matrix(
                s,
                s,
                lambda ell, k: (
                    (-1) ** (r + k) * comb(n - k, ell - k) if ell >= k else 0
                ),
            )
            assert action == expected
            assert action * action == sp.eye(s)
            q = (p * p.T).inv()
            assert action.T * q * action == q


def check_nonoscillatory_obstructions() -> None:
    # Rows h=2,3; columns (k,r)=(1,0),(0,2).
    c10 = difference_block(4, 3, 1)[:, 0]
    c02 = difference_block(4, 3, 0)[:, 2]
    minor = sp.Matrix([[c10[2], c02[2]], [c10[3], c02[3]]]).det()
    assert minor == -sp.Rational(1, 6)

    # The exact last-node Riccati inverse already violates checkerboard signs
    # at s=4, so classical oscillatory-matrix inversion cannot prove w_s>0.
    s = 4
    order = s * s // 2
    a = jet_matrix(s, order)
    old = fmpz_mat([[a[i, j] for j in range(s * (s - 1))] for i in range(order)])
    last = fmpz_mat(
        [[a[i, s * (s - 1) + r] for r in range(s)] for i in range(order)]
    )
    old_gram_inverse = (old * old.transpose()).inv()
    riccati = last.transpose() * old_gram_inverse * fmpq_mat(last)
    for i in range(s):
        riccati[i, i] += 1
    inverse = riccati.inv()
    assert inverse[0, 3] > 0  # checkerboard sign would require negative


def check_riccati_corner_reduction() -> None:
    for s in range(3, 8):
        order = s * s // 2
        a = jet_matrix(s, order)
        old = fmpz_mat([[a[i, j] for j in range(s * (s - 1))] for i in range(order)])
        last = fmpz_mat(
            [[a[i, s * (s - 1) + r] for r in range(s)] for i in range(order)]
        )
        endpoint = fmpq_mat([[s**h] for h in range(order)])
        old_inverse = (old * old.transpose()).inv()
        rmat = last.transpose() * old_inverse * fmpq_mat(last)
        for i in range(s):
            rmat[i, i] += 1
        forcing = last.transpose() * old_inverse * endpoint
        last_control = rmat.inv() * forcing

        full_control = a.transpose() * (a * a.transpose()).inv() * endpoint
        for r in range(s):
            assert last_control[r, 0] == full_control[s * (s - 1) + r, 0]
        weight = last_control[s - 1, 0]
        assert weight > 0
        assert comb(s, s // 2) * weight >= 1


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for marker in (
        "FINITE_DIFFERENCE_PASCAL_METRIC_NORMAL_FORM:       PROVED",
        "PASCAL_METRIC_INVERSE_CLOSED_FORM:                 PROVED",
        "TRIANGULAR_REFLECTION_ACTION:                      PROVED",
        "LAST_NODE_RICCATI_REDUCTION:                       PROVED",
        "OSCILLATORY_MATRIX_ROUTE:                          FALSE_AS_STATED",
        "CENTRAL_BINOMIAL_LOWER_BOUND_ALL_S:                OPEN",
    ):
        assert marker in report
    check_pascal_normal_form()
    check_reflection_in_difference_basis()
    check_nonoscillatory_obstructions()
    check_riccati_corner_reduction()
    print("SHIFT_PASCAL_RICCATI_CORNER_CHECK: PASS")
    print("Pascal/reflection identities: 2 <= s <= 7")
    print("Riccati and central-binomial finite check: 3 <= s <= 7")
    print("all-s positivity / exp(-o(s^2)): OPEN")


if __name__ == "__main__":
    main()
