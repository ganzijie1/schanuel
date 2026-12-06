#!/usr/bin/env python3
"""Audit Note 1509's capacity formulas and inverse-Ferrers reduction.

The inverse calculation is modular and is finite evidence only.  The
dimension formulas and the fixed-depth counterexamples are exact integer
identities.
"""

from __future__ import annotations

from argparse import ArgumentParser

from flint import nmod_mat


P = 1_000_003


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


def capacity_from_rows(D: int, h: int) -> int:
    T = tau(D) - h
    return sum(max(0, width + v - T) for v, width in enumerate(lengths(D)))


def capacity_closed(D: int, h: int) -> int:
    if D % 2 == 0:
        d = D // 2
        return h + sum(
            max(0, h - (j - 1) ** 2) + max(0, h + 1 - (j - 1) ** 2)
            for j in range(1, d + 1)
        )
    d = (D - 1) // 2
    return sum(
        max(0, h - j * (j - 1)) + max(0, h + 1 - j * (j - 1))
        for j in range(d + 1)
    )


def columns(D: int):
    return [
        (s, k, i)
        for s in range(D + 1)
        for k in range(s + 1)
        for i in range(D - s + 1)
    ]


def falling(q: int, i: int) -> int:
    value = 1
    for j in range(i):
        value *= q - j
    return value


def reduced_symbol_rank(D: int, h: int) -> tuple[int, int, int]:
    """Return R, capacity, and rank of U B^{-1} on high Ferrers rows."""
    T = tau(D) - h
    R = (T - 1) // (D + 1)
    cols = columns(D)
    mons = [
        (q, v)
        for v, width in enumerate(lengths(D))
        for q in range(width)
    ]
    B = nmod_mat(
        [
            [
                falling(q, i) * pow(k, q - i, P) * pow(s, v, P) % P
                if q >= i
                else 0
                for s, k, i in cols
            ]
            for q, v in mons
        ],
        P,
    )
    assert B.nrows() == B.ncols() and B.rank() == len(cols)
    U = nmod_mat(
        [[1 if i == r else 0 for s, k, i in cols] for r in range(1, R + 1)],
        P,
    )
    high = [j for j, (q, v) in enumerate(mons) if q + v >= T]
    coefficients = U * B.inv()
    small = nmod_mat(
        [[int(coefficients[r, j]) for j in high] for r in range(R)], P
    )
    return R, len(high), small.rank()


def audit(exact_through: int, inverse_through: int) -> None:
    for D in range(3, exact_through + 1):
        for h in range(0, min(tau(D), 20)):
            assert capacity_from_rows(D, h) == capacity_closed(D, h)

    assert capacity_closed(22, 1) == 5
    assert (tau(22) - 2) // 23 == 6
    assert capacity_closed(27, 1) == 6
    assert (tau(27) - 2) // 28 == 7

    for D in range(3, inverse_through + 1):
        terminal = tau(D)
        found = None
        for h in range(terminal):
            T = terminal - h
            R = (T - 1) // (D + 1)
            if R == 0 or capacity_closed(D, h) < R:
                continue
            record = reduced_symbol_rank(D, h)
            if record[2] == R:
                found = (h, *record)
                break
        assert found is not None
        print(f"D={D:2d} first full-rank (h,R,capacity,rank)={found}")

    print("PASS: exact capacities, fixed-depth obstructions, and finite inverse-Ferrers ranks")


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--exact-through", type=int, default=100)
    parser.add_argument("--inverse-through", type=int, default=10)
    args = parser.parse_args()
    audit(args.exact_through, args.inverse_through)


if __name__ == "__main__":
    main()
