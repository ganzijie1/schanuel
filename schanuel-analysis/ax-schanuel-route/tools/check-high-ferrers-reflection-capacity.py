#!/usr/bin/env python3
"""Exact combinatorial checks for Note 1520."""

from __future__ import annotations

from argparse import ArgumentParser


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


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
    answer = []
    for j in range(d + 1):
        answer += [top - j * (j + 1)] * 2
    return answer


def central_order(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        answer = [d]
        for j in range(1, d + 1):
            answer += [d - j, d + j]
        return answer
    d = (D - 1) // 2
    answer = []
    for j in range(d + 1):
        answer += [d - j, d + 1 + j]
    return answer


def audit(through_D: int) -> None:
    minimum_surplus = None
    minimum_record = None
    for D in range(7, through_D + 1):
        h = ceil_two_thirds(D) + 1
        T = tau(D) - h
        row_lengths = lengths(D)
        sigma = central_order(D)
        intervals = []
        for v, width in enumerate(row_lengths):
            first = max(0, T - v)
            if first < width:
                intervals.append((v, first, width))
        active = {v for v, _, _ in intervals}
        zero_position = sigma.index(0)
        assert zero_position not in active, (D, h, zero_position)

        if D % 2 == 0:
            d = D // 2
            assert zero_position == 2 * d - 1
            assert h <= (d - 1) ** 2
        else:
            d = (D - 1) // 2
            assert zero_position == 2 * d
            assert h <= d * (d - 1)

        dimension = sum(stop - first for _, first, stop in intervals)
        trace = sum(
            0 if (stop - first) % 2 == 0 else (1 if first % 2 == 0 else -1)
            for _, first, stop in intervals
        )
        plus = (dimension + trace) // 2
        minus = (dimension - trace) // 2
        assert plus + minus == dimension
        assert abs(trace) <= len(active)

        R = (T - 1) // (D + 1)
        need_odd = (R + 1) // 2
        need_even = R // 2
        assert minus >= need_odd, (D, minus, need_odd)
        assert plus >= need_even, (D, plus, need_even)
        surplus = min(minus - need_odd, plus - need_even)
        if minimum_surplus is None or surplus < minimum_surplus:
            minimum_surplus = surplus
            minimum_record = (D, h, T, R, dimension, trace, plus, minus)

    print(
        "PASS: zero fibre excluded and both reflection parities have capacity",
        f"for 7<=D<={through_D}; minimum surplus {minimum_surplus}",
        minimum_record,
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=1000)
    args = parser.parse_args()
    audit(args.through_D)


if __name__ == "__main__":
    main()
