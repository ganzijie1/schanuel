"""Exact p=7 symmetric marked-Airy return audit for Note 860."""

from fractions import Fraction
from math import factorial


P = 7
RAMIFICATION = 6


def v_p_integer(value: int) -> int:
    value = abs(value)
    if value == 0:
        return 10**9
    valuation = 0
    while value % P == 0:
        value //= P
        valuation += 1
    return valuation


def v_pi(value: Fraction, residue: int = 0) -> int:
    if value == 0:
        return 10**9
    return (
        RAMIFICATION
        * (v_p_integer(value.numerator) - v_p_integer(value.denominator))
        + residue
    )


def kernel_coefficient(m: int) -> tuple[int, Fraction]:
    """Return h_m as pi^residue times a rational number."""
    residue = m % RAMIFICATION
    coefficient = Fraction()
    for b in range(m // P + 1):
        a = m - P * b
        exponent = a + b
        quotient = (exponent - residue) // RAMIFICATION
        coefficient += (
            Fraction((-1) ** a, factorial(a) * factorial(b))
            * Fraction(-P) ** quotient
        )
    return residue, coefficient


def marked_reduction(channel: int, depth: int):
    """Return (primitive coefficient, e0 Laurent polynomial)."""
    primitive = {0: Fraction(1)}
    boundary: dict[int, Fraction] = {}
    for step in range(1, depth + 1):
        n = channel + 3 * (step - 1)
        factor = Fraction(-n, 3)
        primitive = {exponent - 1: factor * c for exponent, c in primitive.items()}
        boundary = {exponent - 1: factor * c for exponent, c in boundary.items()}
        boundary[-1] = boundary.get(-1, Fraction()) - Fraction(1, 3)
    return primitive, boundary


def reduce_pi(poly: dict[int, Fraction]) -> list[Fraction]:
    result = [Fraction() for _ in range(RAMIFICATION)]
    for exponent, coefficient in poly.items():
        quotient, residue = divmod(exponent, RAMIFICATION)
        result[residue] += coefficient * Fraction(-P) ** quotient
    return result


def term(channel: int, m: int, boundary: bool) -> list[Fraction]:
    depth = m + 2 * channel
    primitive, return_part = marked_reduction(channel, depth)
    selected = return_part if boundary else primitive
    residue, coefficient = kernel_coefficient(m)
    product = {
        RAMIFICATION + residue + exponent: -coefficient * c
        for exponent, c in selected.items()
    }  # 7=-pi^6
    return reduce_pi(product)


def minimum_valuation(vector: list[Fraction]) -> int:
    return min(v_pi(coefficient, residue) for residue, coefficient in enumerate(vector))


def main() -> None:
    # Exact m=0 congruences.
    g11 = term(1, 0, boundary=False)
    c1 = term(1, 0, boundary=True)
    g22 = term(2, 0, boundary=False)
    c2 = term(2, 0, boundary=True)

    assert g11[4] == Fraction(-4, 9)
    assert c1[4] == Fraction(-4, 9) and c1[5] == Fraction(1, 3)
    assert g22[2] == Fraction(-880, 81)
    assert c2[2] == Fraction(-440, 81)
    assert c2[3] == Fraction(88, 27)
    assert c2[4] == Fraction(-11, 9)
    assert c2[5] == Fraction(1, 3)

    assert minimum_valuation(g11) == minimum_valuation(c1) == 4
    assert minimum_valuation(g22) == minimum_valuation(c2) == 2
    assert c2[2] / g22[2] == Fraction(1, 2)

    # The only low terms not covered by the uniform m>=12 estimate.
    for channel in (1, 2):
        for m in range(1, 12):
            assert minimum_valuation(term(channel, m, boundary=False)) >= 6
            assert minimum_valuation(term(channel, m, boundary=True)) >= 6

    # Elementary lower bound used for the infinite tail.
    for m in range(12, 500):
        lower_bound = Fraction(29 * m - 28, 49)
        assert lower_bound > 6

    print("p=7 marked Airy return is primitive on the one-third slope line: passed")


if __name__ == "__main__":
    main()
