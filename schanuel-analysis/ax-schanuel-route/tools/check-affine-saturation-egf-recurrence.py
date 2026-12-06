#!/usr/bin/env python3
"""Exact EGF and affine-saturation checks for Note 1826."""

from math import comb, factorial, gcd

from sympy import Matrix, ilcm


EXACT = {
    0: 1,
    1: 1,
    2: 423911,
    3: 195160300966438410006737928984812683,
    4: int(
        "236512013638733369874283084167870522199107140737263103367501"
        "591485786649618098931005245456992959681200649813656384"
    ),
}


def egf_product(a, b):
    nmax = len(a)
    return [
        sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1))
        for n in range(nmax)
    ]


def jet_matrix(d):
    nmax = (d + 1) ** 2
    one = [1] + [0] * (nmax - 1)
    u = [0] + [2**n for n in range(1, nmax)]
    v = [0] + [factorial(n - 1) for n in range(1, nmax)]
    p = [1] + [-2**n for n in range(1, nmax)]
    upowers, vpowers = [one], [one]
    for _ in range(d):
        upowers.append(egf_product(upowers[-1], u))
        vpowers.append(egf_product(vpowers[-1], v))
    cols = [
        egf_product(p, egf_product(upowers[i], vpowers[j]))
        for i in range(d + 1)
        for j in range(d + 1)
    ]
    return Matrix(nmax, nmax, lambda row, col: cols[col][row])


def saturation_index(matrix):
    b = Matrix([1] + [0] * (matrix.rows - 1))
    solution = matrix.inv() * b
    result = 1
    for entry in solution:
        result = int(ilcm(result, entry.q))
    return result


def rank_mod(matrix, prime):
    a = [[int(x) % prime for x in row] for row in matrix.tolist()]
    rows, cols, rank = len(a), len(a[0]), 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(x * inv) % prime for x in a[rank]]
        for i in range(rank + 1, rows):
            if a[i][col]:
                factor = a[i][col]
                a[i] = [
                    (x - factor * y) % prime
                    for x, y in zip(a[i], a[rank])
                ]
        rank += 1
    return rank


def augmented(matrix):
    return matrix.row_join(Matrix([1] + [0] * (matrix.rows - 1)))


def main():
    computed = {}
    for d in range(7):
        computed[d] = saturation_index(jet_matrix(d))

    for d, wanted in EXACT.items():
        assert computed[d] == wanted

    assert len(str(computed[5])) == 288
    assert computed[5] % (3 * 5) == 0
    assert len(str(computed[6])) == 628
    assert computed[6] % (2**8 * 3**2 * 5 * 467 * 2531) == 0

    c4 = computed[4]
    assert c4 % (2**6 * 3 * 137 * 193362821) == 0

    m4 = jet_matrix(4)
    assert (rank_mod(m4, 137), rank_mod(augmented(m4), 137)) == (24, 25)
    assert (rank_mod(m4, 2), rank_mod(augmented(m4), 2)) == (2, 2)

    # No simple divisibility chain should be inferred from the data.
    assert gcd(computed[2], computed[3]) == 1

    print("Note 1826 affine saturation audit: PASS")
    print("exact EGF recurrence and c_d through d=4 verified")
    print("digit counts 288 and 628 verified for d=5,6")
    print("mod-137 rank jump certifies 137 | c_4")
    print("mod-2 ranks agree although 2^6 | c_4")


if __name__ == "__main__":
    main()
