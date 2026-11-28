#!/usr/bin/env python3
"""Check the local etale/orbit side of RoyAnalyticHasseLift."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-ROY-ANALYTIC-HASSE-LOCAL-ETALE-CHART-AUDIT.md"
t, x = sp.symbols("t x")


def substitution_matrix(series: sp.Expr, height: int) -> sp.Matrix:
    """Columns are x^a; rows are coefficients of t^k, both truncated."""
    return sp.Matrix(
        height,
        height,
        lambda k, a: sp.expand(series**a).coeff(t, k),
    )


def check_orbit_reparameterization() -> None:
    lam = 5
    series = lam * t + 2 * t**2 - t**3
    for height in range(1, 9):
        matrix = substitution_matrix(series, height)
        exponent = height * (height - 1) // 2
        assert matrix.det() == lam**exponent
        inverse = matrix.inv()
        assert inverse * matrix == sp.eye(height)

        # Only primes dividing lambda occur in the inverse denominators.
        for value in inverse:
            denominator = int(sp.denom(value))
            while denominator % lam == 0 and denominator > 1:
                denominator //= lam
            assert denominator == 1

        # A row change acts on every column at once; it never replaces them.
        column_count = 4
        formal_jets = sp.Matrix(
            height,
            column_count,
            lambda row, column: sp.Symbol(f"j_{row}_{column}"),
        )
        normal_jets = inverse * formal_jets
        assert matrix * normal_jets == formal_jets


def check_overlap_and_characteristic_failure() -> None:
    unit = 3
    overlap = unit * t + 4 * t**2 + t**4
    for height in range(1, 9):
        matrix = substitution_matrix(overlap, height)
        exponent = height * (height - 1) // 2
        assert matrix.det() == unit**exponent

        ramified = substitution_matrix(t**2 + t**3, height)
        if height >= 2:
            assert ramified.rank() < height
            assert ramified.det() == 0

        # Truncated substitution is functorial, hence overlap matrices obey
        # the cocycle law exactly.  Here x=x(t), y=y(x).
        x_of_t = 2 * t + t**2
        y_of_x = 3 * x - x**2 + x**3
        y_of_t = sp.expand(y_of_x.subs(x, x_of_t))
        m_x_t = substitution_matrix(x_of_t, height)
        # Reuse the same coefficient routine with x renamed to t.
        m_y_x = substitution_matrix(y_of_x.subs(x, t), height)
        m_y_t = substitution_matrix(y_of_t, height)
        assert m_y_t == m_x_t * m_y_x


def check_jacobian_examples_at_8_3() -> None:
    A, b = sp.symbols("A b")
    relation = A - b**2 + 1
    assert relation.subs({A: 8, b: 3}) == 0

    # (relation,b-3) is an etale coordinate chart with unit Jacobian.
    jacobian = sp.Matrix(
        [
            [sp.diff(relation, A), sp.diff(relation, b)],
            [0, 1],
        ]
    )
    assert jacobian.subs({A: 8, b: 3}).det() == 1

    # D=d/dA+d/db is noncharacteristic; 6d/dA+d/db is tangent.
    noncharacteristic = sp.diff(relation, A) + sp.diff(relation, b)
    tangent = 6 * sp.diff(relation, A) + sp.diff(relation, b)
    assert noncharacteristic.subs({A: 8, b: 3}) == -5
    assert tangent.subs({A: 8, b: 3}) == 0

    geometric_discriminant = 874628343
    assert geometric_discriminant == 3**2 * 97180927
    assert geometric_discriminant != 0


def check_denominator_budget() -> None:
    rho = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert 2 * rho == sp.Rational(6, 5)
    assert 2 * rho < u
    assert u - 2 * rho == sp.Rational(3, 20)

    for height in range(1, 20):
        h = height - 1
        layer_exponent = sum(range(height))
        jacobian_exponent = sum(2 * a - 1 for a in range(1, h + 1))
        assert layer_exponent == height * (height - 1) // 2
        assert jacobian_exponent == h * h


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "SMOOTH_NONCHARACTERISTIC_LOCAL_NORMAL_CHART:      CONSTRUCTED",
        "LOCAL_NORMAL_PARAMETER:                           x=f_1",
        "ORBIT_TO_NORMAL_HASSE_CHANGE:                     TRIANGULAR_INVERTIBLE",
        "ORBIT_TO_NORMAL_DETERMINANT:                      lambda^(H(H-1)/2)",
        "SAME_ROY_COLUMNS_PRESERVED:                       TRUE_CONDITIONAL_ON_D_HALO",
        "TRANSVERSE_ROY_DERIVATIVES_REQUIRED:              FALSE_USING_ORBIT_RESTRICTION",
        "CHARACTERISTIC_POINT_DF_ZERO_FULL_RANK_LIFT:       IMPOSSIBLE",
        "SINGULAR_POINT_ETALE_NORMAL_CHART:                 IMPOSSIBLE",
        "FIXED_8_3_SIXTERM_GERM_NEEDS_OVERLAP:              FALSE",
        "FIXED_8_3_PROVES_ARBITRARY_RELATION_NONCHARACTERISTIC: FALSE",
        "FIXED_STRUCTURAL_DENOMINATOR_EXPONENT:             2rho=6/5",
        "PRODUCTION_T_TO_ETALE_NORMAL_PARAMETER_IDENTITY:   OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
        "T-3  <->  x=f_1",
        "sum_(a=1)^h (2a-1)=h^2",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_orbit_reparameterization()
    check_overlap_and_characteristic_failure()
    check_jacobian_examples_at_8_3()
    check_denominator_budget()
    check_audit_anchors()
    print("smooth + noncharacteristic conormal functional: one local normal chart")
    print("orbit/normal Hasse change: triangular, same Roy columns")
    print("fixed (8,3) six-term germ: one chart, no overlap")
    print("arbitrary relation prime at its Roy point: separate condition")
    print("remaining typed identity: production T-3 <-> local f_1")
    print("T4_SIXTERM_ROY_ANALYTIC_HASSE_LOCAL_ETALE_CHART: PASS")


if __name__ == "__main__":
    main()
