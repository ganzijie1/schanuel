#!/usr/bin/env python3
"""Low-memory exact audit of the high-precision halo Gram pullback."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def block_gram(R: int, m: int, t: sp.Rational, sign: int) -> sp.Matrix:
    identity = sp.eye(m)
    return sp.Matrix.vstack(
        sp.Matrix.hstack(sp.Rational(1, R * R) * identity, sign * t * sp.Rational(1, R) * identity),
        sp.Matrix.hstack(sign * t * sp.Rational(1, R) * identity, identity),
    )


def schur_halo(gram: sp.Matrix, m: int) -> sp.Matrix:
    old = gram[:m, :m]
    cross = gram[:m, m:]
    halo = gram[m:, m:]
    return sp.simplify(halo - cross.T * old.inv() * cross)


def determinantal_invariants(matrix: sp.Matrix):
    smith = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(smith[i, i])) for i in range(matrix.cols)]


def check_counterexample(R: int, m: int, K: int) -> None:
    identity = sp.eye(m)
    zero = sp.zeros(m)
    graph = sp.Matrix.vstack(R * identity, identity)
    assert graph.rank() == m
    assert determinantal_invariants(graph) == [1] * m

    t = sp.Rational(K * K - 1, K * K + 1)
    plus = block_gram(R, m, t, 1)
    minus = block_gram(R, m, t, -1)

    # Positive definiteness follows from the positive old block and Schur complement.
    expected_schur = (1 - t * t) * identity
    assert schur_halo(plus, m) == expected_schur
    assert schur_halo(minus, m) == expected_schur
    assert expected_schur.is_positive_definite

    assert plus[:m, :m] == minus[:m, :m]
    assert plus[m:, m:] == minus[m:, m:]
    assert sp.factor(plus.det()) == sp.factor(minus.det())
    assert sp.factor(plus.det()) == sp.Rational(1, R ** (2 * m)) * (1 - t * t) ** m

    pulled_plus = sp.simplify(graph.T * plus * graph)
    pulled_minus = sp.simplify(graph.T * minus * graph)
    assert pulled_plus == 2 * (1 + t) * identity
    assert pulled_minus == 2 * (1 - t) * identity
    squared_volume_ratio = sp.factor(pulled_plus.det() / pulled_minus.det())
    assert squared_volume_ratio == K ** (2 * m)

    # Labels/projectors and all algebraic maps can be held fixed: use identity maps.
    source_map = sp.eye(2 * m)
    target_map = sp.eye(2 * m)
    assert source_map * graph == target_map * graph


def check_projected_halo_formula() -> None:
    metric = sp.diag(2, 3, 5)
    old_map = sp.Matrix([[1], [1], [0]])
    halo_map = sp.Matrix([[1, 0], [0, 1], [1, 1]])
    old_gram = old_map.T * metric * old_map
    cross = old_map.T * metric * halo_map
    halo_gram = halo_map.T * metric * halo_map
    direct_schur = halo_gram - cross.T * old_gram.inv() * cross

    projector = old_map * old_gram.inv() * old_map.T * metric
    projected = halo_map.T * metric * (sp.eye(3) - projector) * halo_map
    assert sp.simplify(direct_schur - projected) == sp.zeros(2)
    assert direct_schur.is_positive_definite


def check_arbitrary_halo_scale() -> None:
    R, m = 7, 2
    identity = sp.eye(m)
    graph = sp.Matrix.vstack(R * identity, identity)
    for scale in (sp.Rational(1, 100), sp.Integer(1), sp.Integer(100)):
        gram = sp.diag(*([sp.Rational(1, R * R)] * m + [scale * scale] * m))
        assert schur_halo(gram, m) == scale * scale * identity
        assert determinantal_invariants(graph) == [1] * m


def main() -> None:
    check_projected_halo_formula()
    print("projected-halo Schur pullback identity: PASS")
    for R, m, K in ((1, 1, 10), (6, 2, 5), (30, 3, 4)):
        check_counterexample(R, m, K)
    print("same algebraic/Smith/marginal/Schur data, arbitrary graph ratio: PASS")
    check_arbitrary_halo_scale()
    print("algebraic data permit arbitrary halo Schur scaling: PASS")
    print("WEIGHTED_T2_CROSS_PAIRING=REQUIRED")
    print("RAW_OR_UNTYPED_HIGH_PRECISION_WEIGHTED_T2_METRIC_BRIDGE=OPEN")
    print("REPEATED_ACTUAL_T2_LINE_METRIC_BRIDGE=PROVED_IN_SEPARATE_CHECKER")


if __name__ == "__main__":
    main()
