"""Measures the exchange span needed in quadratic flag fibers."""

from __future__ import annotations

from collections import defaultdict

from nested_tail_flag_count import compositions
from periodic_wall_tableau_count import interleaved_runs, is_flag


def bases(blocks: int) -> list[tuple[int, ...]]:
    return [
        tuple(interleaved_runs(exponents))
        for exponents in compositions(2 * blocks, 2 * blocks)
        if is_flag(exponents)
    ]


def fiber_pairs(base: list[tuple[int, ...]]):
    fibers = defaultdict(list)
    for first, left in enumerate(base):
        for second in range(first, len(base)):
            right = base[second]
            total = tuple(a + b for a, b in zip(left, right))
            fibers[total].append((first, second))
    return fibers


def disconnected_fibers(blocks: int, maximum_span: int) -> int:
    base = bases(blocks)
    indices = {vector: index for index, vector in enumerate(base)}
    disconnected = 0
    for pairs in fiber_pairs(base).values():
        fiber = set(pairs)
        seen = {next(iter(fiber))}
        pending = list(seen)
        while pending:
            first, second = pending.pop()
            left, right = list(base[first]), list(base[second])
            for source in range(2 * blocks):
                for target in range(
                    source + 1, min(2 * blocks, source + maximum_span + 1)
                ):
                    for sign in (-1, 1):
                        new_left, new_right = left.copy(), right.copy()
                        new_left[source] -= sign
                        new_left[target] += sign
                        new_right[source] += sign
                        new_right[target] -= sign
                        if min(new_left) < 0 or min(new_right) < 0:
                            continue
                        left_tuple, right_tuple = tuple(new_left), tuple(new_right)
                        if left_tuple not in indices or right_tuple not in indices:
                            continue
                        edge = tuple(
                            sorted((indices[left_tuple], indices[right_tuple]))
                        )
                        if edge in fiber and edge not in seen:
                            seen.add(edge)
                            pending.append(edge)
        disconnected += len(seen) != len(fiber)
    return disconnected


if __name__ == "__main__":
    expected = {2: [9, 1, 0], 3: [764, 122, 13, 1, 0]}
    for blocks, target in expected.items():
        observed = [
            disconnected_fibers(blocks, span)
            for span in range(1, 2 * blocks)
        ]
        assert observed == target
        print(f"n={blocks} disconnected fibers by maximum span={observed}")
