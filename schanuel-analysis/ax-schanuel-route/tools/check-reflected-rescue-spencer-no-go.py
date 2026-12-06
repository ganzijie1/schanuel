#!/usr/bin/env python3
"""Check Note 1521's chain identity and adjacent-Rees no-go."""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt


def primes_through(bound: int) -> list[int]:
    return [n for n in range(3, bound + 1, 2)
            if all(n % q for q in range(2, isqrt(n) + 1))]


def add(a: list[int], b: list[int], p: int) -> list[int]:
    return [(x + y) % p for x, y in zip(a, b)]


def sub(a: list[int], b: list[int], p: int) -> list[int]:
    return [(x - y) % p for x, y in zip(a, b)]


def scale(a: list[int], scalar: int, p: int) -> list[int]:
    return [(scalar * x) % p for x in a]


def mul(a: list[int], b: list[int], p: int) -> list[int]:
    m = len(a)
    out = [0] * m
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < m:
                out[i + j] = (out[i + j] + x * y) % p
    return out


def qshift(a: list[int], power: int, p: int) -> list[int]:
    m = len(a)
    out = [0] * m
    sign = -1 if power % 2 else 1
    for i, x in enumerate(a):
        if i + power < m:
            out[i + power] = sign * x % p
    return out


def valuation(a: list[int]) -> int:
    for i, x in enumerate(a):
        if x:
            return i
    return len(a)


def local_log(k: int, m: int, p: int, reflected: bool = False) -> list[int]:
    out = [0] * m
    if k % p == 0:
        return out
    for j in range(1, m):
        coefficient = pow(j, -1, p) * pow(k, 1 - j, p)
        if (j - 1) % 2:
            coefficient = -coefficient
        if reflected and j % 2:
            coefficient = -coefficient
        out[j] = coefficient % p
    return out


def mat_add(a, b, p):
    return [[add(a[i][j], b[i][j], p) for j in range(len(a[0]))]
            for i in range(len(a))]


def mat_mul(a, b, p):
    rows, inner, cols = len(a), len(b), len(b[0])
    assert len(a[0]) == inner
    zero = [0] * len(a[0][0])
    out = [[zero[:] for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            for q in range(inner):
                out[i][j] = add(out[i][j], mul(a[i][q], b[q][j], p), p)
    return out


def identity(size: int, scalar: list[int]) -> list[list[list[int]]]:
    zero = [0] * len(scalar)
    return [[scalar[:] if i == j else zero[:] for j in range(size)]
            for i in range(size)]


def check_cartan(p: int, s: int, k: int, m: int) -> None:
    one = [1] + [0] * (m - 1)
    minus_one = [(-1) % p] + [0] * (m - 1)
    x = [k % p, 1] + [0] * (m - 2)
    y = [(s - k) % p, (-1) % p] + [0] * (m - 2)
    d0 = [[y], [x]]
    d1 = [[scale(x, -1, p), y]]
    c1 = [[one, one]]
    c2 = [[minus_one], [one]]
    scalar_s = [s % p] + [0] * (m - 1)
    assert mat_mul(c1, d0, p) == identity(1, scalar_s)
    assert mat_add(mat_mul(d0, c1, p), mat_mul(c2, d1, p), p) == identity(2, scalar_s)
    assert mat_mul(d1, c2, p) == identity(1, scalar_s)


def audit(through_d: int, prime_bound: int) -> None:
    cases = 0
    for d in range(2, through_d + 1):
        for p in primes_through(prime_bound):
            if p <= d:
                continue
            for s in range(1, d + 1):
                m = d - s + 1
                if m < 2:
                    continue
                for k in range(s + 1):
                    check_cartan(p, s, k, m)
                    direct = local_log(k, m, p)
                    reflected = local_log(s - k, m, p, reflected=True)
                    lminus = sub(direct, reflected, p)
                    lplus = add(direct, reflected, p)
                    assert valuation(lminus) == 1
                    if 0 < k < s:
                        assert valuation(lplus) >= 2
                    else:
                        assert valuation(lplus) == 1
                    for r in range(1, m):
                        f = qshift(lminus, r - 1, p)
                        g = qshift(lplus, r, p)
                        if f:
                            assert valuation(f) == r
                            assert valuation(g) >= min(m, r + 1)
                            assert valuation(sub(f, g, p)) == r
                        # The endpoint after Q^r is the lower coefficient,
                        # never the unshifted top coefficient.
                        expected = 0
                        source_degree = m - 1 - r
                        if source_degree >= 0:
                            expected = ((-1 if r % 2 else 1)
                                        * lplus[source_degree]) % p
                        assert g[m - 1] == expected
                    cases += 1

    # Admissible counterexample: D=8, T=20, p=11, s=6, k=3, m=3.
    p, m, s, k = 11, 3, 6, 3
    direct = local_log(k, m, p)
    reflected = local_log(s - k, m, p, reflected=True)
    lminus = sub(direct, reflected, p)
    lplus = add(direct, reflected, p)
    f = lminus
    g = qshift(lplus, 1, p)
    assert lminus == [0, 2, 0]
    assert lplus[2] == (-pow(3, -1, p)) % p
    assert f != [0] * m and g == [0] * m
    assert 8 < 11 < 20
    print(f"PASS: Spencer same-level homotopy and adjacent-Rees no-go ({cases} blocks)")


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=16)
    parser.add_argument("--prime-bound", type=int, default=43)
    args = parser.parse_args()
    audit(args.through_D, args.prime_bound)


if __name__ == "__main__":
    main()
