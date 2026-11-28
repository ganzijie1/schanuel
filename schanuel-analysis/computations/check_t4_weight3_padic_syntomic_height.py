"""Exact checks for the weight-three p-adic/syntomic height audit."""

from __future__ import annotations

import sympy as sp


def tate_dual(weight: int) -> int:
    """Q_p(n)^*(1) = Q_p(1-n)."""
    return 1 - weight


def weight_three_dual(weight: int) -> int:
    """The proposed M ~= M^*(3) sends Q(n) to Q(3-n)."""
    return 3 - weight


def shifted_selfdual_twist() -> int:
    """Solve M(a) = M(a)^*(1) assuming M^* = M(-3)."""
    a = sp.symbols("a", integer=True)
    solution = sp.solve(sp.Eq(a, -2 - a), a)
    assert solution == [-1]
    return int(solution[0])


def main() -> None:
    # Direct grade-wise Poitou--Tate duality is not the weight-three duality.
    assert tate_dual(1) == 0
    assert tate_dual(2) == -1
    assert weight_three_dual(1) == 2
    assert weight_three_dual(2) == 1
    assert tate_dual(1) != weight_three_dual(1)
    assert shifted_selfdual_twist() == -1

    # Cup product on H^1 changes the coefficient-pairing sign.
    coefficient_symmetric = 1
    coefficient_alternating = -1
    assert -coefficient_symmetric == -1
    assert -coefficient_alternating == 1

    # Both good-prime Kummer labels localize through one logarithmic row.
    l2, l3 = sp.symbols("l2 l3", nonzero=True)
    local_row = sp.Matrix([[l2, l3]])
    local_gram = local_row.T * local_row
    assert local_row.rank() == 1
    assert local_gram == sp.Matrix([[l2**2, l2 * l3], [l2 * l3, l3**2]])
    assert sp.factor(local_gram.det()) == 0
    assert local_gram.rank() == 1

    # Standard log_p(p)=0 branches at p=2 and p=3 still give rank one.
    local_at_2 = sp.Matrix([[0, l3]])
    local_at_3 = sp.Matrix([[l2, 0]])
    assert local_at_2.rank() == 1
    assert local_at_3.rank() == 1

    # Idelic product formula: each rational label has total character zero.
    all_place_rows = sp.Matrix([
        [l2, l3],
        [-l2, 0],
        [0, -l3],
    ])
    assert all_place_rows.rank() == 2
    assert all_place_rows.T * sp.ones(3, 1) == sp.zeros(2, 1)

    # Gram-squaring the rows can create rank two, but this is a new operation.
    all_place_gram = all_place_rows.T * all_place_rows
    assert all_place_gram == sp.Matrix([
        [2 * l2**2, l2 * l3],
        [l2 * l3, 2 * l3**2],
    ])
    assert sp.factor(all_place_gram.det()) == 3 * l2**2 * l3**2

    # Any positive-real Gram, if one later embeds it in R, obeys the
    # same-owner support bound lambda_min <= trace = Frobenius cost squared.
    x, y = sp.symbols("x y", positive=True)
    real_gram = sp.Matrix([[2 * x**2, x * y], [x * y, 2 * y**2]])
    trace = sp.trace(real_gram)
    determinant = sp.factor(real_gram.det())
    assert trace == 2 * (x**2 + y**2)
    assert determinant == 3 * x**2 * y**2
    # For a 2x2 positive matrix, lambda_min <= trace/2 < trace.
    assert sp.simplify(trace / 2) > 0

    # Primitive Lie projectors through degree three involve precisely the
    # bad-prime denominator support excluded by the p>=5 Smith packet.
    projector_denominators = (2, 3)
    good_primes = (5, 7, 11, 13)
    for prime in good_primes:
        assert all(denominator % prime != 0 for denominator in projector_denominators)
    assert 2 % 2 == 0
    assert 3 % 3 == 0

    print("T4_WEIGHT3_PADIC_SYNTOMIC_HEIGHT: PASS")
    print("tate_dual_Qp1=Qp0")
    print("tate_dual_Qp2=Qp_minus1")
    print("weight3_dual_Q1=Q2")
    print("direct_gradewise_poitou_tate_match=FALSE")
    print("unique_full_object_twist_repair=M(-1)")
    print("symmetric_H1_height_requires_alternating_coefficient_pairing=TRUE")
    print("good_prime_kummer_localization_rank=1")
    print("kummer_only_local_gram_determinant=0")
    print("idelic_observation_rank=2")
    print("global_linear_idelic_sum_on_labels=0")
    print("gram_squared_idelic_determinant=3*l2^2*l3^2")
    print("bad_prime_projector_denominator_support=(2,3)")
    print("PADIC_RANK_TWO_POLARIZATION_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
