"""Exact non-coordinate, non-principal relation prototype for CRC.

The prime is the monomial-curve kernel
  Z[X,Y,Z] -> Z[t], (X,Y,Z) |-> (t^3,t^4,t^5).
Its Hilbert--Burch resolution is checked on a finite weighted window.
"""

from itertools import product
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


WEIGHTS = (3, 4, 5)
CUTOFF = 18


def monomials(max_weight):
    if max_weight < 0:
        return []
    bounds = [max_weight // weight for weight in WEIGHTS]
    result = []
    for exponents in product(*(range(bound + 1) for bound in bounds)):
        weight = sum(a * w for a, w in zip(exponents, WEIGHTS))
        if weight <= max_weight:
            result.append(exponents)
    return sorted(result, key=lambda a: (sum(x * w for x, w in zip(a, WEIGHTS)), a))


def add_exp(left, right):
    return tuple(a + b for a, b in zip(left, right))


def polynomial_column(target_index, terms):
    column = sp.zeros(len(target_index), 1)
    for coefficient, exponents in terms:
        column[target_index[exponents], 0] += coefficient
    return column


def nonzero_smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i] != 0
    ]


def main():
    # f1=Y^2-XZ, f2=YZ-X^3, f3=Z^2-X^2Y, of weights 8,9,10.
    generators = [
        [(1, (0, 2, 0)), (-1, (1, 0, 1))],
        [(1, (0, 1, 1)), (-1, (3, 0, 0))],
        [(1, (0, 0, 2)), (-1, (2, 1, 0))],
    ]
    generator_degrees = (8, 9, 10)

    c0 = monomials(CUTOFF)
    c1 = [
        (index, multiplier)
        for index, degree in enumerate(generator_degrees)
        for multiplier in monomials(CUTOFF - degree)
    ]
    # Syzygies: (Z,-Y,X) of weight 13 and (X^2,-Z,Y) of weight 14.
    syzygies = [
        [[(1, (0, 0, 1))], [(-1, (0, 1, 0))], [(1, (1, 0, 0))]],
        [[(1, (2, 0, 0))], [(-1, (0, 0, 1))], [(1, (0, 1, 0))]],
    ]
    syzygy_degrees = (13, 14)
    c2 = [
        (index, multiplier)
        for index, degree in enumerate(syzygy_degrees)
        for multiplier in monomials(CUTOFF - degree)
    ]

    c0_index = {cell: i for i, cell in enumerate(c0)}
    c1_index = {cell: i for i, cell in enumerate(c1)}

    d1 = sp.zeros(len(c0), len(c1))
    for column, (generator_index, multiplier) in enumerate(c1):
        terms = [
            (coefficient, add_exp(multiplier, exponent))
            for coefficient, exponent in generators[generator_index]
        ]
        d1[:, column] = polynomial_column(c0_index, terms)

    d2 = sp.zeros(len(c1), len(c2))
    for column, (syzygy_index, multiplier) in enumerate(c2):
        for generator_index, coefficient_terms in enumerate(syzygies[syzygy_index]):
            for coefficient, exponent in coefficient_terms:
                row = c1_index[(generator_index, add_exp(multiplier, exponent))]
                d2[row, column] += coefficient

    assert d1 * d2 == sp.zeros(len(c0), len(c2))
    factors_d1 = nonzero_smith_factors(d1)
    factors_d2 = nonzero_smith_factors(d2)
    assert set(factors_d1) == {1}
    assert set(factors_d2) == {1}
    assert d2.rank() == len(c2)
    assert len(c1) - d1.rank() == d2.rank()

    # Normal form sends every source monomial to t^(3a+4b+5c).
    semigroup_weights = sorted({sum(a * w for a, w in zip(cell, WEIGHTS)) for cell in c0})
    normal_index = {weight: i for i, weight in enumerate(semigroup_weights)}
    rho = sp.zeros(len(semigroup_weights), len(c0))
    for column, exponents in enumerate(c0):
        weight = sum(a * w for a, w in zip(exponents, WEIGHTS))
        rho[normal_index[weight], column] = 1
    assert rho * d1 == sp.zeros(len(semigroup_weights), len(c1))
    assert len(c0) - d1.rank() == len(semigroup_weights)
    assert set(nonzero_smith_factors(d1)) == {1}

    # Evaluation at t=2 is a chain augmentation through the same rho.
    evaluation_normal = sp.Matrix([[2**weight for weight in semigroup_weights]])
    evaluation_ambient = evaluation_normal * rho
    assert evaluation_ambient * d1 == sp.zeros(1, len(c1))

    # CRC source columns 2,3,X,Y,Z in the saturated normal-form target.
    phi = sp.zeros(len(semigroup_weights), 5)
    phi[normal_index[0], 0] = 2
    phi[normal_index[0], 1] = 3
    phi[normal_index[3], 2] = 1
    phi[normal_index[4], 3] = 1
    phi[normal_index[5], 4] = 1
    constant_row = phi[normal_index[0], :]
    nonconstant_rows = phi.copy()
    nonconstant_rows.row_del(normal_index[0])
    quotient_rank = phi.rank() - nonconstant_rows.rank()
    certificate_generator = gcd(2, 3)
    certificate = sp.Matrix([-1, 1, 0, 0, 0])
    assert quotient_rank == 1
    assert phi * certificate == sp.eye(len(semigroup_weights), 1)[:, 0]
    assert certificate_generator == 1
    assert (evaluation_normal * phi) * certificate == sp.Matrix([1])

    # Bockstein depth toy: each graded quotient is killed by q=2, while the
    # full cyclic extension Z/8 needs q^3.  This is independent of the prime
    # prototype and checks the exponent lemma, not an extra relation theorem.
    q = 2
    length = 3
    modulus = q**length
    assert all((q * (q ** (length - i - 1))) % (q ** (length - i)) == 0 for i in range(length))
    assert q % modulus != 0 and q**2 % modulus != 0 and q**length % modulus == 0

    print(
        {
            "prime": "ker Z[X,Y,Z] -> Z[t], (X,Y,Z)=(t^3,t^4,t^5)",
            "nonprincipal_generators": 3,
            "schreyer_syzygies": 2,
            "weighted_cutoff": CUTOFF,
            "chain_ranks_C2_C1_C0_H0": [len(c2), len(c1), len(c0), len(semigroup_weights)],
            "differential_ranks_d2_d1": [d2.rank(), d1.rank()],
            "all_nonzero_smith_factors": [1],
            "higher_homology_zero_over_Z": True,
            "H0_saturated": True,
            "evaluation_at_t_2_descends": True,
            "crc_quotient_rank": quotient_rank,
            "crc_positive_generator": certificate_generator,
            "bockstein_example": {"D_p": q, "L_p": length, "exponent": modulus},
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
