#!/usr/bin/env python3
"""Exact checker for the A15 weighted-assembly contract.

This verifies a finite rational certificate.  It does not prove uniform bounds or
instantiate WeightedT2AssemblyAndKernelComplement.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def q(value: object) -> Fraction:
    return Fraction(str(value))


def matrix(raw: list[list[object]]) -> list[list[Fraction]]:
    assert raw and raw[0], "matrix must be nonempty"
    width = len(raw[0])
    assert all(len(row) == width for row in raw), "ragged matrix"
    return [[q(value) for value in row] for row in raw]


def shape(a: list[list[Fraction]]) -> tuple[int, int]:
    return len(a), len(a[0])


def transpose(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [list(column) for column in zip(*a)]


def matmul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    assert shape(a)[1] == shape(b)[0], "matrix product dimension mismatch"
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, column)) for column in bt] for row in a]


def add(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    assert shape(a) == shape(b), "matrix sum dimension mismatch"
    return [[x + y for x, y in zip(arow, brow)] for arow, brow in zip(a, b)]


def zeros(n: int) -> list[list[Fraction]]:
    return [[Fraction(0) for _ in range(n)] for _ in range(n)]


def determinant(a: list[list[Fraction]]) -> Fraction:
    n, m = shape(a)
    assert n == m, "determinant requires a square matrix"
    work = [row[:] for row in a]
    result = Fraction(1)
    for col in range(n):
        pivot = next((row for row in range(col, n) if work[row][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            result = -result
        pivot_value = work[col][col]
        result *= pivot_value
        for row in range(col + 1, n):
            factor = work[row][col] / pivot_value
            for k in range(col + 1, n):
                work[row][k] -= factor * work[col][k]
    return result


def rank(a: list[list[Fraction]]) -> int:
    work = [row[:] for row in a]
    rows, cols = shape(work)
    pivot_row = 0
    for col in range(cols):
        pivot = next((row for row in range(pivot_row, rows) if work[row][col]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        pivot_value = work[pivot_row][col]
        work[pivot_row] = [value / pivot_value for value in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][col]:
                factor = work[row][col]
                work[row] = [x - factor * y for x, y in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def assert_symmetric_positive_definite(a: list[list[Fraction]], label: str) -> None:
    n, m = shape(a)
    assert n == m, f"{label} must be square"
    assert a == transpose(a), f"{label} must be symmetric"
    for k in range(1, n + 1):
        leading = [row[:k] for row in a[:k]]
        assert determinant(leading) > 0, f"{label} is not positive definite"


def pullback(a: list[list[Fraction]], h: list[list[Fraction]]) -> list[list[Fraction]]:
    return matmul(matmul(transpose(a), h), a)


def check(path: Path) -> None:
    payload = json.loads(path.read_text(encoding="utf-8"))
    claim_boundary = payload["claim_boundary"]
    assert isinstance(claim_boundary, str) and claim_boundary, "claim boundary is required"
    assert payload["source_lattice_key"] == payload["primitive_line_key"], (
        "source lattice and primitive determinant line must have the same object key"
    )

    grams = [matrix(raw) for raw in payload["fibre_grams"]]
    assemblies = [matrix(raw) for raw in payload["assembly_components"]]
    assert len(grams) == len(assemblies) and grams, "one Gram is required per assembly"

    source_rank = shape(assemblies[0])[1]
    global_gram = zeros(source_rank)
    assembled_energy = Fraction(0)
    stacked: list[list[Fraction]] = []
    for index, (h, a) in enumerate(zip(grams, assemblies)):
        assert_symmetric_positive_definite(h, f"fibre_gram[{index}]")
        assert shape(a)[0] == shape(h)[0], "assembly target and fibre Gram mismatch"
        assert shape(a)[1] == source_rank, "assembly source mismatch"
        local_pullback = pullback(a, h)
        global_gram = add(global_gram, local_pullback)
        assembled_energy += sum(local_pullback[i][i] for i in range(source_rank))
        stacked.extend(a)

    complement = matrix(payload["kernel_complement_factor"])
    assert shape(complement)[1] == source_rank, "kernel complement source mismatch"
    stacked.extend(complement)
    assert rank(stacked) == source_rank, "INCOMPLETE_KERNEL_COMPLEMENT"
    complement_gram = matmul(transpose(complement), complement)
    complement_energy = sum(complement_gram[i][i] for i in range(source_rank))
    global_gram = add(global_gram, complement_gram)
    assert_symmetric_positive_definite(global_gram, "global_gram")

    expected = matrix(payload["expected_global_gram"])
    assert global_gram == expected, "global Gram reconstruction mismatch"
    trace = sum(global_gram[i][i] for i in range(source_rank))
    det = determinant(global_gram)
    assert trace == assembled_energy + complement_energy, "joint energy identity mismatch"
    assert trace == q(payload["expected_trace"]), "energy/trace mismatch"
    assert det == q(payload["expected_determinant"]), "determinant mismatch"

    finite_ids = payload["finite_charge_ids"]
    arch_ids = payload["archimedean_charge_ids"]
    assert len(finite_ids) == len(set(finite_ids)), "duplicate finite charge owner"
    assert len(arch_ids) == len(set(arch_ids)), "duplicate archimedean charge owner"
    assert set(finite_ids).isdisjoint(arch_ids), "finite/archimedean double charge"

    print("RH_A15_WEIGHTED_ASSEMBLY_KERNEL_COMPLEMENT_AUDIT=PASS")
    print(
        f"source_rank={source_rank} assembled_energy={assembled_energy} "
        f"complement_energy={complement_energy} trace={trace} determinant={det}"
    )
    print(f"claim_boundary={claim_boundary}")


def main() -> None:
    default = Path(__file__).with_name("rh_a15_weighted_assembly_kernel_complement_toy.json")
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path, default=default)
    args = parser.parse_args()
    check(args.certificate)


if __name__ == "__main__":
    main()
