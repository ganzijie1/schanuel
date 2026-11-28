#!/usr/bin/env python3
"""Exact no-go for deriving a real halo Gram from one-prime p-adic data."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def schur_halo(gram: sp.Matrix, m: int) -> sp.Matrix:
    old = gram[:m, :m]
    cross = gram[:m, m:]
    halo = gram[m:, m:]
    return sp.simplify(halo - cross.T * old.inv() * cross)


def gram(R: int, m: int, t: sp.Rational, sign: int) -> sp.Matrix:
    identity = sp.eye(m)
    return sp.Matrix.vstack(
        sp.Matrix.hstack(sp.Rational(1, R * R) * identity, sign * t * sp.Rational(1, R) * identity),
        sp.Matrix.hstack(sign * t * sp.Rational(1, R) * identity, identity),
    )


def fixed_padic_record(p: int, m: int, a: int, b: int):
    # A finite exact proxy for the data which remain fixed in the no-go.
    frobenius = sp.diag(*([p**a] * m + [p**b] * m))
    gamma = sp.eye(2 * m)
    nygaard_weights = tuple([a] * m + [b] * m)
    labels = tuple(("old", i) for i in range(m)) + tuple(("halo", i) for i in range(m))
    return frobenius, gamma, nygaard_weights, labels


def check_same_local_data_arbitrary_graph_ratio() -> None:
    p, R, m, a, b = 11, 30, 3, 1, 4
    local_record = fixed_padic_record(p, m, a, b)
    identity = sp.eye(m)
    graph = sp.Matrix.vstack(R * identity, identity)

    smith = smith_normal_form(graph, domain=ZZ)
    assert [abs(int(smith[i, i])) for i in range(m)] == [1] * m

    for K in (2, 5, 20):
        t = sp.Rational(K * K - 1, K * K + 1)
        plus = gram(R, m, t, 1)
        minus = gram(R, m, t, -1)
        expected_schur = (1 - t * t) * identity

        assert plus[:m, :m] == minus[:m, :m]
        assert plus[m:, m:] == minus[m:, m:]
        assert plus.det() == minus.det()
        assert schur_halo(plus, m) == expected_schur
        assert schur_halo(minus, m) == expected_schur
        assert expected_schur.is_positive_definite

        pulled_plus = sp.simplify(graph.T * plus * graph)
        pulled_minus = sp.simplify(graph.T * minus * graph)
        assert pulled_plus == 2 * (1 + t) * identity
        assert pulled_minus == 2 * (1 - t) * identity
        assert sp.factor(pulled_plus.det() / pulled_minus.det()) == K ** (2 * m)

        # The local object is literally the same tuple for both real metrics.
        assert local_record == fixed_padic_record(p, m, a, b)


def check_arbitrary_real_schur_with_fixed_local_record() -> None:
    p, R, m = 7, 6, 2
    local_record = fixed_padic_record(p, m, 2, 5)
    identity = sp.eye(m)
    for scale in (sp.Rational(1, 1000), sp.Integer(1), sp.Integer(1000)):
        metric = sp.diag(*([sp.Rational(1, R * R)] * m + [scale * scale] * m))
        assert schur_halo(metric, m) == scale * scale * identity
        assert local_record == fixed_padic_record(p, m, 2, 5)


def check_no_continuous_qp_to_real_comparison_proxy() -> None:
    # Under a unital map extending Q, p^n must map to the ordinary integer p^n.
    # The sequence shrinks p-adically but grows at the real place.
    p = 5
    padic_absolute_values = [sp.Rational(1, p**n) for n in range(1, 8)]
    real_absolute_values = [p**n for n in range(1, 8)]
    assert all(padic_absolute_values[i + 1] < padic_absolute_values[i] for i in range(6))
    assert all(real_absolute_values[i + 1] > real_absolute_values[i] for i in range(6))


def main() -> None:
    check_same_local_data_arbitrary_graph_ratio()
    print("fixed p-adic record, arbitrary real graph ratio: PASS")
    check_arbitrary_real_schur_with_fixed_local_record()
    print("fixed p-adic record, arbitrary projected halo Schur: PASS")
    check_no_continuous_qp_to_real_comparison_proxy()
    print("no continuous p-adic-to-real metric comparison proxy: PASS")
    print("PADIC_LOCAL_DATA_SUPPLIES_REAL_CROSS_GRAM=FALSE")
    print("POLARIZED_GLOBAL_WEIGHTED_HALO_REALIZATION=REQUIRED")


if __name__ == "__main__":
    main()
