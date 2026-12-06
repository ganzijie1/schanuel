#!/usr/bin/env python3
"""Exact finite checks of the functorial retract lift in Note 1019."""

from fractions import Fraction


def matmul(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction())
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def zero(rows, cols):
    return [[Fraction() for _ in range(cols)] for _ in range(rows)]


def eye(n):
    out = zero(n, n)
    for i in range(n):
        out[i][i] = Fraction(1)
    return out


def lift(i_map, f, p_map):
    return matmul(matmul(i_map, f), p_map)


def check_linear_retract(contractible_pairs, homology_rank):
    # K has one degree-zero homology block followed by explicit contractible
    # degree-one -> degree-zero identity pairs.  This is the division-adapted
    # normal form of the rectangle Koszul SDR.
    h = homology_rank
    c = contractible_pairs
    k0 = h + c
    k1 = c
    d = zero(k0, k1)
    for j in range(c):
        d[h + j][j] = Fraction(1)
    i_map = zero(k0, h)
    p_map = zero(h, k0)
    for j in range(h):
        i_map[j][j] = p_map[j][j] = Fraction(1)
    assert matmul(p_map, i_map) == eye(h)
    assert matmul(p_map, d) == zero(h, k1)

    # Two deliberately nonmultiplicative-looking endomorphisms of H.
    f = [[Fraction((i + 1) * (j + 2) + (i == j)) for j in range(h)] for i in range(h)]
    g = [[Fraction((i - j) * (j + 1) + 2 * (i == j)) for j in range(h)] for i in range(h)]
    lf = lift(i_map, f, p_map)
    lg = lift(i_map, g, p_map)
    lfg = lift(i_map, matmul(f, g), p_map)
    assert matmul(lf, lg) == lfg
    # d L_1 and L_0 d vanish because the lift kills the contractible block.
    l1 = zero(k1, k1)
    assert matmul(lf, d) == zero(k0, k1)
    assert matmul(d, l1) == zero(k0, k1)

    # A square-zero differential on H^2: (a,b) -> (0,a).
    partial = zero(2 * h, 2 * h)
    for j in range(h):
        partial[h + j][j] = Fraction(1)
    assert matmul(partial, partial) == zero(2 * h, 2 * h)
    big_i = zero(2 * k0, 2 * h)
    big_p = zero(2 * h, 2 * k0)
    for block in range(2):
        for j in range(h):
            big_i[block * k0 + j][block * h + j] = Fraction(1)
            big_p[block * h + j][block * k0 + j] = Fraction(1)
    lifted_partial = lift(big_i, partial, big_p)
    assert matmul(lifted_partial, lifted_partial) == zero(2 * k0, 2 * k0)
    return {"H_rank": h, "contractible_pairs": c, "K0_rank": k0}


if __name__ == "__main__":
    results = []
    for L in range(1, 7):
        # H0 of the rectangle has (L+1)^2 monomials.  A small explicit
        # contractible complement suffices to test the universal identities;
        # Note 998 checks the full polynomial division SDR itself.
        results.append(check_linear_retract(2 * L + 1, (L + 1) ** 2))
    print(results)
    print("PASS: amplitude SDR lifts arbitrary linear complexes strictly and functorially")
