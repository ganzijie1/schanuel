#!/usr/bin/env python3
"""Exact certificate for the unique D<=30 Pascal-prefix resonance at D=21."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import prod
from pathlib import Path

from flint import nmod_mat


PATH = Path(__file__).with_name("analyze-exact-pascal-boundary-staircase.py")
SPEC = spec_from_file_location("pascal_staircase", PATH)
pascal = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(pascal)


def localized_residual(matrix, D: int) -> int:
    diagonal = matrix.snf()
    invariants = [abs(int(diagonal[i, i])) for i in range(matrix.nrows())]
    return pascal.deep.rees.remove_small_primes(prod(invariants), D)


def main() -> None:
    D = 21
    h = pascal.deep.scan.ceil_two_thirds(D) + 1
    T = pascal.deep.scan.tau(D) - h
    labels, rational = pascal.deep.an.top_matrix(D, h, None)
    primitive, forced = pascal.deep.rees.primitive_matrix(rational, D, T)
    transformed = primitive * pascal.pascal_frame(labels)
    assert (h, T, primitive.nrows()) == (9, 123, 5)
    assert forced[-1] == 23

    prefix6 = pascal.select_columns(transformed, list(range(6)))
    prefix7 = pascal.select_columns(transformed, list(range(7)))
    assert localized_residual(prefix6, D) == 23
    assert localized_residual(prefix7, D) == 1

    mod6 = nmod_mat(
        [[int(prefix6[i, j]) % 23 for j in range(6)] for i in range(5)], 23
    )
    mod7 = nmod_mat(
        [[int(prefix7[i, j]) % 23 for j in range(7)] for i in range(5)], 23
    )
    assert mod6.rank() == 4
    assert mod7.rank() == 5
    relation = [14, 10, 13, 1, 0]
    for j in range(6):
        assert sum(relation[i] * int(mod6[i, j]) for i in range(5)) % 23 == 0
    seventh = sum(relation[i] * int(mod7[i, 6]) for i in range(5)) % 23
    assert seventh == 7
    # 14+10z+13z^2+z^3=(z-9)(z^2-z+1), and 9=T+1 mod 23.
    assert (T + 1) % 23 == 9
    print("PASS: D=21 prefix-6 residual ideal is exactly (23)")
    print("PASS: left relation (14,10,13,1,0) is broken by column 7 with value 7")


if __name__ == "__main__":
    main()
