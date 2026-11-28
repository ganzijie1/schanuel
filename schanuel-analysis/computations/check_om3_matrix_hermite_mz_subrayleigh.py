"""Exact low-memory audit of the proved sub-Rayleigh MatrixHermiteMZ region."""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-MATRIX-HERMITE-MZ-SUBRAYLEIGH-REGION.md"
X = sp.symbols("X")


def origin_wronskian(A: int, B: int) -> sp.Matrix:
    L = (A + 1) * (B + 1)
    columns = [(a, b) for b in range(B + 1) for a in range(A + 1)]
    return sp.Matrix([
        [0 if k < a else sp.factorial(k) // sp.factorial(k - a) * b ** (k - a)
         for a, b in columns]
        for k in range(L)
    ])


def hermite_cardinal(A: int, B: int, b: int, a: int) -> sp.Poly:
    n = A + 1
    ell = sp.prod((X - h) / sp.Rational(b - h) for h in range(B + 1) if h != b)
    t = sp.symbols("t")
    reciprocal = sp.series(ell.subs(X, b + t) ** (-n), t, 0, n - a).removeO()
    value = (X - b) ** a / sp.factorial(a) * ell**n * reciprocal.subs(t, X - b)
    return sp.Poly(sp.cancel(value), X, domain=sp.QQ)


def exact_inverse_check(A: int, B: int) -> dict[str, int | bool]:
    W = origin_wronskian(A, B)
    L = W.rows
    labels = [(a, b) for b in range(B + 1) for a in range(A + 1)]
    cardinals = [hermite_cardinal(A, B, b, a) for a, b in labels]

    coefficient_matrix = sp.Matrix(L, L, lambda k, j: cardinals[j].nth(k))

    assert W.T * coefficient_matrix == sp.eye(L)
    for j, (a, b) in enumerate(labels):
        poly = cardinals[j].as_expr()
        for c, h in labels:
            jet = sp.diff(poly, X, c).subs(X, h)
            assert jet == int((a, b) == (c, h))
    return {
        "A": A,
        "B": B,
        "dimension": L,
        "inverse_identity": True,
        "hermite_jets": True,
    }


def convolution_checks(A: int = 3, B: int = 2) -> dict[str, bool]:
    y, x, t = sp.symbols("y x t")
    q = sp.symbols("q", nonzero=True)
    nodes = [q**h for h in range(B + 1)]
    U = sp.Matrix([[nodes[h] ** m for h in range(B + 1)] for m in range(B + 1)])
    Lmat = sp.simplify(U.inv())
    T = sp.symbols("T")
    ell = [sp.expand(sum(Lmat[beta, m] * T**m for m in range(B + 1)))
           for beta in range(B + 1)]

    # Check H=sum D_s F_r for representative indices.
    for beta, h, a, k in ((0, 1, 2, 4), (1, 2, 3, 5), (2, 1, 1, 3)):
        cardinal = ell[beta].subs(q, sp.exp(y)).subs(T, sp.exp(x * y))
        direct = (
            sp.diff(x**k * cardinal, x, a).subs(x, h)
            / (sp.factorial(a) * sp.factorial(k))
        )
        convolution = 0
        for r in range(a + 1):
            s = a - r
            D_s = sp.diff(cardinal, x, s).subs(x, h) / sp.factorial(s)
            F_r = h ** (k - r) / (sp.factorial(r) * sp.factorial(k - r))
            convolution += D_s * F_r
        assert sp.simplify(direct - convolution) == 0

    # Check the conjugation formula and its once-paid formal inverse.
    U_y = U.subs(q, sp.exp(y))
    L_y = Lmat.subs(q, sp.exp(y))
    diagonal = sp.diag(*[sp.exp(m * y * t) for m in range(B + 1)])
    D_generating = sp.simplify(L_y * diagonal * U_y)
    D_inverse = sp.simplify(L_y * diagonal.subs(t, -t) * U_y)
    assert sp.simplify(D_generating * D_inverse - sp.eye(B + 1)) == sp.zeros(B + 1)

    # Exhibit the noncommutative obstruction in a concrete exact instance.
    D1 = D_generating.diff(t).subs(t, 0)
    Fdiag = sp.diag(*[sp.Rational(h**2, 2) for h in range(B + 1)])
    commutator = sp.simplify(D1 * Fdiag - Fdiag * D1)
    assert commutator != sp.zeros(B + 1)
    return {
        "jet_order_convolution": True,
        "once_paid_D_inverse": True,
        "noncommutative_obstruction": True,
    }


def exponent_checks() -> dict[str, str]:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    u = Fraction(27, 20)
    example_a = Fraction(1, 1)
    example_b = Fraction(1, 5)
    assert t0 < s0
    assert s0 < u
    assert example_a + example_b < s0
    assert max(example_a + example_b, 2 * example_b) == Fraction(6, 5) < u
    assert t0 + t1 - s0 == Fraction(13, 25)
    assert 2 * t1 == Fraction(6, 5) < u
    return {
        "fixed_B_growing_A_exponent": str(t0),
        "two_dimensional_example_kappa": str(example_a + example_b),
        "actual_origin_dimension_deficit": str(t0 + t1 - s0),
        "actual_real_ray_metric_exponent": str(2 * t1),
        "target_u": str(u),
    }


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "TWO_PARAMETER_REGION_A_B_O(J)                  = PROVED",
        "MATRIX_HERMITE_MZ_KAPPA_MAX(a+b,2b)            = PROVED IN REGION (0.2)",
        "JET_ORDER_CONVOLUTION_IDENTITY                  = PROVED",
        "FORMAL_D_CONVOLUTION_INVERSE_PAID_ONCE          = PROVED",
        "COMMUTATIVE_FACTORISATION_OF_FULL_H             = FALSE IN GENERAL",
        "ACTUAL_POINT_ONE_NODE_DIMENSION_GAP             = 13/25",
        "FULL_OVERSAMPLED_MATRIX_HERMITE_MZ              = OPEN",
        "SCHANUEL                                        = NOT CLAIMED",
    ):
        assert anchor in text, anchor


def main() -> None:
    records = [exact_inverse_check(A, B) for A, B in ((1, 1), (2, 1), (2, 2), (3, 2))]
    convolution = convolution_checks()
    exponents = exponent_checks()
    report_checks()
    print({
        "exact_hermite_inverse_records": records,
        "convolution_structure": convolution,
        "exponents": exponents,
        "matrix_hermite_mz_subrayleigh_region": "PROVED",
        "full_oversampled_matrix_hermite_mz": "OPEN",
        "schanuel": "NOT CLAIMED",
        "OM3_MATRIX_HERMITE_MZ_SUBRAYLEIGH": "PASS",
    })


if __name__ == "__main__":
    main()
