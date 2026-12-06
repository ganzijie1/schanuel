#!/usr/bin/env python3
"""Checks the specialization boundary and exact Psi_D values for Note 1446."""

from math import comb, factorial

from sympy.polys.matrices import DomainMatrix


MODULUS = 1_000_003


def pairs_and_degrees(D):
    L = D + 1
    pairs = sorted(((i, j) for i in range(D + 1)
                    for j in range(D + 1 - i)),
                   key=lambda pair: pair[0] * L + pair[1])
    return pairs, [i * L + j for i, j in pairs]


def partition(D):
    answer = []
    for k in range(D, 1, -1):
        answer.extend([comb(k, 2)] * (D - k + 1))
    N = comb(D + 2, 2)
    return answer + [0] * (N - len(answer))


def variables(D):
    return [q for q in range(D + 1) for _ in range(D - q + 1)]


def falling_derivative(k, p, q):
    """F_{k,p}(q), using F_{k,p}=(q-k+1)F_{k-1,p}+pF_{k-1,p-1}."""
    previous = [1] + [0] * p
    for degree in range(1, k + 1):
        current = [0] * (p + 1)
        shift = q - degree + 1
        for order in range(p + 1):
            current[order] = shift * previous[order]
            if order:
                current[order] += order * previous[order - 1]
        previous = current
    return previous[p]


def integer_matrix(D):
    pairs, degrees = pairs_and_degrees(D)
    return [[falling_derivative(k, p, q) for p, q in pairs]
            for k in degrees]


def vandermonde_factor(D):
    value = 1
    for q in range(D + 1):
        for p in range(D - q + 1):
            value *= factorial(p)
    for q in range(D + 1):
        for r in range(q + 1, D + 1):
            value *= (r - q) ** ((D - q + 1) * (D - r + 1))
    return value


def psi(D):
    matrix = integer_matrix(D)
    N = len(matrix)
    determinant = int(DomainMatrix.from_list_sympy(N, N, matrix).det())
    V = vandermonde_factor(D)
    assert determinant % V == 0
    return abs(determinant) // V


def conjugate(lam):
    width = lam[0] if lam else 0
    return [sum(part >= column for part in lam) for column in range(1, width + 1)]


def standard_products(lam, N):
    lam = [part for part in lam if part]
    transpose = conjugate(lam)
    hook = 1
    content_numerator = 1
    for i, length in enumerate(lam, start=1):
        for j in range(1, length + 1):
            hook *= length - j + transpose[j - 1] - i + 1
            content_numerator *= N + j - i
    assert content_numerator % hook == 0
    return hook, content_numerator // hook, content_numerator


def canonical_node_indices(rho, N):
    """Indices of a_r in a_rho, with a_r=r-1."""
    return [rho[i] + N - i for i in range(N)]


def main():
    rows = []
    expected_small = {
        1: 1,
        2: 11,
        3: 2030316,
        4: 3133816074126304918272,
    }
    for D in range(1, 9):
        N = comb(D + 2, 2)
        lam = partition(D)
        X = variables(D)
        assert len(lam) == len(X) == N
        assert sum(lam) == comb(D + 2, 4)
        assert X == sorted(X)

        # Every canonical vanishing node tuple is strictly decreasing when
        # a_r=r-1.  X_D has repetitions, so no permutation of X_D is a_rho.
        indices = canonical_node_indices(lam, N)
        assert all(indices[i] > indices[i + 1] for i in range(N - 1))
        if D >= 1:
            assert len(set(X)) < N

        value = psi(D)
        if D in expected_small:
            assert value == expected_small[D]
        hook, ordinary_dimension, content_numerator = standard_products(lam, N)
        if D >= 2:
            assert value not in (hook, ordinary_dimension, content_numerator)

        # If z_i were a shifted partition evaluation, after some ordering
        # y_i=z_i-(N-i) would be weakly decreasing.  This forces z_i to be
        # strictly decreasing, impossible for the repeated X_D.
        descending = sorted(X, reverse=True)
        shifted = [z - (N - i - 1) for i, z in enumerate(descending)]
        assert any(shifted[i] < shifted[i + 1] for i in range(N - 1))

        rows.append((D, len(str(value)), value % MODULUS,
                     hook % MODULUS, ordinary_dimension % MODULUS,
                     content_numerator % MODULUS))

    expected_rows = [
        (1, 1, 1, 1, 1, 1),
        (2, 2, 11, 1, 6, 6),
        (3, 7, 30310, 20, 4752, 95040),
        (4, 22, 799414, 382504, 279070, 71045),
        (5, 56, 343912, 637073, 357036, 313257),
        (6, 119, 60039, 69667, 841229, 724928),
        (7, 227, 984773, 318140, 270032, 722759),
        (8, 398, 411940, 252566, 396582, 828926),
    ]
    assert rows == expected_rows, rows

    print("PASS: factorial-Schur specialization boundary through D=8")
    print("  columns: D, digits(Psi), Psi, hook, s_lambda(1^N), content numerator mod", MODULUS)
    for row in rows:
        print(" ", row)


if __name__ == "__main__":
    main()
