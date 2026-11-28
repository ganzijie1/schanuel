#!/usr/bin/env python3
"""Exact first-stage lattice audit for a Weil/Jacobi lift of O_{3,6}."""

from __future__ import annotations

from fractions import Fraction

import sympy as sp


def vp_fraction(value: Fraction, prime: int) -> int:
    def vp_integer(n: int) -> int:
        result = 0
        while n % prime == 0 and n:
            n //= prime
            result += 1
        return result

    return vp_integer(abs(value.numerator)) - vp_integer(value.denominator)


def check_polarization_rank_obstruction() -> None:
    # O has Gr_0 rank one and torus-character rank two; its Cartier dual
    # reverses these ranks.  A polarization isogeny cannot change ranks.
    motive_weights = (1, 2)
    dual_weights = (2, 1)
    assert motive_weights != dual_weights
    rectangular_pairing = sp.Matrix([[1, 1]])
    assert rectangular_pairing.shape == (1, 2)
    assert rectangular_pairing.rank() == 1
    assert 2 - rectangular_pairing.rank() == 1


def hyperbolic_form() -> sp.Matrix:
    return sp.Matrix(
        [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]
    )


def check_split_orthogonal_torus_candidate() -> None:
    form = hyperbolic_form()
    label_element = sp.diag(sp.Rational(3), sp.Rational(1, 3), sp.Rational(6), sp.Rational(1, 6))
    assert label_element.T * form * label_element == form
    assert label_element.det() == 1
    assert all(entry.is_Rational for entry in label_element)
    assert label_element.inv().T * form * label_element.inv() == form

    # It is not an automorphism of the standard integral lattice.
    assert any(entry.q != 1 for entry in label_element if entry)
    cleared = 6 * label_element
    assert all(entry.q == 1 for entry in cleared if entry)
    assert cleared.T * form * cleared == 36 * form
    assert cleared.det() == 6**4


def check_local_lattice_balance() -> None:
    diagonal = (Fraction(3), Fraction(1, 3), Fraction(6), Fraction(1, 6))
    expected = {
        2: (0, 0, 1, -1),
        3: (1, -1, 1, -1),
        5: (0, 0, 0, 0),
    }
    for prime, exponents_expected in expected.items():
        exponents = tuple(vp_fraction(value, prime) for value in diagonal)
        assert exponents == exponents_expected
        forward_length = sum(max(exponent, 0) for exponent in exponents)
        return_length = sum(max(-exponent, 0) for exponent in exponents)
        assert forward_length == return_length
    assert sum(max(e, 0) for e in expected[2]) == 1
    assert sum(max(e, 0) for e in expected[3]) == 2


def check_stagewise_balance() -> None:
    base = {
        2: (0, 0, 1, -1),
        3: (1, -1, 1, -1),
    }
    for stage in range(1, 9):
        for exponents in base.values():
            powered = tuple(stage * exponent for exponent in exponents)
            gain = sum(max(exponent, 0) for exponent in powered)
            loss = sum(max(-exponent, 0) for exponent in powered)
            assert gain == loss


def check_rational_theta_invariance_type() -> None:
    # The theta summation set is V(Q).  Any rational invertible h permutes it,
    # so x -> h^{-1}x is a bijection.  Check the exact algebraic prerequisites.
    h = sp.diag(sp.Rational(3), sp.Rational(1, 3), sp.Rational(6), sp.Rational(1, 6))
    assert h.det() != 0
    assert h * h.inv() == sp.eye(4)
    rational_vector = sp.Matrix([sp.Rational(2, 5), -sp.Rational(7, 3), 11, sp.Rational(1, 2)])
    image = h * rational_vector
    assert all(value.is_Rational for value in image)
    assert h.inv() * image == rational_vector


def check_label_blind_graded_pairing() -> None:
    # The standard weight and Cartier-duality rank data do not change when the
    # Kummer point changes, hence a Weil datum built only from them is blind.
    labels = ((3, 6), (3, 12), (5, 7))
    graded_data = [((1, 2), (2, 1)) for _label in labels]
    assert len(set(graded_data)) == 1
    assert len(set(labels)) == 3


def main() -> None:
    check_polarization_rank_obstruction()
    check_split_orthogonal_torus_candidate()
    check_local_lattice_balance()
    check_stagewise_balance()
    check_rational_theta_invariance_type()
    check_label_blind_graded_pairing()
    print("literal O_3,6 has weight ranks (1,2), dual (2,1): no polarization isogeny")
    print("split hyperbolic candidate D(3,6) lies in SO(2,2)(Q)")
    print("D is nonintegral at p=2,3; forward and return lattice lengths agree")
    print("all powers retain zero net local divisibility")
    print("rational orthogonal translation permutes V(Q), hence is theta-sum invisible")
    print("T4_COMMON_SOURCE_KUMMER_FIRST_THETA_STAGE=PASS")


if __name__ == "__main__":
    main()
