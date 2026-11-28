"""Exact low-memory audit of cross-layer content in the Kawashima k=1 rows.

The computation deliberately keeps one rational row at a time.  It records
the primitive endpoint grade before any global rational saturation and then
takes running gcds across q-layers.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import ceil, factorial, gcd, lcm
from pathlib import Path

from check_t4_h3_kawashima_multik_smith import pade_row


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-FRACTION-FREE-LOCAL-CONTENT-AUDIT.md"
MAX_S = 20


def factor_integer(n: int) -> dict[int, int]:
    factors: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def valuation(n: int, p: int) -> int:
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def cutoff_layer(s: int) -> int:
    """First q for which q(s-1)+s >= floor(s^2/2)."""
    target = s * s // 2
    return max(1, ceil((target - s) / (s - 1)))


def primitive_k1_row(s: int, q: int) -> tuple[list[int], int]:
    """Primitive row normalized to rational endpoint one, then cleared once."""
    low, boundary, order = pade_row(s, q, 1)
    assert order == q * (s - 1) + s
    assert boundary[0] == Fraction(1, factorial(q) ** s)
    assert all(value == 0 for value in boundary[1:])

    normalized = [value / boundary[0] for value in low] + [Fraction(1)]
    grade = reduce(lcm, (value.denominator for value in normalized), 1)
    row = [int(value * grade) for value in normalized]
    assert reduce(gcd, (abs(value) for value in row), 0) == 1
    assert row[-1] == grade
    return row, grade


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return g,x,y with xa+yb=g>=0."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def sequential_bezout_row(s: int) -> list[int]:
    """A fixed, non-optimized Bezout construction used only as a diagnostic."""
    combined: list[int] | None = None
    current_grade = 0
    for q in range(cutoff_layer(s), s):
        row, grade = primitive_k1_row(s, q)
        if combined is None:
            combined = row
            current_grade = grade
            continue
        new_grade, left, right = extended_gcd(current_grade, grade)
        combined = [left * a + right * b for a, b in zip(combined, row)]
        current_grade = new_grade
    assert combined is not None and combined[-1] == 1
    return combined


def main() -> None:
    assert REPORT.exists()

    all_grades: dict[int, list[tuple[int, int]]] = {}
    min_grade_bits: dict[int, tuple[int, int]] = {}
    layers_to_one: dict[int, int] = {}
    ledger_20: list[tuple[int, dict[int, int]]] = []

    for s in range(3, MAX_S + 1):
        q0 = cutoff_layer(s)
        running = 0
        grades: list[tuple[int, int]] = []
        first_one: int | None = None
        for layer_count, q in enumerate(range(q0, s), start=1):
            _, grade = primitive_k1_row(s, q)
            grades.append((q, grade))
            running = gcd(running, grade)
            if running == 1 and first_one is None:
                first_one = layer_count
            if s == 20:
                ledger_20.append((q, factor_integer(running)))
        assert running == 1
        assert first_one is not None
        all_grades[s] = grades
        layers_to_one[s] = first_one
        best_q, best_grade = min(grades, key=lambda item: item[1].bit_length())
        min_grade_bits[s] = (best_q, best_grade.bit_length())

    # This explicitly kills the tempting early small-prime estimate.
    grade_12_6 = dict(all_grades[12])[6]
    assert valuation(grade_12_6, 5) == 11
    assert valuation(grade_12_6, 5) > 2 * 12 / (5 - 1)

    expected_ledger_20 = [
        (10, {2: 35, 3: 37, 7: 18, 11: 1, 13: 1, 17: 1, 19: 1}),
        (11, {2: 35, 3: 37, 7: 18, 13: 1, 17: 1, 19: 1}),
        (12, {2: 15, 3: 18, 7: 18, 13: 1, 17: 1, 19: 1}),
        (13, {2: 15, 3: 18, 7: 18, 17: 1, 19: 1}),
        (14, {2: 15, 3: 18, 17: 1, 19: 1}),
        (15, {2: 15, 3: 18, 17: 1, 19: 1}),
        (16, {3: 18, 17: 1, 19: 1}),
        (17, {3: 18, 19: 1}),
        (18, {19: 1}),
        (19, {}),
    ]
    assert ledger_20 == expected_ledger_20

    expected_bezout_bits = {3: 5, 4: 14, 5: 19, 6: 48, 7: 61, 8: 124, 9: 137}
    actual_bezout_bits = {
        s: max(abs(value) for value in sequential_bezout_row(s)).bit_length()
        for s in expected_bezout_bits
    }
    assert actual_bezout_bits == expected_bezout_bits

    print("KAWASHIMA_FRACTION_FREE_LOCAL_CONTENT_CHECK: PASS")
    print(f"exact_range: 3 <= s <= {MAX_S}")
    print("endpoint_gcds:", {s: 1 for s in all_grades})
    print("layers_to_gcd_one:", layers_to_one)
    print("minimum_single_row_grade_bits:", min_grade_bits)
    print("s20_running_prime_content:", ledger_20)
    print("counterexample: v_5(g_(12,6)) = 11 > 6")
    print("sequential_bezout_bits:", actual_bezout_bits)


if __name__ == "__main__":
    main()
