#!/usr/bin/env python3
"""Exact matrix checks for Note 1524's one-layer Spencer boundary map."""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt

import sympy as sp


def primes_through(bound: int) -> list[int]:
    return [n for n in range(3, bound + 1, 2)
            if all(n % q for q in range(2, isqrt(n) + 1))]


def mod_matrix(matrix: sp.Matrix, p: int) -> sp.Matrix:
    return matrix.applyfunc(lambda value: int(value) % p)


def mul_matrix(constant: int, linear: int, length: int, p: int) -> sp.Matrix:
    """Multiplication by constant + linear*N on F_p[N]/N^length."""
    matrix = sp.zeros(length)
    for degree in range(length):
        matrix[degree, degree] = constant % p
        if degree + 1 < length:
            matrix[degree + 1, degree] = linear % p
    return matrix


def reflection(length: int, p: int) -> sp.Matrix:
    return sp.diag(*[(1 if degree % 2 == 0 else -1) % p
                     for degree in range(length)])


def block_diag(left: sp.Matrix, right: sp.Matrix) -> sp.Matrix:
    return sp.diag(left, right)


def data(p: int, s: int, k: int, m: int):
    source = m + 1
    x_plus = mul_matrix(k, 1, source, p)
    y_plus = mul_matrix(s - k, -1, source, p)
    x = mul_matrix(k, 1, m, p)
    y = mul_matrix(s - k, -1, m, p)

    d0_plus = y_plus.col_join(x_plus)
    d1_plus = (-x_plus).row_join(y_plus)
    d0 = y.col_join(x)
    d1 = (-x).row_join(y)

    # B(N^j)=N^(j-1), B(1)=0.
    b = sp.zeros(m, source)
    for degree in range(1, source):
        b[degree - 1, degree] = 1
    epsilon = sp.zeros(m, source)
    epsilon[0, 0] = 1
    e_over_s = mod_matrix(pow(s, -1, p) * epsilon, p)
    t1 = (b + e_over_s).row_join(e_over_s)
    t1 = t1.col_join((-e_over_s).row_join(b - e_over_s))

    q_plus = mul_matrix(0, -1, source, p)
    pi = sp.zeros(m, source)
    for degree in range(m):
        pi[degree, degree] = 1

    return {
        "x_plus": x_plus, "y_plus": y_plus, "x": x, "y": y,
        "d0_plus": d0_plus, "d1_plus": d1_plus,
        "d0": d0, "d1": d1,
        "b": b, "epsilon": epsilon, "t1": t1,
        "q_plus": q_plus, "pi": pi,
    }


def check_case(p: int, s: int, k: int, m: int) -> None:
    z = data(p, s, k, m)
    b, epsilon = z["b"], z["epsilon"]

    # Exact commutators BX-XB=epsilon and BY-YB=-epsilon.
    assert mod_matrix(b * z["x_plus"] - z["x"] * b, p) == epsilon
    assert mod_matrix(b * z["y_plus"] - z["y"] * b, p) == mod_matrix(-epsilon, p)

    # Chain identities.
    assert mod_matrix(z["t1"] * z["d0_plus"], p) == mod_matrix(z["d0"] * b, p)
    assert mod_matrix(b * z["d1_plus"], p) == mod_matrix(z["d1"] * z["t1"], p)

    # T Q = -pi in all degrees.  In degree one the augmentation
    # correction vanishes after multiplication by Q.
    assert mod_matrix(b * z["q_plus"], p) == mod_matrix(-z["pi"], p)
    assert mod_matrix(
        z["t1"] * block_diag(z["q_plus"], z["q_plus"]), p
    ) == mod_matrix(-block_diag(z["pi"], z["pi"]), p)

    # Strict gr^q shift N^q -> N^(q-1), q>=1.
    for degree in range(1, m + 1):
        column = b[:, degree]
        assert column[degree - 1] == 1
        assert sum(int(value) != 0 for value in column) == 1

    # Reflection pairs k with s-k.  Degree one swaps Koszul generators;
    # degree two also gets the exterior sign.
    source_r = reflection(m + 1, p)
    target_r = reflection(m, p)
    source_r1 = sp.zeros(2 * (m + 1))
    source_r1[:m + 1, m + 1:] = source_r
    source_r1[m + 1:, :m + 1] = source_r
    target_r1 = sp.zeros(2 * m)
    target_r1[:m, m:] = target_r
    target_r1[m:, :m] = target_r
    assert mod_matrix(target_r * b, p) == mod_matrix(-b * source_r, p)
    assert mod_matrix(target_r1 * z["t1"], p) == mod_matrix(-z["t1"] * source_r1, p)
    assert mod_matrix((-target_r) * b, p) == mod_matrix(-b * (-source_r), p)

    # An even unit lowering map is impossible already on N:
    # R U(N)=u but U R(N)=-u in odd characteristic.
    assert 1 % p != (-1) % p


def audit(through_d: int, prime_bound: int) -> None:
    cases = 0
    for d in range(2, through_d + 1):
        for p in primes_through(prime_bound):
            if p <= d:
                continue
            for s in range(1, d + 1):
                m = d - s + 1
                for k in range(s + 1):
                    check_case(p, s, k, m)
                    cases += 1
    print(f"PASS: one-layer Spencer boundary and reflection-odd no-go ({cases} blocks)")


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=10)
    parser.add_argument("--prime-bound", type=int, default=29)
    args = parser.parse_args()
    audit(args.through_D, args.prime_bound)


if __name__ == "__main__":
    main()
