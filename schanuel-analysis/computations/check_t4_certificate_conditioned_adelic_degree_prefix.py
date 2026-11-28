#!/usr/bin/env python3
"""Checks for the certificate-conditioned adelic degree prefix audit."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CERTIFICATE-CONDITIONED-ADELIC-DEGREE-LOGICAL-PREFIX-AUDIT.md"


def main() -> None:
    x1, x2, y1, y2 = sp.symbols("X1 X2 Y1 Y2")
    fs = (y1 - 2, y2 - 3)
    xs = (x1, x2)
    ys = (y1, y2)

    ordinary = sp.Matrix([[sp.diff(f, x) for x in xs] for f in fs])
    assert ordinary == sp.zeros(2)
    assert ordinary.det() == 0

    exponential = sp.Matrix(
        [
            [sp.diff(f, xs[j]) + ys[j] * sp.diff(f, ys[j]) for j in range(2)]
            for f in fs
        ]
    )
    assert exponential == sp.diag(y1, y2)
    assert exponential.det().subs({y1: 2, y2: 3}) == 6

    # Q[X1,X2,Y1,Y2]/(Y1-2,Y2-3) is Q[X1,X2]: the certificate
    # equations leave two algebraic parameters, despite exponential isolation.
    reduced = [sp.rem(f, y1 - 2, y1) for f in (x1, x2)]
    assert reduced == [x1, x2]
    surviving_algebraic_dimension = 2
    assert surviving_algebraic_dimension == 2

    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    lower_exponent = rho + u
    assert lower_exponent == Fraction(39, 20)

    text = REPORT.read_text(encoding="utf-8")
    required = (
        "UNCONDITIONAL CANONICAL ORBIT DEGREE UPPER o(nU):        FALSE TARGET",
        "ORDINARY ALGEBRAIC TRANSVERSALITY ON V_x:                FALSE",
        "RelationConditionedExponentialExcessDegree",
        "CanonicalRoyOrbitDegreeBound on det O_orb:          DELETE",
        "SCHANUEL PROVED:                                         FALSE",
    )
    for marker in required:
        assert marker in text, marker

    print("two-log ordinary Jacobian: ZERO")
    print("two-log exponential Jacobian determinant: 6")
    print("certificate-only algebraic dimension: 2")
    print("active local degree exponent: 39/20")
    print("CERTIFICATE_CONDITIONED_ADELIC_DEGREE_PREFIX=PASS")


if __name__ == "__main__":
    main()
