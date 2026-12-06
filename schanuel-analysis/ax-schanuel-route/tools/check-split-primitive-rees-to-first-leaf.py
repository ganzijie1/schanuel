#!/usr/bin/env python3
"""Actual split primitive-normal versus first-leaf Rees audit (Note 1515)."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import lcm, prod
from pathlib import Path

from flint import fmpq_mat, fmpz_mat
import sympy as sp


EXACT_PATH = Path(__file__).with_name("exact-normal-symbol-fitting-gcd.py")
SPEC = spec_from_file_location("exact_normal_symbol_fitting", EXACT_PATH)
exact = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(exact)
scan = exact.scan


def clear_denominators(M: fmpq_mat) -> fmpz_mat:
    denominator = 1
    for value in M.entries():
        denominator = lcm(denominator, int(value.denominator))
    return fmpz_mat([
        [int(M[i, j].numerator) *
         (denominator // int(M[i, j].denominator))
         for j in range(M.ncols())]
        for i in range(M.nrows())
    ])


def forced_row_content(D: int, T: int, r: int) -> int:
    return prod(p for p in scan.primes_upto(T - 1) if p > D and p * r < T)


def primitive_matrix(M: fmpq_mat, D: int, T: int) -> tuple[fmpz_mat, list[int]]:
    Z = clear_denominators(M)
    forced = []
    for i in range(Z.nrows()):
        content = forced_row_content(D, T, i + 1)
        forced.append(content)
        assert all(int(Z[i, j]) % content == 0 for j in range(Z.ncols()))
        for j in range(Z.ncols()):
            Z[i, j] = int(Z[i, j]) // content
    return Z, forced


def smith_diagonal(M: fmpz_mat) -> list[int]:
    S = M.snf()
    return [abs(int(S[i, i])) for i in range(M.nrows())]


def remove_small_primes(value: int, D: int) -> int:
    for p in scan.primes_upto(D):
        while value % p == 0:
            value //= p
    return value


def first_shell_matrix(D: int, h: int) -> fmpq_mat:
    T = scan.tau(D) - h
    R = scan.packet_size(D, h)
    cols = scan.columns(D)
    monomials = [
        (q, v)
        for v, width in enumerate(scan.lengths(D))
        for q in range(width)
    ]
    B = fmpq_mat([
        [exact.falling(q, i) * k ** (q - i) * s**v if q >= i else 0
         for s, k, i in cols]
        for q, v in monomials
    ])
    U = fmpq_mat([
        [1 if i == r else 0 for s, k, i in cols]
        for r in range(1, R + 1)
    ])
    C = U * B.inv()
    boundary = [j for j, (q, v) in enumerate(monomials) if q + v == T]
    return fmpq_mat([[C[r, j] for j in boundary] for r in range(R)])


def check_bockstein_krylov() -> None:
    """Check (partial^r/p)| = r C(-Q)^(r-1)| mod p after Q^r vanishes."""
    c, q = sp.symbols("c q")
    for p in scan.primes_upto(31):
        for r in range(1, 11):
            numerator = sp.expand((p * c - q)**r - (-q)**r)
            quotient = sp.Poly(sp.expand(numerator / p), c, q)
            target = sp.Poly(r * c * (-q)**(r - 1), c, q)
            difference = quotient - target
            assert all(int(coefficient) % p == 0
                       for coefficient in difference.coeffs())
    # In the relevant range the coefficient r is invertible, and r! is a
    # unit over Z[1/D!], producing the divided-normal unit transition.
    for D in range(3, 50):
        R = D
        for p in scan.primes_upto(3 * D + 10):
            if p > D:
                assert all(r % p for r in range(1, R + 1))


def main() -> None:
    check_bockstein_krylov()
    expected_full = {
        4: ([5], [1]),
        5: ([7], [1]),
        6: ([77], [1]),
        7: ([143], [7]),
        8: ([46189, 1], [1, 102900]),
        9: ([1062347, 11], [1, 44100]),
        10: ([30808063, 143], [1, 6615]),
    }
    expected_shell = {
        4: ([7], 7),
        5: ([11], 11),
        6: ([91], 91),
        7: ([2261], 323),
        8: ([1, 52067400], 253),
        9: ([1, 83128500], 377),
        10: ([1, 6185025], 187),
    }

    assert scan.packet_size(3, scan.ceil_two_thirds(3)) == 0
    for D in range(4, 11):
        h = scan.ceil_two_thirds(D)
        T = scan.tau(D) - h

        full, forced = primitive_matrix(exact.reduced_matrix(D, h), D, T)
        full_smith = smith_diagonal(full)
        assert (forced, full_smith) == expected_full[D]
        assert remove_small_primes(prod(full_smith), D) == 1
        # Product of the first R-1 Smith factors is the (R-1)-minor ideal.
        assert prod(full_smith[:-1]) == 1

        shell, shell_forced = primitive_matrix(first_shell_matrix(D, h), D, T)
        assert shell_forced == forced
        shell_smith = smith_diagonal(shell)
        residual_index = remove_small_primes(prod(shell_smith), D)
        assert (shell_smith, residual_index) == expected_shell[D]
        print(D, T, forced, full_smith, shell_smith, residual_index)

    print("PASS: real primitive Rees unit; raw first-leaf indices are nonunit")


if __name__ == "__main__":
    main()
