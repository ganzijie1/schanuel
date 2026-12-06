#!/usr/bin/env python3
"""Exact layerwise Sylvester/Fitting obstruction for Note 1551."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from functools import cache
from math import gcd, prod
from pathlib import Path

from flint import fmpz_mat, nmod_mat
import sympy as sp


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


full = load("full_newton", "check-full-newton-difference-normal-form.py")


def remove_small_primes(n: int, D: int) -> int:
    n = abs(int(n))
    for p in sp.primerange(2, D + 1):
        while n % p == 0:
            n //= p
    return n


@cache
def primitive_high_matrix(D: int, r: int):
    source, target, matrix, _ = full.newton_high_matrix(D, r)
    contents = []
    columns = []
    for j in range(matrix.cols):
        content = 0
        for i in range(matrix.rows):
            content = gcd(content, abs(int(matrix[i, j])))
        content = max(content, 1)
        contents.append(content)
        columns.append([int(matrix[i, j]) // content for i in range(matrix.rows)])
    primitive = fmpz_mat([
        [columns[j][i] for j in range(matrix.cols)] for i in range(matrix.rows)
    ])
    return source, target, primitive, contents


def smith_data(matrix: fmpz_mat):
    rank = matrix.rank()
    smith = matrix.snf()
    invariants = [abs(int(smith[i, i])) for i in range(rank)]
    return rank, invariants, prod(invariants)


def border_resultant(D: int, s: int, t: int) -> int:
    exponent = (t - s) * (D - t + 1)
    return prod(
        (j - i) ** exponent
        for i in range(s + 1)
        for j in range(s + 1, t + 1)
    )


def vertical_sylvester_audit() -> None:
    # Every untruncated fibre-overlap Sylvester determinant is D-smooth.
    for D in range(1, 26):
        for s in range(D):
            for t in range(s + 1, D + 1):
                assert remove_small_primes(border_resultant(D, s, t), D) == 1


def first_obstruction_audit() -> None:
    # D=2,3 have no residual large prime after maximal column saturation.
    for D in (2, 3):
        _, _, matrix, _ = primitive_high_matrix(D, 1)
        rank, _, divisor = smith_data(matrix)
        assert rank == matrix.nrows()
        assert remove_small_primes(divisor, D) == 1

    source, target, matrix, contents = primitive_high_matrix(4, 1)
    rank, invariants, divisor = smith_data(matrix)
    assert matrix.nrows() == 17 and matrix.ncols() == 20 and rank == 17
    assert invariants == [
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 6, 36, 72, 28512
    ]
    assert sp.factorint(28512) == {2: 5, 3: 4, 11: 1}
    assert remove_small_primes(divisor, 4) == 11
    assert contents == [5, 1, 7, 2, 2, 5, 1, 7, 1, 1,
                        1, 1, 1, 1, 1, 1, 4, 4, 4, 4]
    assert all(content % 11 for content in contents)

    reduced = nmod_mat([
        [int(matrix[i, j]) % 11 for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ], 11)
    assert reduced.rank() == 16
    kernel, nullity = reduced.transpose().nullspace()
    relation = [int(kernel[i, 0]) for i in range(matrix.nrows())]
    assert nullity == 1
    assert relation == [4, 10, 5, 1] + [0] * 13
    assert target[:4] == [(2, 0), (3, 0), (4, 0), (5, 0)]

    Z = sp.symbols("Z")
    resonance = 4 + 10 * Z + 5 * Z**2 + Z**3
    assert all(int(resonance.subs(Z, z)) % 11 for z in range(11))


def higher_layer_audit() -> None:
    # The first layer loses characteristic-zero rank at D=8.  Thus no
    # layerwise resultant can be a unit there, even before arithmetic issues.
    _, _, first, _ = primitive_high_matrix(8, 1)
    assert first.nrows() == 29 and first.ncols() == 28 and first.rank() == 27

    # The second layer is square and nonsingular, but its primitive
    # determinant has genuinely new large factors.  These survive division
    # by every individual column content.
    _, _, second, contents = primitive_high_matrix(8, 2)
    rank, _, divisor = smith_data(second)
    expected_large = int(
        "693513718107809597773658998248458759353953554501250396660691621761444127584494946816341076071276633272694843840054131686046145463296343869272439428042071588251248305758842541449"
    )
    assert second.nrows() == second.ncols() == rank == 28
    assert remove_small_primes(divisor, 8) == expected_large
    assert expected_large % 11 == expected_large % 13 == 0
    # Some raw columns do have 11- or 13-content, but (by construction)
    # every such content has already been divided out of `second`.
    assert any(content % 11 == 0 for content in contents)
    assert any(content % 13 == 0 for content in contents)


def finite_profile_audit() -> None:
    expected = {
        2: 1,
        3: 1,
        4: 11,
        5: 1,
        6: 1,
        7: 11,
    }
    for D, wanted in expected.items():
        _, _, matrix, _ = primitive_high_matrix(D, 1)
        rank, _, divisor = smith_data(matrix)
        assert rank == matrix.nrows()
        assert remove_small_primes(divisor, D) == wanted


def main() -> None:
    vertical_sylvester_audit()
    first_obstruction_audit()
    finite_profile_audit()
    higher_layer_audit()
    print("PASS: all untruncated Newton-overlap Sylvester resultants are D-smooth")
    print("PASS: D=4,p=11 is the first primitive high-window subresultant obstruction")
    print("PASS: the residual 11 is absent from every forced column content")
    print("PASS: D=8 has both a first-layer rank defect and a large-prime second-layer determinant")


if __name__ == "__main__":
    main()
