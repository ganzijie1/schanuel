"""Audit the centre-equivariant controllability complex of Note 1571."""

from __future__ import annotations

from math import factorial

from flint import nmod_mat

import importlib.util
from pathlib import Path


PRIME = 1_000_003


def load_previous():
    path = Path(__file__).with_name("check-centre-stable-low-closure.py")
    spec = importlib.util.spec_from_file_location("centre_closure", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def low_evaluation(module, degree: int):
    _rows, columns, low, _threshold = module.data(degree)
    matrix = nmod_mat(len(low), len(columns), PRIME)
    for rr, (q, v) in enumerate(low):
        for cc, (s, k, i) in enumerate(columns):
            if q >= i:
                value = s**v * factorial(q) // factorial(q - i) * k ** (q - i)
                if value:
                    matrix[rr, cc] = value % PRIME
    return columns, matrix


def infinitesimal(columns):
    index = {column: j for j, column in enumerate(columns)}
    matrix = nmod_mat(len(columns), len(columns), PRIME)
    for s, k, i in columns:
        if i:
            matrix[index[(s, k, i - 1)], index[(s, k, i)]] = i
    return matrix


def vertical_stack(blocks, columns: int):
    result = nmod_mat(sum(block.nrows() for block in blocks), columns, PRIME)
    offset = 0
    for block in blocks:
        for i in range(block.nrows()):
            for j in range(columns):
                value = block[i, j]
                if value:
                    result[offset + i, j] = value
        offset += block.nrows()
    return result


def audit_degree(module, degree: int):
    columns, low = low_evaluation(module, degree)
    nilpotent = infinitesimal(columns)
    blocks = [low]
    for _ in range(degree):
        blocks.append(blocks[-1] * nilpotent)
    zero = nmod_mat(blocks[-1].nrows(), blocks[-1].ncols(), PRIME)
    assert blocks[-1] * nilpotent == zero

    differential = vertical_stack(blocks, len(columns))
    rank = differential.rank()
    total = len(columns)
    low_dimension = low.nrows()
    high_dimension = total - low_dimension
    h0 = total - rank
    h1 = (degree + 1) * low_dimension - rank

    # Blockwise form of N_E d=d N_V.  The last block maps to zero.
    for n in range(degree):
        assert blocks[n] * nilpotent == blocks[n + 1]
    assert blocks[degree] * nilpotent == zero

    if degree >= 4:
        assert h0 == 0
    return degree, total, low_dimension, high_dimension, rank, h0, h1


def main() -> None:
    module = load_previous()
    print("D total low high rank H0 H1")
    records = []
    for degree in range(2, 9):
        record = audit_degree(module, degree)
        records.append(record)
        print(*record)

    assert records[0][5] == 7
    assert records[1][5] == 10
    assert records[2][5] == 0
    assert all(record[6] != record[3] for record in records[2:])
    print("PASS: equivariant controllability cone kills H0 from D=4 onward")


if __name__ == "__main__":
    main()
