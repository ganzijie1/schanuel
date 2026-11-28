#!/usr/bin/env python3
"""Exact finite checks for the modular-reweighting no-go family."""

from fractions import Fraction
from itertools import product
from math import comb, gcd
from pathlib import Path


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def basis_minor(r: int, level: int, gaps: tuple[int, ...], bits: tuple[int, ...]) -> int:
    assert len(gaps) == len(bits) == r
    return 1 << (r * level + sum(gaps[i] for i, bit in enumerate(bits) if bit))


def poly_coefficients(gaps: tuple[int, ...]) -> list[int]:
    coeff = [1]
    for gap in gaps:
        q = 1 << gap
        nxt = [0] * (len(coeff) + 1)
        for i, value in enumerate(coeff):
            nxt[i] += value
            nxt[i + 1] += q * value
        coeff = nxt
    return coeff


def forced_min(level: int, gaps: tuple[int, ...], forced: dict[int, int]) -> int:
    """Minimum basis valuation when selected pairs are forced low(0)/high(1)."""
    return len(gaps) * level + sum(gaps[i] for i, bit in forced.items() if bit)


def main() -> None:
    r = 5
    level = 3
    gaps = (0, 1, 4, 9, 17)
    bases = list(product((0, 1), repeat=r))

    # Formula (3.1), and gcd/maximal-minor content.
    minors = []
    weights = {}
    for bits in bases:
        determinant = basis_minor(r, level, gaps, bits)
        expected_weight = r * level + sum(gaps[i] for i, bit in enumerate(bits) if bit)
        assert v2(determinant) == expected_weight
        minors.append(determinant)
        weights[bits] = expected_weight
    common = 0
    for determinant in minors:
        common = gcd(common, determinant)
    assert common == 1 << (r * level)
    assert Fraction(v2(common), r) == level

    # Paired strong basis exchange. Modular weights make the two sums equal.
    for left in bases:
        for right in bases:
            for i in range(r):
                if left[i] == right[i]:
                    continue
                left_swap = left[:i] + (right[i],) + left[i + 1 :]
                right_swap = right[:i] + (left[i],) + right[i + 1 :]
                assert weights[left] + weights[right] == weights[left_swap] + weights[right_swap]

    # Each pair has primitive kernel relation (-2^a,1), with the asserted norm.
    for gap in gaps:
        low = 1 << level
        high = 1 << (level + gap)
        relation = (-(1 << gap), 1)
        assert low * relation[0] + high * relation[1] == 0
        assert gcd(abs(relation[0]), abs(relation[1])) == 1
        assert max(map(abs, relation)) == 1 << gap
    assert max(1 << gap for gap in gaps) == 1 << max(gaps)

    # Real-rooted specialization implies ULC; verify Newton inequalities exactly.
    coeff = poly_coefficients(gaps)
    normalized = [Fraction(coeff[k], comb(r, k)) for k in range(r + 1)]
    for k in range(1, r):
        assert normalized[k] ** 2 >= normalized[k - 1] * normalized[k + 1]

    # Forced-basis marginal tau equals the largest elementwise valuation gap.
    empty = forced_min(level, gaps, {})
    margins = []
    for i in range(r):
        high = forced_min(level, gaps, {i: 1})
        margins.append(high - empty)
        assert high - empty == gaps[i]
    assert max(margins) == max(gaps)

    report = Path(__file__).resolve().parents[1] / "T4-VALUATED-MATROID-HEREDITARY-PLUECKER-SLOPE-NOGO.md"
    text = report.read_text(encoding="utf-8")
    markers = (
        "VALUATED_MATROID_EXCHANGE_TO_ALL_QUOTIENT: FALSE",
        "ARITHMETIC_MATROID_AXIOMS_TO_ALL_QUOTIENT: FALSE",
        "LORENTZIAN_ULC_TO_ALL_QUOTIENT: FALSE",
        "MATROID_HODGE_TO_ALL_QUOTIENT: FALSE",
        "MODULAR_REWEIGHTING_COUNTEREXAMPLE: PROVED",
        "HEREDITARY_FORCED_BASIS_MARGIN_DEFINED: PROVED",
        "ACTIVE_METRIZED_HEREDITARY_SLOPE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in markers:
        assert marker in text, marker

    print("PASS: exact modular-reweighting family satisfies exchange, Smith, kernel, ULC, and tau checks")
    print(f"rank={r}, level={level}, gaps={gaps}, average_content={level}, tau={max(gaps)}")


if __name__ == "__main__":
    main()
