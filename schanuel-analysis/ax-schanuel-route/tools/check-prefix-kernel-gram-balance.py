#!/usr/bin/env python3
"""Exact Gram/Pluecker ledger for normalized endpoint prefix kernels."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "factorial_transfer",
    ROOT / "tools" / "check-factorial-popov-kernel-transfer.py",
)
TRANSFER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(TRANSFER)


def log_integer(value: int) -> float:
    value = abs(int(value))
    assert value > 0
    bits = value.bit_length()
    if bits < 1000:
        return math.log(value)
    return (bits - 1) * math.log(2) + math.log(value / (1 << (bits - 1)))


def gram_report(side: int, truncation: int) -> dict[str, float | int]:
    matrix = TRANSFER.normalized_matrix(
        TRANSFER.endpoint_matrix(side, truncation), side
    )
    smith = matrix.snf()
    divisor = math.prod(abs(int(smith[i, i])) for i in range(truncation))
    row_gram_determinant = int((matrix * matrix.transpose()).det())

    saturated = TRANSFER.saturated_kernel(matrix)
    kernel_gram_determinant = int((saturated * saturated.transpose()).det())
    # Exact primitive Pluecker / orthogonal-complement identity.
    assert row_gram_determinant == divisor * divisor * kernel_gram_determinant

    reduced = saturated.lll()
    rank = reduced.nrows()
    gram = reduced * reduced.transpose()
    assert int(gram.det()) == kernel_gram_determinant
    squared_norms = [int(gram[i, i]) for i in range(rank)]
    log_determinant = 0.5 * log_integer(kernel_gram_determinant)
    defect = 0.5 * (
        sum(log_integer(value) for value in squared_norms)
        - log_integer(kernel_gram_determinant)
    )
    spread = 0.5 * (
        max(log_integer(value) for value in squared_norms)
        - min(log_integer(value) for value in squared_norms)
    )
    height = max(abs(int(value)) for value in reduced.entries())
    maximum_row_norm = 0.5 * max(log_integer(value) for value in squared_norms)

    # The exact balance ledger: max row norm <= average log row norm + spread.
    ledger = log_determinant / rank + defect / rank + spread
    assert maximum_row_norm <= ledger + 1e-10
    assert math.log(height) <= maximum_row_norm + 1e-10

    # Any q independent vectors of sup height H have determinant at most
    # (sqrt(N) H)^q.  This audits the rigorous determinant lower bound.
    number_columns = side * side
    assert kernel_gram_determinant <= (number_columns * height * height) ** rank

    diagonal_dominance_ratio = max(
        sum(abs(int(gram[i, j])) for j in range(rank) if j != i)
        / int(gram[i, i])
        for i in range(rank)
    )
    return {
        "side": side,
        "truncation": truncation,
        "rank": rank,
        "logdet_over_T2": log_determinant / truncation**2,
        "detroot_over_T": (log_determinant / rank) / truncation,
        "basis_height_over_T": math.log(height) / truncation,
        "defect_per_rank": defect / rank,
        "defect_term_over_T": defect / (rank * truncation),
        "spread_over_T": spread / truncation,
        "diagonal_dominance_ratio": diagonal_dominance_ratio,
    }


def main() -> None:
    # T=floor(D^(3/2)) is a scalable underdetermined proxy: q remains a
    # positive fraction of D^2.  It is finite evidence, not an asymptotic
    # realization of D log D=o(T).
    expected = {
        4: (8, 8, 0.381009, 0.381009, 0.617705, 0.007071, 0.341764, 1.935252),
        5: (11, 14, 0.449401, 0.353101, 0.449240, 0.009027, 0.184193, 3.136017),
        6: (14, 22, 0.502319, 0.319658, 0.592504, 0.021309, 0.322173, 5.480494),
        7: (18, 31, 0.551920, 0.320470, 0.619524, 0.024464, 0.347315, 7.689105),
        8: (22, 42, 0.591977, 0.310083, 0.564451, 0.030572, 0.281637, 9.891794),
    }
    for side, wanted in expected.items():
        truncation, rank, det_t2, detroot_t, height_t, defect_t, spread_t, dominance = wanted
        report = gram_report(side, truncation)
        assert report["rank"] == rank
        observed = (
            report["logdet_over_T2"],
            report["detroot_over_T"],
            report["basis_height_over_T"],
            report["defect_term_over_T"],
            report["spread_over_T"],
            report["diagonal_dominance_ratio"],
        )
        target = (det_t2, detroot_t, height_t, defect_t, spread_t, dominance)
        assert all(abs(float(a) - b) < 5e-7 for a, b in zip(observed, target))

    # A simple diagonal-dominance proof already fails at the first proxy and
    # deteriorates with D, despite the small aggregate volume defect.
    assert gram_report(4, 8)["diagonal_dominance_ratio"] > 1
    assert gram_report(8, 22)["diagonal_dominance_ratio"] > 9

    print(
        "PASS: primitive Pluecker identity, determinant lower bound, exact "
        "Gram balance ledger, scalable proxies, and diagonal-dominance failure"
    )


if __name__ == "__main__":
    main()
