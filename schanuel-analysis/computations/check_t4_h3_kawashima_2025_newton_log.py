"""Exact audit of Kawashima 2025, Proposition 3.8 / Corollary 3.9.

Specialization: m=1, omega_1=0, r_1=s, k=1,
n=floor(s/2)-1.  All arithmetic is over fractions.Fraction.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, gcd, lcm
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-2025-NEWTON-LOG-DIRECT-MAP-AUDIT.md"

EXPECTED = {
    2: (3, 1, 1, 1),
    3: (5, 2, 2, 2),
    4: (10, 48, 3, 630),
    5: (13, 96, 3, 4_410),
    6: (21, 1_866_240, 40, 40_466_790),
    7: (25, 22_394_880, 80, 723_350_250),
    8: (36, 2_808_571_641_200_640, 25_515, 8_532_500_296_320_000),
    9: (41, 67_405_719_388_815_360, 25_515, 326_232_635_381_452_800),
    10: (
        55,
        5_590_899_988_985_901_219_840_000_000_000,
        9_029_615_616,
        10_398_999_392_605_213_781_015_625_000,
    ),
    11: (
        61,
        4_025_447_992_069_848_878_284_800_000_000_000,
        54_177_693_696,
        2_174_589_635_842_040_123_054_003_906_250,
    ),
    12: (
        78,
        9_340_297_294_099_571_225_395_200_000_000_000_000_000_000_000,
        481_250_000_000,
        75_048_144_274_442_083_970_244_716_240_270_126_400,
    ),
}


def convolve(left: list[Fraction], right: list[Fraction], length: int) -> list[Fraction]:
    out = [Fraction(0)] * length
    for i, a in enumerate(left[:length]):
        if not a:
            continue
        for j, b in enumerate(right[: length - i]):
            out[i + j] += a * b
    return out


def local_partial_fraction_coefficients(
    root: int, multiplicity: int, roots: dict[int, int]
) -> dict[int, Fraction]:
    """Return p_j in F(x)=sum_j p_j/(x-root)^j + regular."""
    # Taylor-expand (x-root)^multiplicity F(x) at x=root.
    series = [Fraction(1)] + [Fraction(0)] * (multiplicity - 1)
    for other, other_multiplicity in roots.items():
        if other == root:
            continue
        delta = root - other
        factor = [
            Fraction(
                (-1) ** degree * comb(other_multiplicity + degree - 1, degree),
                delta ** (other_multiplicity + degree),
            )
            for degree in range(multiplicity)
        ]
        series = convolve(series, factor, multiplicity)
    return {
        pole_order: series[multiplicity - pole_order]
        for pole_order in range(1, multiplicity + 1)
    }


def kawashima_polynomials(s: int) -> tuple[list[list[Fraction]], Fraction]:
    """Cor. 3.9 polynomials P_j and the exceptional leading coefficient."""
    q = s // 2
    assert q >= 1
    # F_1(x)=1/((x-q) prod_{h=0}^{q-1}(x-h)^s).
    roots = {h: s for h in range(q)} | {q: 1}
    partial = {
        root: local_partial_fraction_coefficients(root, multiplicity, roots)
        for root, multiplicity in roots.items()
    }
    polynomials: list[list[Fraction]] = []
    for j in range(s):
        polynomial = [Fraction(0)] * (q + 1)
        for h in range(q + 1):
            p = partial[h].get(j + 1, Fraction(0)) / factorial(j)
            for degree in range(h + 1):
                polynomial[degree] += p * comb(h, degree)
        while len(polynomial) > 1 and polynomial[-1] == 0:
            polynomial.pop()
        polynomials.append(polynomial)
    endpoint = Fraction(1, factorial(q) ** s)
    assert polynomials[0][-1] == endpoint
    assert len(polynomials[0]) - 1 == q
    assert all(len(poly) - 1 <= q - 1 for poly in polynomials[1:])
    return polynomials, endpoint


def log_powers(s: int, length: int) -> list[list[Fraction]]:
    logarithm = [Fraction(0)] + [
        Fraction((-1) ** (degree - 1), degree) for degree in range(1, length)
    ]
    powers = [[Fraction(1)] + [Fraction(0)] * (length - 1)]
    for _ in range(1, s):
        powers.append(convolve(powers[-1], logarithm, length))
    return powers


def linear_form(polynomials: list[list[Fraction]], length: int) -> list[Fraction]:
    powers = log_powers(len(polynomials), length)
    out = [Fraction(0)] * length
    for polynomial, power in zip(polynomials, powers):
        out = [a + b for a, b in zip(out, convolve(polynomial, power, length))]
    return out


def anchored_polynomials(s: int) -> tuple[list[list[Fraction]], Fraction]:
    polynomials, endpoint = kawashima_polynomials(s)
    q = s // 2
    shift = s - q
    anchored = [[Fraction(0)] * shift + poly for poly in polynomials]
    anchored[0][s] -= endpoint
    while len(anchored[0]) > 1 and anchored[0][-1] == 0:
        anchored[0].pop()
    assert all(len(poly) - 1 < s for poly in anchored)
    return anchored, endpoint


def primitive_stats(
    polynomials: list[list[Fraction]], endpoint: Fraction
) -> tuple[int, int, int]:
    coefficients = [value for poly in polynomials for value in poly]
    denominator = endpoint.denominator
    for value in coefficients:
        denominator = lcm(denominator, value.denominator)
    integers = [int(value * denominator) for value in coefficients]
    integer_endpoint = int(endpoint * denominator)
    content = abs(integer_endpoint)
    for value in integers:
        content = gcd(content, abs(value))
    assert content
    assert denominator % content == 0
    denominator //= content
    grade = abs(integer_endpoint) // content
    height = max(abs(value) // content for value in integers + [integer_endpoint])
    return denominator, grade, height


def verify_case(s: int) -> tuple[int, int, int, int]:
    q = s // 2
    shift = s - q
    target = s * s // 2
    expected_order = s * q + shift
    anchored, endpoint = anchored_polynomials(s)
    # sum D_j log^j = -endpoint*t^s + O(t^(s*q+shift)).
    form = linear_form(anchored, expected_order + 2)
    assert form[s] == -endpoint
    assert all(form[degree] == 0 for degree in range(target) if degree != s)
    # Adding endpoint*t^s recovers t^shift times the Cor. 3.9 remainder.
    remainder = form[:]
    remainder[s] += endpoint
    order = next(i for i, value in enumerate(remainder) if value)
    assert order == expected_order
    denominator, grade, height = primitive_stats(anchored, endpoint)
    assert grade == denominator // (factorial(q) ** s)
    return order, denominator, grade, height


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for marker in (
        "KAWASHIMA_3_8_NORMALITY_MAP:                         VERIFIED",
        "RATIONAL_ENDPOINT_COEFFICIENT:                       1/(floor(s/2)!)^s",
        "SINGLE_KAWASHIMA_ROW_SATURATES_TO_GRADE_ONE:         FALSE_FOR_S_GE_3",
    ):
        assert marker in report
    print("s q order target denominator grade height")
    for s in range(2, 15):
        order, denominator, grade, height = verify_case(s)
        if s in EXPECTED:
            assert (order, denominator, grade, height) == EXPECTED[s]
        print(s, s // 2, order, s * s // 2, denominator, grade, height)
    print("PASS: exact Kawashima specialization and integer endpoint audit")


if __name__ == "__main__":
    main()
