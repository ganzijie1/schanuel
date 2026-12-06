"""Finite checks for the pivot lemma in notes 235 and 237."""

from __future__ import annotations

import argparse
import random


PRIME = 1_000_003


def inv(value: int) -> int:
    return pow(value % PRIME, PRIME - 2, PRIME)


def reverse_echelon(vectors: list[list[int]]) -> tuple[list[list[int]], list[int]]:
    rows = [[x % PRIME for x in row] for row in vectors]
    basis: list[list[int]] = []
    pivots: list[int] = []
    for row in rows:
        for old, pivot in zip(basis, pivots):
            factor = row[pivot]
            if factor:
                row = [(x - factor * y) % PRIME for x, y in zip(row, old)]
        nonzero = [i for i, value in enumerate(row) if value]
        if not nonzero:
            continue
        pivot = nonzero[-1]
        scale = inv(row[pivot])
        row = [(scale * x) % PRIME for x in row]
        for i, old in enumerate(basis):
            factor = old[pivot]
            if factor:
                basis[i] = [(x - factor * y) % PRIME for x, y in zip(old, row)]
        insert = 0
        while insert < len(pivots) and pivots[insert] > pivot:
            insert += 1
        basis.insert(insert, row)
        pivots.insert(insert, pivot)
    return basis, pivots


def multiply(matrix: list[list[int]], vectors: list[list[int]]) -> list[list[int]]:
    return [
        [sum(matrix[i][j] * row[j] for j in range(len(row))) % PRIME
         for i in range(len(matrix))]
        for row in vectors
    ]


def run(seed: int, trials: int) -> None:
    rng = random.Random(seed)
    for _ in range(trials):
        size = rng.randint(2, 20)
        rank = rng.randint(1, size)
        matrix = [[0] * size for _ in range(size)]
        for i in range(size):
            matrix[i][i] = 1
            for j in range(i + 1, size):
                matrix[i][j] = rng.randrange(PRIME)
        vectors = [[rng.randrange(PRIME) for _ in range(size)] for _ in range(rank)]
        basis, pivots = reverse_echelon(vectors)
        image_basis, image_pivots = reverse_echelon(multiply(matrix, basis))
        if pivots != image_pivots:
            raise AssertionError((pivots, image_pivots))
        for row, image_row, pivot in zip(basis, image_basis, pivots):
            if row[pivot] != image_row[pivot]:
                raise AssertionError("pivot coefficient changed")
    print(f"passed {trials} random unitriangular pivot checks (seed={seed})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=237)
    parser.add_argument("--trials", type=int, default=500)
    args = parser.parse_args()
    run(args.seed, args.trials)

