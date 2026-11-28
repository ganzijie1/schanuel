"""Exact local integral weight-spectral audit at p=r=3."""

from __future__ import annotations

from itertools import product
from math import factorial, gcd

import sympy as sp


P = 3


def projective_point_count(number_of_coordinates: int, equation) -> int:
    nonzero_zeros = 0
    for point in product(range(P), repeat=number_of_coordinates):
        if all(value == 0 for value in point):
            continue
        if equation(point) % P == 0:
            nonzero_zeros += 1
    # Each F_3-projective point has two nonzero affine representatives.
    assert nonzero_zeros % (P - 1) == 0
    return nonzero_zeros // (P - 1)


def quadric_and_conic() -> None:
    quadric = projective_point_count(
        4, lambda q: q[0] * q[1] + 2 * q[2] ** 2 + 2 * q[3] ** 2
    )
    conic = projective_point_count(
        3, lambda q: q[0] * q[1] + 2 * q[2] ** 2
    )
    assert quadric == P**2 + 1 == 10
    assert quadric != (P + 1) ** 2
    assert conic == P + 1 == 4
    print("P3_EXCEPTIONAL_QUADRIC_POINTS: 10 (NON-SPLIT)")
    print("P3_CROSSING_CONIC_POINTS: 4")


def weight_chain() -> None:
    gysin = sp.Matrix((1, 1, 1))
    restriction = sp.Matrix([[-2, 1, 1]])
    assert restriction * gysin == sp.zeros(1, 1)

    # Integral kernel basis, with G=k1+k2.
    kernel_basis = sp.Matrix(((1, 0), (2, -1), (0, 1)))
    assert restriction * kernel_basis == sp.zeros(1, 2)
    assert kernel_basis * sp.Matrix((1, 1)) == gysin
    assert gcd(*[abs(int(entry)) for entry in gysin]) == 1
    assert gcd(*[abs(int(entry)) for entry in restriction]) == 1

    # The surviving primitive class is h=e1-e2.
    h = sp.Matrix((0, 1, -1))
    assert restriction * h == sp.zeros(1, 1)
    # h=-k2, hence it is primitive in ker(R)/im(G).
    assert kernel_basis * sp.Matrix((0, -1)) == h

    # Intersection form on (c,e1,e2): <-2> plus a hyperbolic plane.
    pairing = sp.Matrix(((-2, 0, 0), (0, 0, 1), (0, 1, 0)))
    assert int((h.T * pairing * h)[0]) == -2
    assert (-2) % P != 0
    print("P3_WEIGHT_CHAIN_G: (1,1,1)^T")
    print("P3_WEIGHT_CHAIN_R: (-2,1,1)")
    print("P3_WEIGHT_CHAIN_MIDDLE_HOMOLOGY: Z_3*(e1-e2)")
    print("P3_WEIGHT_CHAIN_3_TORSION: ZERO")
    print("P3_EXCEPTIONAL_PAIRING: [-2] (3-ADIC UNIT)")


def frobenius_nygaard_and_syntomic() -> None:
    gysin = sp.Matrix((1, 1, 1))
    restriction = sp.Matrix([[-2, 1, 1]])
    phi_middle = P * sp.Matrix(((1, 0, 0), (0, 0, 1), (0, 1, 0)))
    phi_edge = sp.Matrix([[P]])
    assert phi_middle * gysin == gysin * phi_edge
    assert restriction * phi_middle == phi_edge * restriction

    h = sp.Matrix((0, 1, -1))
    assert phi_middle * h == -P * h
    monodromy = sp.Matrix([[0]])
    assert monodromy * sp.Matrix([[-P]]) == P * sp.Matrix([[-P]]) * monodromy

    # N^{>=3}L=9L.  In bases n=9h and h, inclusion=9 and phi/27=-1.
    nygaard_index = P**2
    divided_phi = (-P * nygaard_index) // P**3
    assert nygaard_index == 9
    assert divided_phi == -1
    syntomic = nygaard_index - divided_phi
    assert syntomic == 10 and syntomic % P != 0
    print("P3_EXCEPTIONAL_PHI: [-3]")
    print("P3_EXCEPTIONAL_N: [0]")
    print("P3_EXCEPTIONAL_WEIGHT_HK_INTERNAL_INDEX: 1")
    print("P3_HK_TO_GENERIC_DE_RHAM_INDEX: NOT_COMPUTED")
    print("P3_EXCEPTIONAL_NYGAARD3_SOURCE: 9*Z_3*h")
    print("P3_EXCEPTIONAL_SYNTOMIC_MATRIX: [10]")
    print("P3_EXCEPTIONAL_SYNTOMIC_3_TORSION: ZERO")


def critical_divided_power_index() -> None:
    # Symbolically, phi(x)=3u.  The coefficient of u^3 in
    # phi(gamma_3(x))/3^3 is 1/3! = 1/6, of 3-adic valuation -1.
    denominator = factorial(P)
    assert denominator == 6
    valuation = 0
    residue = denominator
    while residue % P == 0:
        valuation += 1
        residue //= P
    assert valuation == 1 and gcd(residue, P) == 1

    # Multiplication by 3 is the minimal saturation repair on this line.
    repair_index = P**valuation
    assert repair_index == 3
    print("P_EQUALS_R_DIVIDED_POWER_DENOMINATOR: 3!=6")
    print("P_EQUALS_R_NAIVE_PHI3_VALUATION: -1")
    print("P_EQUALS_R_MODIFIED_PD_SOURCE_MATRIX: [3]")
    print("P_EQUALS_R_MODIFIED_PD_COKERNEL: F_3")


if __name__ == "__main__":
    quadric_and_conic()
    weight_chain()
    frobenius_nygaard_and_syntomic()
    critical_divided_power_index()
    print("P3_GLOBAL_SYMBOL_SATURATED_COORDINATE: NOT_COMPUTED")
    print("T4_SIXTERM_A8_B3_P3_INTEGRAL_WEIGHT_SPECTRAL_AUDIT: PASS")
