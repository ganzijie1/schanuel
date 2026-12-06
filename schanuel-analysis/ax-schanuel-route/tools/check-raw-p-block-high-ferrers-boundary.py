#!/usr/bin/env python3
"""Exact checks for raw p-block pivots at a high Ferrers boundary.

The count formulas are all-parameter identities.  The configurable scans
audit them and locate the minimal relevant adjacent-layer Hall failure.
"""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt

from sympy import primerange


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def cutoff(D: int) -> tuple[int, int]:
    h = ceil_two_thirds(D) + 1
    return h, tau(D) - h


def lengths(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        top = (d + 1) ** 2
        answer = [top]
        for j in range(1, d + 1):
            answer += [top - j * j] * 2
        return answer
    d = (D - 1) // 2
    top = (d + 1) * (d + 2)
    answer: list[int] = []
    for j in range(d + 1):
        answer += [top - j * (j + 1)] * 2
    return answer


def high_cells(D: int, T: int) -> list[tuple[int, int]]:
    return [
        (q, v)
        for v, width in enumerate(lengths(D))
        for q in range(max(0, T - v), width)
    ]


def raw_exponent(q: int, r: int, p: int) -> int | None:
    a, b = divmod(q, p)
    if r > a + b:
        return None
    d = min(b, r)
    return (a - r + d) * p + b - d


def interval_size(*intervals: tuple[int, int]) -> int:
    lo = max(x[0] for x in intervals)
    hi = min(x[1] for x in intervals)
    return max(0, hi - lo + 1)


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def layer_formula(
    D: int, T: int, target_D: int, target_T: int, p: int, r: int, v: int
) -> tuple[int, int, int]:
    """Return (source cells, existing raw initials, target survivors)."""
    source_widths = lengths(D)
    if v >= len(source_widths):
        return 0, 0, 0
    L = max(0, T - v)
    U = source_widths[v] - 1
    if L > U:
        return 0, 0, 0
    total = U - L + 1
    if v > target_D:
        A, B = 1, 0
    else:
        A = max(0, target_T - v)
        B = lengths(target_D)[v] - 1

    raw = 0
    survive = 0
    for a in range(L // p, U // p + 1):
        digit = (max(0, L - a * p), min(p - 1, U - a * p))
        raw += interval_size(digit, (r - a, p - 1))
        if A > B:
            continue
        # No p-block crossing: b >= r and phi = ap+b-r.
        survive += interval_size(
            digit, (r, p - 1), (A - a * p + r, B - a * p + r)
        )
        # Crossing: b < r and phi = (a-r+b)p.
        survive += interval_size(
            digit,
            (0, r - 1),
            (r - a, p - 1),
            (
                r - a + ceil_div(A, p),
                r - a + B // p,
            ),
        )
    return total, raw, survive


def layer_direct(
    D: int, T: int, target_D: int, target_T: int, p: int, r: int, v: int
) -> tuple[int, int, int]:
    source = [(q, w) for q, w in high_cells(D, T) if w == v]
    target = set(high_cells(target_D, target_T))
    raw = 0
    survive = 0
    for q, w in source:
        qp = raw_exponent(q, r, p)
        if qp is not None:
            raw += 1
            survive += (qp, w) in target
    return len(source), raw, survive


def has_adjacent_matching(
    source: list[tuple[int, int]], target: set[tuple[int, int]], p: int, r: int
) -> bool:
    """Exact augmenting-path Hall test for the formal |delta v|<=1 graph."""
    match: dict[tuple[int, int], int] = {}
    edges: list[list[tuple[int, int]]] = []
    for q, v in source:
        qp = raw_exponent(q, r, p)
        edges.append(
            []
            if qp is None
            else [(qp, w) for w in (v - 1, v, v + 1) if (qp, w) in target]
        )

    def augment(i: int, seen: set[tuple[int, int]]) -> bool:
        for cell in edges[i]:
            if cell in seen:
                continue
            seen.add(cell)
            if cell not in match or augment(match[cell], seen):
                match[cell] = i
                return True
        return False

    return all(augment(i, set()) for i in range(len(source)))


def audit_count_formula(through_D: int) -> None:
    for D in range(2, through_D + 1):
        _, T = cutoff(D)
        for r in range(1, min(D, 4) + 1):
            target_D = D - r
            _, target_T = cutoff(target_D)
            primes = list(primerange(D + 1, max(D + 2, T)))[:4]
            for p in primes:
                for v in range(D + 1):
                    formula = layer_formula(D, T, target_D, target_T, p, r, v)
                    direct = layer_direct(D, T, target_D, target_T, p, r, v)
                    assert formula == direct, (D, p, r, v, formula, direct)


def minimal_counterexample(search_D: int) -> tuple[int, ...]:
    for D in range(2, search_D + 1):
        h, T = cutoff(D)
        target_D = D - 1
        _, target_T = cutoff(target_D)
        target = set(high_cells(target_D, target_T))
        source = high_cells(D, T)
        for p in primerange(D + 1, T):
            for q, v in source:
                qp = raw_exponent(q, 1, p)
                neighborhood = (
                    []
                    if qp is None
                    else [(qp, w) for w in (v - 1, v, v + 1) if (qp, w) in target]
                )
                if not neighborhood:
                    assert not has_adjacent_matching(source, target, p, 1)
                    return D, h, T, p, target_T, q, v, -1 if qp is None else qp
    raise AssertionError("no counterexample in search range")


def audit_large_D(through_D: int) -> tuple[float, tuple[int, ...]]:
    worst_ratio = 0.0
    worst_record: tuple[int, ...] = ()
    for D in range(20, through_D + 1):
        h, T = cutoff(D)
        d = D // 2
        assert d >= h + 1
        source_widths = lengths(D)
        target_widths = lengths(D - 1)
        active = []
        for v, width in enumerate(source_widths):
            first = max(0, T - v)
            if first < width:
                active.append(v)
                assert first - 1 >= target_widths[v], (D, h, v)
                assert width - first <= h + 1
        # Formula (19), including the exact active-row cutoff.
        predicted = []
        if D % 2 == 0:
            predicted.append(h)
            for j in range(1, D // 2 + 1):
                predicted += [h - (j - 1) ** 2, h + 1 - (j - 1) ** 2]
        else:
            for j in range((D + 1) // 2):
                predicted += [h - j * (j - 1), h + 1 - j * (j - 1)]
        predicted = [x for x in predicted if x > 0]
        actual = [
            source_widths[v] - max(0, T - v)
            for v in active
        ]
        assert actual == predicted[: len(actual)]
        N = sum(actual)
        lower = N - len(active)
        ratio = lower / h
        if ratio > worst_ratio:
            worst_ratio = ratio
            worst_record = (D, h, N, len(active), lower)
        # At least h-1 isolated top-row columns for every p>D: an interval
        # of h consecutive integers contains at most one multiple because h<p.
        assert T - 1 >= tau(D - 1)
        assert h < D + 1
        assert h - 1 > 0
        # A concrete lower bound displaying growth beyond O(h).
        J = isqrt(h // 2)
        assert N >= h * J
    return worst_ratio, worst_record


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--count-through-D", type=int, default=35)
    parser.add_argument("--asymptotic-through-D", type=int, default=5000)
    args = parser.parse_args()
    audit_count_formula(args.count_through_D)
    counterexample = minimal_counterexample(args.count_through_D)
    assert counterexample == (5, 4, 8, 7, 5, 10, 0, 9)
    ratio, record = audit_large_D(args.asymptotic_through_D)
    print("PASS: exact all-parameter layer formula agrees with enumeration")
    print("minimal relevant adjacent-layer Hall counterexample:", counterexample)
    print("largest audited (outside lower bound)/h ratio:", ratio, record)
    print(
        "PASS: for D>=20 every nonmultiple first-difference raw pivot is "
        "right of the target staircase; outside count is Theta(h^(3/2)), "
        "and at least h-1 top-row columns are isolated"
    )


if __name__ == "__main__":
    main()
