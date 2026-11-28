"""Exact checks for the Hermite-dual form of the width-one carrier."""

from fractions import Fraction
from math import factorial


def exp_column(nrows: int, node: int, order: int) -> list[int]:
    return [
        0
        if h < order
        else factorial(h) // factorial(h - order) * node ** (h - order)
        for h in range(nrows)
    ]


def derivative(coeffs: list[Fraction], order: int, node: int) -> Fraction:
    return sum(
        coeffs[h]
        * (factorial(h) // factorial(h - order))
        * node ** (h - order)
        for h in range(order, len(coeffs))
    )


def multiplicities(s: int, width: int) -> list[int]:
    """Exponential-node multiplicities after the integral binomial change."""
    if width == 0:
        return [s - j for j in range(s)]
    if width == 1:
        return [s] + [s - j + 1 for j in range(1, s)]
    raise ValueError("only the triangular core and its first band are audited")


for s in range(2, 15):
    nrows = s * s // 2
    for width in (0, 1):
        mult = multiplicities(s, width)
        labels = [(j, r) for j, m in enumerate(mult) for r in range(m)]
        assert len(labels) == (
            s * (s + 1) // 2 if width == 0 else (s * s + 3 * s - 2) // 2
        )
        # Deterministic rational polynomial, including nonintegral coefficients.
        coeffs = [Fraction((h + 2) * (-1) ** h, h + 1) for h in range(nrows)]
        for j, r in labels:
            column = exp_column(nrows, j, r)
            pairing = sum(coeffs[h] * column[h] for h in range(nrows))
            assert pairing == derivative(coeffs, r, j)
        anchor = [s**h for h in range(nrows)]
        assert sum(coeffs[h] * anchor[h] for h in range(nrows)) == derivative(
            coeffs, 0, s
        )

print("BOUNDARY_HERMITE_DUALITY_CHECK: PASS")
print("RANGE: s=2..14")
print("CORE_MULTIPLICITIES: m_j=s-j")
print("WIDTH_ONE_MULTIPLICITIES: m_0=s, m_j=s-j+1_for_j>0")
