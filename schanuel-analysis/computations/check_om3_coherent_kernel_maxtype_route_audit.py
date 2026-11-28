"""Low-memory exact checks for the OM3 coherent-kernel max-type audit."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-COHERENT-KERNEL-MAXTYPE-ROUTE-AUDIT.md"


def direct_entry(m, k, a, h, y):
    x = sp.symbols("x")
    return sp.diff(x**k * sp.exp(m * y * x), x, a).subs(x, h) / (
        sp.factorial(a) * sp.factorial(k)
    )


def mixed_entry(m, k, a, h, y):
    p, q = sp.symbols("p q")
    value = sp.diff(sp.exp(p * q), p, k, q, a) / (
        sp.factorial(a) * sp.factorial(k)
    )
    return value.subs({p: m * y, q: h})


def check_kernel_identity():
    y = sp.Rational(2, 3)
    for m in range(3):
        for k in range(5):
            for a in range(4):
                for h in range(3):
                    assert sp.simplify(
                        direct_entry(m, k, a, h, y)
                        - mixed_entry(m, k, a, h, y)
                    ) == 0


def check_special_column():
    y = sp.Rational(-3, 2)
    A, B, J = 4, 3, 7
    for m in range(B + 1):
        for k in range(J + 1):
            got = sp.simplify(direct_entry(m, k, A, 0, y))
            want = (
                (m * y) ** (A - k)
                / (sp.factorial(A - k) * sp.factorial(k))
                if k <= A
                else 0
            )
            assert sp.simplify(got - want) == 0
        l1 = sum(
            abs((m * y) ** (A - k))
            / (sp.factorial(A - k) * sp.factorial(k))
            for k in range(A + 1)
        )
        assert sp.simplify(l1 - (1 + abs(m * y)) ** A / sp.factorial(A)) == 0


def feature_matrix(A, B, K):
    return sp.Matrix(
        [
            [
                sp.binomial(n, a) * h ** (n - a) if n >= a else 0
                for a in range(A + 1)
                for h in range(B + 1)
            ]
            for n in range(K + 1)
        ]
    )


def check_feature_threshold():
    for A, B in ((1, 2), (2, 2), (2, 3)):
        L = (A + 1) * (B + 1)
        deficient = feature_matrix(A, B, L - 2)
        sharp = feature_matrix(A, B, L - 1)
        assert deficient.rank() <= L - 1
        assert sharp.shape == (L, L)
        assert sharp.det() != 0


def check_ode_height_identity():
    D = sp.symbols("D")
    y = sp.Integer(-2)
    for B, J in ((2, 2), (3, 1), (4, 2)):
        nonzero = sp.expand(
            sp.prod((D + m * abs(y)) ** (J + 1) for m in range(1, B + 1))
        )
        poly = sp.Poly(nonzero, D)
        l1 = sum(abs(c) for c in poly.all_coeffs())
        expected = sp.prod((1 + m * abs(y)) ** (J + 1) for m in range(1, B + 1))
        assert l1 == expected
        assert max(abs(c) for c in poly.all_coeffs()) * (poly.degree() + 1) >= l1


def check_budgets_and_report():
    eps = sp.symbols("eps", positive=True)
    u = 1 + 3 * eps / 8
    ode_power = 1 + 5 * eps / 4
    feature_power = 1 + eps
    assert sp.simplify(ode_power - u) == 7 * eps / 8
    assert sp.simplify(feature_power - u) == 5 * eps / 8

    text = REPORT.read_text(encoding="utf-8")
    anchors = (
        "MIXED_CONFLUENT_EXPONENTIAL_KERNEL_IDENTITY = PROVED",
        "EXPLICIT_HIGH_DERIVATIVE_COLUMN_BOUND        = PROVED",
        "NECESSARY_A_LOG_A_ON_POWER_SEPARATED_TRACK   = PROVED",
        "TAYLOR_FEATURE_DIMENSION_L_GE_AB              = PROVED",
        "LITERAL_GROWING_ORDER_BSPLINE_ROUTE           = SUPERCRITICAL",
        "DIRECT_MATRIX_CHRISTOFFEL_MAXTYPE_BOUND       = FALSE AT PRODUCTION",
        "FULL_COLUMN_MATRIX_HERMITE_MZ_AT_PRODUCTION   = FALSE",
        "CURRENT_RELATION_QUOTIENT_ESCAPE              = TYPE-INVALID",
        "CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT       = OPEN",
        "SCHANUEL                                      = NOT CLAIMED",
    )
    for anchor in anchors:
        assert anchor in text


if __name__ == "__main__":
    check_kernel_identity()
    check_special_column()
    check_feature_threshold()
    check_ode_height_identity()
    check_budgets_and_report()
    print("OM3_COHERENT_KERNEL_MAXTYPE_ROUTE_AUDIT=PASS")
