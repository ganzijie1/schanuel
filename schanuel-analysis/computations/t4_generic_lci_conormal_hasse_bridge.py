"""Symbolic certificate for the generic-LCI conormal Hasse bridge."""

from __future__ import annotations

from itertools import combinations
from math import comb

import sympy as sp


def wedge_basis(rank: int, degree: int) -> list[tuple[int, ...]]:
    return list(combinations(range(rank), degree))


def contraction(vector: list[sp.Expr], degree: int) -> sp.Matrix:
    """Matrix i_vector: Lambda^degree -> Lambda^(degree-1)."""

    rank = len(vector)
    source = wedge_basis(rank, degree)
    target = wedge_basis(rank, degree - 1)
    target_index = {label: i for i, label in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for column, label in enumerate(source):
        for position, exterior_index in enumerate(label):
            remaining = label[:position] + label[position + 1:]
            matrix[target_index[remaining], column] += (
                (-1) ** position * vector[exterior_index]
            )
    return matrix


def hasse_differential(
    derivatives: list[list[sp.Expr]], degree: int, order: int
) -> sp.Matrix:
    rank = len(derivatives[0])
    source_rank = len(wedge_basis(rank, degree))
    target_rank = len(wedge_basis(rank, degree - 1))
    matrix = sp.zeros((order + 1) * target_rank, (order + 1) * source_rank)
    for row_order in range(order + 1):
        for source_order in range(row_order + 1):
            block = comb(row_order, source_order) * contraction(
                derivatives[row_order - source_order], degree
            )
            matrix[
                row_order * target_rank:(row_order + 1) * target_rank,
                source_order * source_rank:(source_order + 1) * source_rank,
            ] = block
    return matrix


def audit(max_rank: int = 6, max_order: int = 5) -> dict:
    checks = 0
    for rank in range(1, max_rank + 1):
        a = list(sp.symbols(f"a0:{rank}"))
        b = list(sp.symbols(f"b0:{rank}"))

        for degree in range(2, rank + 1):
            anti = (
                contraction(a, degree - 1) * contraction(b, degree)
                + contraction(b, degree - 1) * contraction(a, degree)
            )
            assert anti == sp.zeros(anti.rows, anti.cols)
            square = contraction(a, degree - 1) * contraction(a, degree)
            assert square == sp.zeros(square.rows, square.cols)
            checks += 2

        derivatives = [
            list(sp.symbols(f"f{order}_0:{rank}"))
            for order in range(max_order + 1)
        ]
        for total_order in range(max_order + 1):
            for degree in range(2, rank + 1):
                identity = sp.zeros(
                    len(wedge_basis(rank, degree - 2)),
                    len(wedge_basis(rank, degree)),
                )
                for left_order in range(total_order + 1):
                    identity += comb(total_order, left_order) * (
                        contraction(derivatives[left_order], degree - 1)
                        * contraction(
                            derivatives[total_order - left_order], degree
                        )
                    )
                assert identity == sp.zeros(identity.rows, identity.cols)
                checks += 1

        for order in range(max_order + 1):
            for degree in range(2, rank + 1):
                upper = hasse_differential(derivatives, degree - 1, order)
                lower = hasse_differential(derivatives, degree, order)
                product = upper * lower
                assert product == sp.zeros(product.rows, product.cols)
                checks += 1

    # Concrete non-tangent complete intersection: the commutator is the
    # conormal contraction and is genuinely nonzero modulo the ideal.
    u, v, w = sp.symbols("u v w")
    f = [v - u**2, w - u * v]

    def theta(poly: sp.Expr) -> sp.Expr:
        return sp.expand(
            sp.diff(poly, u) + v * sp.diff(poly, v) + w * sp.diff(poly, w)
        )

    theta_f = [theta(poly) for poly in f]
    for degree in (1, 2):
        differentiated = contraction(f, degree).applyfunc(theta)
        assert differentiated == contraction(theta_f, degree)
    differentiated_d1 = contraction(theta_f, 1)
    normal_form = [
        sp.expand(poly.subs({v: u**2, w: u**3})) for poly in theta_f
    ]
    assert normal_form == [u**2 - 2 * u, -u**2]
    assert differentiated_d1 != sp.zeros(*differentiated_d1.shape)

    result = {
        "generic_lci_localization": "algebraic theorem",
        "exterior_ranks_checked": [1, max_rank],
        "jet_orders_checked": [0, max_order],
        "symbolic_identities_checked": checks,
        "koszul_conormal_anticommutation": True,
        "hasse_square_zero": True,
        "non_tangent_face_retained": True,
        "integral_descent_closed": False,
        "actual_production_four_face_closed": False,
        "gate_i_closed": False,
        "T4_GENERIC_LCI_CONORMAL_HASSE_BRIDGE": "PASS",
    }
    print(result)
    return result


if __name__ == "__main__":
    audit()
