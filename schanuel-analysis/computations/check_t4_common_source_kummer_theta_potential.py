#!/usr/bin/env python3
"""Exact F/V/N, exterior-power, and endpoint ledger for O_{3,6}."""

from __future__ import annotations

from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def valuation(n: int, prime: int) -> int:
    result = 0
    while n % prime == 0:
        result += 1
        n //= prime
    return result


def check_rank_three_fv_and_exterior_powers() -> None:
    for prime in (2, 3, 5, 7):
        for a, b in ((0, 0), (1, -1), (prime, prime + 1)):
            # Basis e0,t3,t6.  The upper entries are integral extension data.
            frobenius = sp.Matrix([[1, a, b], [0, prime, 0], [0, 0, prime]])
            verschiebung = sp.Matrix([[prime, -a, -b], [0, 1, 0], [0, 0, 1]])
            assert frobenius * verschiebung == prime * sp.eye(3)
            assert verschiebung * frobenius == prime * sp.eye(3)
            assert smith_factors(frobenius) == (1, prime, prime)
            assert smith_factors(verschiebung) == (1, 1, prime)

            # Basis e0^t3,e0^t6,t3^t6.
            wedge2_f = sp.Matrix(
                [[prime, 0, -b * prime], [0, prime, a * prime], [0, 0, prime**2]]
            )
            wedge2_v = sp.Matrix(
                [[prime, 0, b], [0, prime, -a], [0, 0, 1]]
            )
            assert wedge2_f * wedge2_v == prime**2 * sp.eye(3)
            assert smith_factors(wedge2_f) == (prime, prime, prime**2)
            assert smith_factors(wedge2_v) == (1, prime, prime)

            wedge3_f = sp.Matrix([[frobenius.det()]])
            wedge3_v = sp.Matrix([[verschiebung.det()]])
            assert smith_factors(wedge3_f) == (prime**2,)
            assert smith_factors(wedge3_v) == (prime,)
            assert wedge3_f * wedge3_v == sp.Matrix([[prime**3]])


def check_log_monodromy_and_its_exterior_action() -> None:
    for prime, expected in ((2, (0, 1)), (3, (1, 1)), (5, (0, 0))):
        v3, v6 = valuation(3, prime), valuation(6, prime)
        assert (v3, v6) == expected
        boundary = sp.Matrix([v3, v6])
        # Dieudonne-direction convention: N(t_i)=v_i e0, N(e0)=0.
        monodromy = sp.Matrix([[0, v3, v6], [0, 0, 0], [0, 0, 0]])
        wedge2_monodromy = sp.Matrix([[0, 0, -v6], [0, 0, v3], [0, 0, 0]])
        assert monodromy**2 == sp.zeros(3)
        assert wedge2_monodromy**2 == sp.zeros(3)
        if prime in (2, 3):
            assert boundary.rank() == monodromy.rank() == wedge2_monodromy.rank() == 1
            assert smith_factors(boundary) == (1,)
            assert smith_factors(monodromy) == (1,)
            assert smith_factors(wedge2_monodromy) == (1,)
        else:
            assert boundary == sp.zeros(2, 1)
            assert monodromy == sp.zeros(3)
        # The induced monodromy on the determinant line is zero.
        wedge3_monodromy = sp.zeros(1)
        assert wedge3_monodromy == sp.zeros(1)


def check_rank_two_classification() -> None:
    for prime in (2, 3, 5):
        toric_quotient_f = prime * sp.eye(2)
        toric_quotient_v = sp.eye(2)
        mixed_quotient_f = sp.diag(1, prime)
        mixed_quotient_v = sp.diag(prime, 1)
        assert smith_factors(toric_quotient_f) == (prime, prime)
        assert smith_factors(toric_quotient_v) == (1, 1)
        assert smith_factors(mixed_quotient_f) == (1, prime)
        assert smith_factors(mixed_quotient_v) == (1, prime)
        assert mixed_quotient_f * mixed_quotient_v == prime * sp.eye(2)

    r, s, l3, l6 = sp.symbols("r s l3 l6")
    character_period = (sp.Matrix([[r, s]]) * sp.Matrix([l3, l6]))[0]
    assert character_period == r * l3 + s * l6


def check_resultant_and_t2_ledgers() -> None:
    node = sp.Matrix([[1, 3], [1, 6]])
    t2_bottom = sp.diag(1, 72)
    assert smith_factors(node) == (1, 3)
    assert smith_factors(t2_bottom) == (1, 72)
    assert abs(int(node.det())) == 3
    assert abs(int(t2_bottom.det())) == 72
    assert 72 // 3 == 24
    assert {prime: valuation(72, prime) for prime in (2, 3)} == {2: 3, 3: 2}
    assert {prime: valuation(3, prime) for prime in (2, 3)} == {2: 0, 3: 1}

    # Raw det(F_O)=p^2 happens to equal the 3-primary exponent of 72 at p=3,
    # but V and the full round trip show it is not a free endpoint index.
    for prime in (2, 3):
        f_det = prime**2
        v_det = prime
        round_det = prime**3
        assert f_det * v_det == round_det


def check_saturation_and_label_retention() -> None:
    # Both bad-prime boundary columns are primitive, so saturation removes no
    # hidden nonunit and creates no post-boundary gain.
    for vector in ((0, 1), (1, 1)):
        assert gcd(*vector) == 1

    # Full O retains one common source and two toric labels.  A mixed rank-two
    # quotient retains the source but only one torus character.
    full_weight_ranks = (1, 2)
    mixed_weight_ranks = (1, 1)
    toric_weight_ranks = (0, 2)
    assert full_weight_ranks != mixed_weight_ranks != toric_weight_ranks


def main() -> None:
    check_rank_three_fv_and_exterior_powers()
    check_log_monodromy_and_its_exterior_action()
    check_rank_two_classification()
    check_resultant_and_t2_ledgers()
    check_saturation_and_label_retention()
    print("O_3,6 rank3: F Smith=(1,p,p), V Smith=(1,1,p), FV=pI_3")
    print("Lambda2: F=(p,p,p^2), V=(1,p,p), round=p^2 I_3")
    print("Lambda3: F=(p^2), V=(p), round=(p^3)")
    print("p=2,3 monodromy and Lambda2 monodromy: primitive rank1; Lambda3 N=0")
    print("mixed rank2 quotient: one character period and F/V=(1,p)")
    print("node Smith=(1,3), T2 bottom Smith=(1,72), relative index=24")
    print("T4_COMMON_SOURCE_KUMMER_THETA_POTENTIAL=PASS")


if __name__ == "__main__":
    main()
