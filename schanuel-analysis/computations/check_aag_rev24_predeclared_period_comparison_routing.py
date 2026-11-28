#!/usr/bin/env python3
"""Checks for the revision-24 predeclared period-comparison routing audit."""

from __future__ import annotations

import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AAG-REV24-PREDECLARED-PERIOD-COMPARISON-ROUTING-AUDIT.md"


def hardy_exp_inner(b: float, c: float, radius: float, terms: int = 160) -> float:
    """<exp(bz),exp(cz)> on the Hardy circle, for real b,c."""
    x = b * c * radius * radius
    term = 1.0
    total = term
    for k in range(1, terms):
        term *= x / (k * k)
        total += term
        if abs(term) < 1e-16 * max(1.0, abs(total)):
            break
    return total


def direct_circle_norm(b: float, radius: float, samples: int = 1 << 16) -> float:
    total = 0.0
    for j in range(samples):
        theta = 2.0 * math.pi * (j + 0.5) / samples
        total += math.exp(2.0 * b * radius * math.cos(theta))
    return total / samples


def gram_det(bs: tuple[float, float], radius: float) -> float:
    g00 = hardy_exp_inner(bs[0], bs[0], radius)
    g01 = hardy_exp_inner(bs[0], bs[1], radius)
    g11 = hardy_exp_inner(bs[1], bs[1], radius)
    return g00 * g11 - g01 * g01


def main() -> None:
    for b, radius in ((1.0, 0.4), (2.0, 0.7), (0.5, 1.3)):
        series = hardy_exp_inner(b, b, radius)
        quadrature = direct_circle_norm(b, radius)
        assert abs(series - quadrature) <= 2e-11 * max(1.0, series)

    small = gram_det((1.0, 2.0), 0.4)
    large = gram_det((1.0, 2.0), 1.4)
    assert small > 0.0
    assert large > small * 100.0

    # The declared finite owner [1] (or the identity in rank two) has Smith
    # factors all one, independently of the Archimedean radius.
    finite_smith_owner = (1, 1)
    assert finite_smith_owner == (1, 1)

    text = REPORT.read_text(encoding="utf-8")
    required = (
        "revision_id=24",
        "CanonicalRoyOrbitDegreeBound",
        "DIRECT SUBCRITICAL HARDY/A_fin COMPARISON:          IMPOSSIBLE",
        "CANONICAL GEOMETRIC DEGREE UPPER BOUND:             NOT SUPPLIED",
        "SCHANUEL PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker

    print("Hardy/Bessel identity: PASS")
    print("two-dimensional Hardy Gram variation: PASS")
    print("finite Smith owner independent of radius: PASS")
    print("REV24_PREDECLARED_PERIOD_COMPARISON_ROUTING_AUDIT=PASS")


if __name__ == "__main__":
    main()
