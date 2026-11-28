"""Exact arithmetic cost of vanishing jets of P(z, exp(z)) at z=0.

Columns are monomials Z^i W^j.  Row k is the integral functional

    P -> (D^k P)(0, 1),  D = d/dZ + W d/dW.

For a full-row-rank integer matrix A, the Euclidean covolume of ker(A)
inside its real span is sqrt(det(A A^t)) divided by the gcd of the maximal
minors.  The latter is the product of the nonzero Smith factors.
"""

from math import factorial, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def falling(k, i):
    if i > k:
        return 0
    return factorial(k) // factorial(k - i)


def origin_jet_matrix(max_z_degree, max_w_degree, jet_count):
    columns = [
        (i, j)
        for j in range(max_w_degree + 1)
        for i in range(max_z_degree + 1)
    ]
    return sp.Matrix(
        [
            [falling(k, i) * j ** (k - i) if k >= i else 0 for i, j in columns]
            for k in range(jet_count)
        ]
    )


def smith_product(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    factors = [
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.shape))
        if diagonal[i, i]
    ]
    product = 1
    for factor in factors:
        product *= factor
    return factors, product


def exact_diagnostic(max_z_degree, max_w_degree, jet_count):
    matrix = origin_jet_matrix(max_z_degree, max_w_degree, jet_count)
    rank = matrix.rank()
    if rank != jet_count:
        raise ValueError(f"row rank {rank} is smaller than {jet_count}")
    factors, maximal_minor_gcd = smith_product(matrix)
    gram_det = int((matrix * matrix.T).det())
    log_kernel_covolume = 0.5 * log(gram_det) - log(maximal_minor_gcd)
    return {
        "A": max_z_degree,
        "B": max_w_degree,
        "T": jet_count,
        "R": matrix.cols,
        "smith": factors,
        "log_gram_half": 0.5 * log(gram_det),
        "log_delta": log(maximal_minor_gcd),
        "log_kernel_covolume": log_kernel_covolume,
        "per_jet": log_kernel_covolume / jet_count,
    }


def print_table(cases):
    print(" A  B   T   R   .5logdetGram    logDelta    logCovol   perJet")
    for case in cases:
        result = exact_diagnostic(*case)
        print(
            f"{result['A']:2d} {result['B']:2d} {result['T']:3d} {result['R']:3d} "
            f"{result['log_gram_half']:14.6f} {result['log_delta']:11.6f} "
            f"{result['log_kernel_covolume']:11.6f} {result['per_jet']:9.6f}"
        )
        print("   smith:", result["smith"])


if __name__ == "__main__":
    print_table(
        [
            (2, 2, 3),
            (2, 2, 6),
            (2, 2, 8),
            (3, 2, 4),
            (3, 2, 8),
            (3, 2, 11),
            (3, 3, 4),
            (3, 3, 8),
            (3, 3, 12),
            (4, 3, 8),
            (4, 3, 12),
            (4, 3, 16),
        ]
    )
