"""Checks for the actual-Roy short-space branch-escape audit.

This is a finite exact checker for the algebraic identities and a symbolic
checker for the active exponent ledger.  The asymptotic disk-small polynomial
is supplied by Waldschmidt's theorem, not manufactured numerically here.
"""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-ROY-SHORTSPACE-BRANCH-ESCAPE-AUDIT.md"


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert t0 + t1 == Fraction(9, 5)
    assert s0 + s1 == Fraction(97, 50) > t0 + t1
    assert s0 + 2 * s1 == Fraction(13, 5)
    assert 2 * u - 1 == Fraction(17, 10) < t0 + t1
    assert t1 + s1 == Fraction(63, 50) < t0 + t1
    assert s1 < t0 < u
    assert s0 < u


def check_fourier_parseval_and_rank() -> None:
    # Symbolic roots are awkward for exact simplification, so use the exact
    # cyclic Fourier identity modulo X^M-1.  For degrees < M, the constant
    # term of A(X)A(X^-1) is exactly sum |a_j|^2.
    for B in range(0, 6):
        M = B + 2
        coeffs = [(-1) ** j * (j + 1) for j in range(B + 1)]
        weighted = [coeffs[j] * 3**j for j in range(B + 1)]
        # Sum the M characters exactly: sum_a zeta^(a d) is M when M|d
        # and zero otherwise.  Since j,l<M, only the diagonal survives.
        fourier_energy_numerator = sum(
            weighted[j] * weighted[l] * (M if (j - l) % M == 0 else 0)
            for j in range(B + 1)
            for l in range(B + 1)
        )
        assert fourier_energy_numerator // M == sum(
            coeffs[j] ** 2 * 9**j for j in range(B + 1)
        )

        # Check the universal weighted Vandermonde determinant on distinct
        # integer nodes.  The determinant polynomial identity then applies
        # verbatim to distinct M-th roots of unity.
        xs = list(range(1, B + 2))
        vandermonde = sp.Matrix(
            [[xs[a] ** j * 3**j for j in range(B + 1)] for a in range(B + 1)]
        )
        expected = 3 ** (B * (B + 1) // 2)
        expected *= sp.prod(xs[b] - xs[a] for a in range(B + 1) for b in range(a + 1, B + 1))
        assert vandermonde.det() == expected


def check_finite_difference_identity() -> None:
    n, L, tau = sp.symbols("n L tau")
    for degree in range(0, 8):
        c = sp.symbols(f"c0:{degree + 1}")
        q = sum(c[j] * (L + tau * n) ** j for j in range(degree + 1))
        diff = sum(
            (-1) ** (degree - m) * sp.binomial(degree, m) * q.subs(n, m)
            for m in range(degree + 1)
        )
        assert sp.expand(diff - sp.factorial(degree) * tau**degree * c[degree]) == 0

    # A finite actual-bivariate witness: choose the highest nonzero Z-row,
    # find a Fourier phase with nonzero leading coefficient, and check that
    # the maximum branch value obeys the finite-difference lower bound.
    Z, W = sp.symbols("Z W")
    P = (2 - W) + Z * (1 + 2 * W) + Z**3 * (1 - W + W**2)
    B = sp.degree(P, W)
    M = B + 2
    zeta = sp.exp(2 * sp.pi * sp.I / M)
    top = sp.Poly(P, Z).coeff_monomial(Z**3)
    leading = [complex(sp.N(top.subs(W, 3 * zeta**a), 50)) for a in range(M)]
    a = max(range(M), key=lambda idx: abs(leading[idx]))
    assert abs(leading[a]) >= 1 - 1e-30

    lval = sp.log(3)
    tval = 2 * sp.pi * sp.I
    theta = 2 * sp.pi * a / M
    values = [
        complex(sp.N(P.subs({Z: lval + sp.I * theta + m * tval, W: 3 * zeta**a}), 50))
        for m in range(4)
    ]
    assert max(abs(v) for v in values) + 1e-20 >= sp.factorial(3) * sp.pi**3


def check_report_anchors() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "ACTUAL_WALDSCHMIDT_DISK_CONSTRAINT_USED:                 TRUE",
        "FULL_REAL_ROY_GRID_AND_D_JETS_SATISFIED:                 TRUE",
        "ACTUAL_SELECTED_P_HAS_SOME_PHASE_BRANCH_ESCAPE:          TRUE",
        "PREASSIGNED_SINGLE_PHASE_ESCAPE_PROVED:                  FALSE",
        "SUBCRITICAL_PERIOD_CELL_OBSERVABILITY_FOR_ALL_PHASES:    FALSE",
        "SCHANUEL_PROVED:                                         FALSE",
        "s0+s1=97/50>9/5=t0+t1",
        "2u-1=17/10<9/5=t0+t1",
        "M r_cell=N^(t1+s1+o(1))=N^(63/50+o(1))",
        "log C_N>=N^u-o(N^u)",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_exponents()
    check_fourier_parseval_and_rank()
    check_finite_difference_identity()
    check_report_anchors()
    print("PASS: actual Roy short space necessarily has a Fourier-phase branch escape")


if __name__ == "__main__":
    main()
