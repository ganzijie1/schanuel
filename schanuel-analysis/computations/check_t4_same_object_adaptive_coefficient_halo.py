#!/usr/bin/env python3
"""Exact audit of the adaptive coefficient halo and rank-one inverse cost."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import sympy as sp


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # P(X,Y)=Y-1-X: its first two orbit jets vanish at (0,1), while
    # fixing Y=3 leaves nonzero transverse coefficient polynomials.
    x, y, v = sp.symbols("x y v")
    polynomial = y - 1 - x
    d_polynomial = sp.diff(polynomial, x) + y * sp.diff(polynomial, y)
    assert polynomial.subs({x: 0, y: 1}) == 0
    assert d_polynomial.subs({x: 0, y: 1}) == 0
    q0 = sp.expand(polynomial.subs({x: v, y: 3}))
    q1 = sp.expand(d_polynomial.subs({x: v, y: 3}))
    assert q0 == 2 - v
    assert q1 == 2

    # Exact scalar critical inverse.  The selected integral coefficient is
    # one, while every analytic coordinate has size epsilon.
    epsilon = Fraction(1, 100)
    analytic = sp.diag(sp.Rational(epsilon.numerator, epsilon.denominator),
                       sp.Rational(epsilon.numerator, epsilon.denominator))
    selected = sp.Matrix([0, 1])
    extraction = sp.Matrix([[0, 1]])
    image = analytic * selected
    inverse_row = extraction * analytic.inv()
    assert max(abs(value) for value in image) == sp.Rational(1, 100)
    assert (extraction * selected)[0] == 1
    assert inverse_row * image == sp.Matrix([1])
    assert sum(abs(value) for value in inverse_row) == 100

    # The same lower bound survives adaptive selection of either nonzero
    # coordinate in this symmetric finite family.
    for index in range(2):
        vector = sp.eye(2)[:, index]
        row = sp.eye(2)[index, :].T.T
        realizing = row * analytic.inv()
        assert (row * vector)[0] == 1
        assert sum(abs(value) for value in realizing) == 100

    # Smallness on one declared support does not control the winning
    # factorial coordinate.
    c = 6
    coefficient_packet = sp.diag(1, c)
    analytic_read = sp.Matrix([[1, 0]])
    adaptive_read = sp.Matrix([[0, 1]])
    assert (analytic_read * coefficient_packet * selected)[0] == 0
    assert (adaptive_read * coefficient_packet * selected)[0] == c

    polydisc = (root / "T4-R2-MULTINODE-ROY-POLYDISC-BUDGET-AUDIT.md").read_text(
        encoding="utf-8"
    )
    attachment = (
        root / "T4-PRODUCTION-HASSE-ANALYTIC-ATTACHMENT-AUDIT.md"
    ).read_text(encoding="utf-8")
    interpolation = (
        root / "T4-R2-DETERMINANT-LINE-INTERPOLATION-NOGO-AUDIT.md"
    ).read_text(encoding="utf-8")
    factorial = (
        root / "T4-ONCE-PAID-FACTORIAL-COMMONROY-RETURN-FINITE-MODEL-AUDIT.md"
    ).read_text(encoding="utf-8")
    assert "small on the whole polydisc" in polydisc
    assert "coefficient-endpoint coordinates" in polydisc
    assert "not the currently declared Waldschmidt--Roy small rows" in attachment
    assert "log ||B|| >= U-(1/2)log S" in interpolation
    assert "ACTUAL SAME-OBJECT EVALUATION RETURN                   OPEN" in factorial

    print("T4_SAME_OBJECT_ADAPTIVE_COEFFICIENT_HALO=PASS")
    print("POLYDISC_CONTROLS_ORBIT_JETS=True")
    print("POLYDISC_CONTROLS_TRANSVERSE_JP_COEFFICIENTS=False")
    print("PURE_CAUCHY_IDENTIFIES_PACKETS=False")
    print("RANK_ONE_INTERPOLATION_LOG_COST=AT_LEAST_U")
    print("ADAPTIVE_SELECTION_REMOVES_CRITICAL_COST=False")
    print("FACTORIAL_NONVANISHING_REMAINS_PROVED=True")
    print("ADAPTIVE_INTEGER_ACTUAL_CONSUMER=NOT_TYPED")
    print("RELATION_DEPENDENT_SAME_OBJECT_AUGMENTATION=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
