"""Exact checks for the local-coordinate and adjacent-layer Kawashima recurrences."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm
from pathlib import Path

from sympy import primerange

from check_t4_h3_kawashima_2025_newton_log import (
    convolve,
    local_partial_fraction_coefficients,
)
from check_t4_h3_kawashima_fraction_free_local_content import primitive_k1_row
from check_t4_h3_kawashima_multik_smith import pade_row


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-PRIMEFULL-RECURRENCE-BEZOUT-AUDIT.md"


def vp_integer(n: int, p: int) -> int:
    value = 0
    while n and n % p == 0:
        value += 1
        n //= p
    return value


def vp_fraction(value: Fraction, p: int) -> int:
    return vp_integer(abs(value.numerator), p) - vp_integer(value.denominator, p)


def normalized_local_series(s: int, q: int, h: int) -> list[Fraction]:
    """(q!)^s times the analytic local series at an old root h<q."""
    assert 0 <= h < q
    roots = {r: s for r in range(q)} | {q: 1}
    partial = local_partial_fraction_coefficients(h, s, roots)
    # Taylor degree m corresponds to pole order s-m.
    return [factorial(q) ** s * partial[s - m] for m in range(s)]


def adjacent_kernel(s: int, q: int, h: int) -> list[Fraction]:
    """Series of (h-q+y)^(-(s-1))(h-q-1+y)^(-1)."""
    first = [
        Fraction((-1) ** r * comb(s + r - 2, r), (h - q) ** (s - 1 + r))
        for r in range(s)
    ]
    second = [Fraction((-1) ** r, (h - q - 1) ** (r + 1)) for r in range(s)]
    return convolve(first, second, s)


def local_grade_formula(s: int, q: int) -> int:
    """LCM of exact normalized divided local coefficients."""
    denominators = [1]
    for h in range(q):
        series = normalized_local_series(s, q, h)
        for m, value in enumerate(series):
            j = s - 1 - m
            denominators.append((value / factorial(j)).denominator)
    return reduce(lcm, denominators, 1)


def largest_prime_power_at_most(q: int, p: int) -> int:
    power = 1
    while power * p <= q:
        power *= p
    return power


def verify_exact_formula_and_recurrence() -> None:
    for s in range(3, 10):
        for q in range(1, s):
            low, boundary, _ = pade_row(s, q, 1)
            for j in range(s):
                local = []
                m = s - 1 - j
                for h in range(q):
                    local.append(normalized_local_series(s, q, h)[m] / factorial(j))
                if j == 0:
                    local.append(Fraction(1))
                else:
                    local.append(Fraction(0))
                # The binomial-basis matrix is integral unimodular.
                reconstructed = [
                    sum((local[h] * comb(h, degree) for h in range(q + 1)), Fraction())
                    for degree in range(q + 1)
                ]
                shifted = [value / boundary[0] for value in low[j * s : (j + 1) * s]]
                actual = shifted[s - q : s] + [boundary[j] / boundary[0]]
                assert reconstructed == actual

            _, direct_grade = primitive_k1_row(s, q)
            assert local_grade_formula(s, q) == direct_grade

        for q in range(1, s - 1):
            for h in range(q):
                old = normalized_local_series(s, q, h)
                kernel = adjacent_kernel(s, q, h)
                predicted = [(q + 1) ** s * value for value in convolve(old, kernel, s)]
                assert predicted == normalized_local_series(s, q + 1, h)


def verify_prime_support_diagnostics() -> None:
    # Finite evidence for the prime-full sufficiency conjecture.
    for s in range(3, 17):
        for q in range(1, s):
            _, grade = primitive_k1_row(s, q)
            for p in primerange(2, q + 1):
                prime_power = largest_prime_power_at_most(q, p)
                if q % prime_power == 0:
                    assert grade % p != 0

            # Rigorous witness used in the report: h=0, j=s-1.
            witness = Fraction(q ** (s - 1), factorial(s - 1))
            for p in primerange(s // 2 + 1, s):
                assert (grade % p == 0) == (q != p)
                assert (vp_fraction(witness, p) < 0) == (q != p)


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for marker in (
        "LOCAL_DIVIDED_DERIVATIVE_FORMULA:                 PROVED",
        "ADJACENT_LAYER_LOCAL_CONVOLUTION:                 PROVED",
        "FIXED_NUMBER_OF_ADJACENT_LAYERS_GRADE_ONE:       IMPOSSIBLE_ASYMPTOTICALLY",
        "PRIME_FULL_INTEGRALITY_ALL_S:                    PROVED",
        "ALL_S_GCD_ONE:                                    PROVED",
    ):
        assert marker in report
    verify_exact_formula_and_recurrence()
    verify_prime_support_diagnostics()

    # Finite audit of the elementary inequalities in the all-s proof.  The
    # report proves them symbolically; this loop guards floor/index choices.
    for s in range(3, 40):
        for q in range(1, s):
            for p in primerange(2, q + 1):
                power = largest_prime_power_at_most(q, p)
                if q % power:
                    continue
                a = vp_integer(q, p)
                assert power == p**a and q < p ** (a + 1)
                for h in range(q):
                    t = vp_integer(q - h, p)
                    assert t <= a
                    assert vp_integer(comb(q, h), p) >= a - t
                    for j in range(s):
                        m = s - 1 - j
                        assert a * m + vp_integer(factorial(j), p) <= a * (s - 1)
    print("KAWASHIMA_PRIMEFULL_RECURRENCE_CHECK: PASS")
    print("exact local formula and adjacent recurrence: 3 <= s <= 9")
    print("prime-full p-integrality diagnostic: 3 <= s <= 16")
    print("prime-full all-s lemma and cross-layer gcd one: PROVED")
    print("large-prime mandatory-layer witness: 3 <= s <= 16")


if __name__ == "__main__":
    main()
