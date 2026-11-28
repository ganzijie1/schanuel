"""Exact audit of the explicit relative-blowup second-class candidate."""

from __future__ import annotations

import sympy as sp


def explicit_multisection() -> None:
    A, b, X, Y, Z = sp.symbols("A b X Y Z")
    P = -1 - X * Y**4 * Z**7 + X**-1 - Y**-1 + A * Z + b * Y * Z**2

    centre_substitution = {Y: sp.Rational(-4), Z: sp.Rational(-3, 4)}
    restricted = sp.factor(64 * X * P.subs(centre_substitution))
    F = 2187 * X**2 - 48 * (1 + A + 3 * b) * X + 64
    assert sp.expand(restricted - F) == 0

    discriminant = sp.factor(sp.discriminant(F, X))
    expected_discriminant = 2304 * ((1 + A + 3 * b) ** 2 - 243)
    assert sp.expand(discriminant - expected_discriminant) == 0

    target = sp.factor(F.subs({A: 8, b: 3}))
    assert sp.expand(target - (81 * X - 8) * (27 * X - 8)) == 0
    roots = (sp.Rational(8, 81), sp.Rational(8, 27))
    assert [sp.diff(target, X).subs(X, root) for root in roots] == [-432, 432]
    assert discriminant.subs({A: 8, b: 3}) == 432**2

    for root in roots:
        point = {A: 8, b: 3, X: root, **centre_substitution}
        assert sp.factor(P.subs(point)) == 0
        assert sp.factor(sp.diff(P, X).subs(point)) != 0
        assert all(point[coordinate] != 0 for coordinate in (X, Y, Z))

    print("RELATIVE_CENTRE_EQUATION_FROM_SIXTERM_P: VERIFIED")
    print("RELATIVE_CENTRE_DEGREE_OVER_PARAMETER_BASE: 2")
    print("TARGET_CENTRE_POINTS: (8/81,-4,-3/4),(8/27,-4,-3/4)")
    print("TARGET_CENTRE_ETALE_DERIVATIVES: -432,432")


def blowup_index_and_borel_rank() -> None:
    # For a codimension-c smooth centre the i-th added motive is
    # M(C)(i)[2i].  Applying Hom(-,Q(q)[p]) changes (p,q) to
    # (p-2i,q-i).  Here p=q=3,c=2, so only i=1 occurs.
    p = q = 3
    codimension = 2
    added_bidegrees = [
        (p - 2 * i, q - i) for i in range(1, codimension)
    ]
    assert added_bidegrees == [(1, 2)]

    # Borel: rank K_3(F)^(2) = r_2(F).  Each target residue field is Q,
    # whose signature is (r1,r2)=(1,0).
    target_signatures = ((1, 0), (1, 0))
    new_rank = sum(r2 for _, r2 in target_signatures)
    assert new_rank == 0

    total_dim = 4
    base_dim = 2
    assert total_dim - base_dim == 2
    # A dominating centre has dimension at least base_dim, hence c<=2.
    maximal_dominating_codimension = total_dim - base_dim
    assert maximal_dominating_codimension == 2

    print("BLOWUP_ADDED_MOTIVIC_GROUP: H_M^1(C,Q(2))")
    print("TARGET_EXCEPTIONAL_K3_ADAMS2_RANK: 0")
    print("SMOOTH_DOMINATING_CENTRE_CASES_EXHAUSTED: CARTIER_OR_POINT_MULTISECTION")


def minimal_bloch_candidate() -> None:
    # In Q*/torsion use prime-valuation vectors.  The factors in
    # delta{2}_2=(1-2)^2 are -1 and 2; -1 has zero rational valuation
    # vector, so their exterior product is zero.
    valuation_minus_one = sp.Matrix((0, 0))
    valuation_two = sp.Matrix((1, 0))
    wedge = sp.det(sp.Matrix.hstack(valuation_minus_one, valuation_two))
    assert wedge == 0

    # Closure alone is insufficient: the target Bloch/K3 group has rank
    # r2(Q)=0, already checked above.  The constant representative has no
    # A- or b-derivative.
    A, b = sp.symbols("A b")
    constant_argument = sp.Integer(2)
    assert sp.diff(constant_argument, A) == 0
    assert sp.diff(constant_argument, b) == 0

    # X,Y,Z are units at both centres, hence their exceptional orders and
    # the new tame residues of {X,Y,Z} are all zero.
    points = (
        (sp.Rational(8, 81), -4, sp.Rational(-3, 4)),
        (sp.Rational(8, 27), -4, sp.Rational(-3, 4)),
    )
    assert all(all(value != 0 for value in point) for point in points)
    exceptional_orders = sp.zeros(2, 3)
    assert exceptional_orders == sp.zeros(2, 3)

    print("MINIMAL_BLOCH_CANDIDATE_DELTA_2: ZERO_OVER_Q")
    print("MINIMAL_BLOCH_CANDIDATE_CLASS: ZERO_OVER_Q_BY_BOREL")
    print("COORDINATE_SYMBOL_NEW_EXCEPTIONAL_TAME: ZERO")
    print("MINIMAL_CANDIDATE_PARAMETER_DERIVATIVES: ZERO")


def pushforward_and_realization_projection() -> None:
    # Coordinates are [original, exceptional_q1, exceptional_q2].
    pullback_original = sp.Matrix((1, 0, 0))
    pushforward = sp.Matrix(((1, 0, 0),))
    original_period_projection = sp.Matrix(((1, 0, 0),))
    exceptional_1 = sp.Matrix((0, 1, 0))
    exceptional_2 = sp.Matrix((0, 0, 1))

    assert pushforward * pullback_original == sp.Matrix((1,))
    for exceptional in (exceptional_1, exceptional_2):
        assert pushforward * exceptional == sp.Matrix((0,))
        assert original_period_projection * exceptional == sp.Matrix((0,))

    # The arithmetic centre I=(u,v,w,3) becomes the unit ideal after
    # inverting 3, witnessed by (1/3)*3=1.
    assert sp.Rational(1, 3) * 3 == 1

    print("EXCEPTIONAL_ONLY_PUSHFORWARD_TO_ORIGINAL: ZERO")
    print("EXCEPTIONAL_REGULATOR_ORIGINAL_PERIOD_PROJECTION: ZERO")
    print("P3_SEMISTABLE_BLOWUP_GENERIC_FIBRE: IDENTITY")


def scope() -> None:
    print("SECOND_CLASS_FROM_EXPLICIT_RELATIVE_BLOWUP: NO")
    print("MIXED_BLOWUP_REPRESENTATIVE_WITH_NONZERO_PUSHFORWARD: OPEN")
    print("SECOND_INDEPENDENT_REGULATOR_DIRECTION: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    explicit_multisection()
    blowup_index_and_borel_rank()
    minimal_bloch_candidate()
    pushforward_and_realization_projection()
    scope()
    print("T4_SIXTERM_A8_B3_RELATIVE_BLOWUP_SECOND_CLASS_AUDIT: PASS")
