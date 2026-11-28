#!/usr/bin/env python3
"""Integral Hasse-prefix consumer and full-Phi mixed exchange audit."""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_actual_endpoint_finite_ski_audit import build_endpoint
from check_t4_actual_multinode_vandermonde_return import shifted_certificate
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRODUCTION-HASSE-PREFIX-EXCHANGE-AUDIT.md"


def smith(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i]]


def hasse_translation(rank: int, node: int) -> sp.Matrix:
    """Rows are divided derivatives at node; columns are power coefficients."""
    return sp.Matrix(
        rank,
        rank,
        lambda derivative, degree: (
            comb(degree, derivative) * node ** (degree - derivative)
            if derivative <= degree
            else 0
        ),
    )


def target_degree_lowering(rows, order: int) -> sp.SparseMatrix:
    index = {label: position for position, label in enumerate(rows)}
    entries = {}
    for column, (degree, colour, jet) in enumerate(rows):
        if degree >= order:
            row = index[(degree - order, colour, jet)]
            entries[(row, column)] = comb(degree, order)
    return sp.SparseMatrix(len(rows), len(rows), entries)


def target_jet_raising(rows, order: int) -> sp.SparseMatrix:
    index = {label: position for position, label in enumerate(rows)}
    entries = {}
    for column, (degree, colour, jet) in enumerate(rows):
        raised = (degree, colour, jet + order)
        if raised in index:
            entries[(index[raised], column)] = comb(jet + order, order)
    return sp.SparseMatrix(len(rows), len(rows), entries)


def source_degree_lowering(labels, order: int) -> sp.SparseMatrix:
    index = {label: position for position, label in enumerate(labels)}
    entries = {}
    for column, (degree, mode, euler) in enumerate(labels):
        if degree >= order:
            entries[(index[(degree - order, mode, euler)], column)] = comb(
                degree, order
            )
    return sp.SparseMatrix(len(labels), len(labels), entries)


def source_mode_power(labels, power: int) -> sp.SparseMatrix:
    return sp.diag(*(mode**power for _degree, mode, _euler in labels))


def selected_consumer_check(rank: int) -> None:
    q = rank - 1
    rows, labels, _phi, _a1, _d_k1, endpoint = build_endpoint(q)
    packet = sp.SparseMatrix.hstack(
        *(shifted_certificate(labels, endpoint.cols, degree) for degree in range(rank))
    )
    base_image = endpoint[: len(rows), :] * packet

    consumer = sp.zeros(rank, len(rows))
    for derivative in range(rank):
        for column, (degree, colour, ordinary_jet) in enumerate(rows):
            if colour == 0 and ordinary_jet == 0 and derivative <= degree:
                consumer[derivative, column] = (
                    comb(degree, derivative) * 3 ** (degree - derivative)
                )

    translation = hasse_translation(rank, 3)
    assert consumer * base_image == 3 * translation
    assert translation.det() == 1
    assert translation.inv() == hasse_translation(rank, -3)
    assert smith(3 * translation) == [3] * rank

    # The first row is the declared scalar evaluation.  Every positive Hasse
    # row is supported in ordinary-jet block zero and is not an existing
    # positive ordinary-jet evaluation row (which has disjoint support).
    scalar = sp.Matrix(
        [[3**degree if (colour, jet) == (0, 0) else 0 for degree, colour, jet in rows]]
    )
    assert consumer[0, :] == scalar
    if rank >= 2:
        ordinary_one = sp.Matrix(
            [[3**degree if (colour, jet) == (0, 1) else 0 for degree, colour, jet in rows]]
        )
        assert consumer[1, :] != ordinary_one
        assert all(
            not (consumer[1, column] and ordinary_one[column])
            for column in range(len(rows))
        )
        assert ordinary_one * base_image == sp.zeros(1, rank)


def full_phi_exchange_check(
    q: int, ordinary_order: int, colours: int, modes: int, orders: int
) -> int:
    rows = target_labels(q, ordinary_order, colours)
    labels = source_labels(q, modes, orders)
    phi = production_matrix(rows, labels)
    checks = 0
    for hasse_order in range(ordinary_order + 1):
        left = target_degree_lowering(rows, hasse_order) * phi
        right = sp.zeros(*left.shape)
        for source_order in range(hasse_order + 1):
            jet_raise = target_jet_raising(rows, hasse_order - source_order)
            source_lower = source_degree_lowering(labels, source_order)
            mode_power = source_mode_power(labels, hasse_order - source_order)
            right += jet_raise * phi * source_lower * mode_power
        assert left == right
        checks += 1

    # Pure production lowering already fails as soon as an orbit-mode term
    # and one ordinary jet are present.  The mixed terms are essential.
    if q >= 1 and ordinary_order >= 1 and modes >= 2:
        pure = phi * source_degree_lowering(labels, 1)
        actual = target_degree_lowering(rows, 1) * phi
        assert actual != pure
    return checks


def divided_weyl_check(rank: int) -> None:
    shift = sp.zeros(rank + 1, rank)
    for degree in range(rank):
        shift[degree + 1, degree] = 1
    for order in range(rank + 1):
        lowering_large = sp.zeros(rank + 1, rank + 1)
        for degree in range(order, rank + 1):
            lowering_large[degree - order, degree] = comb(degree, order)
        lowering_small = sp.zeros(rank, rank)
        for degree in range(order, rank):
            lowering_small[degree - order, degree] = comb(degree, order)
        left = lowering_large * shift
        right = shift * lowering_small
        if order:
            previous = sp.zeros(rank + 1, rank)
            for degree in range(order - 1, rank):
                previous[degree - (order - 1), degree] = comb(degree, order - 1)
            right += previous
        assert left == right


def main() -> None:
    for rank in range(1, 8):
        selected_consumer_check(rank)
        divided_weyl_check(rank)

    exchange_checks = 0
    for q in range(1, 4):
        for ordinary_order in range(1, 4):
            exchange_checks += full_phi_exchange_check(
                q=q,
                ordinary_order=ordinary_order,
                colours=2,
                modes=3,
                orders=4,
            )

    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "SELECTED_HASSE_CONSUMER_C_R: UNIMODULAR",
        "SELECTED_TOP_EXTERIOR_CERTIFICATE: 3^r_NEW_NOT_A_Q",
        "FULL_PHI_PURE_PRODUCTION_INTERTWINER: FALSE",
        "FULL_PHI_MIXED_HASSE_EXCHANGE: PROVED",
        "SELECTED_PREFIX_EXCHANGE_ALGEBRA: CLOSED",
        "IPR_4_SCALAR_PREFIX_IDENTITY_AS_STATED: OPEN",
        "IPR_4_COMMONROY_SAME_OBJECT: OPEN",
        "IPR_7_HIGH_RANK_PRODUCT_FORMULA_CONSUMER: OPEN",
        "ARBITRARY_RELATION_NONTANGENT_CONORMAL_TOTALIZATION: OPEN",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor

    print("literal selected Hasse consumers checked: ranks 1..7")
    print("C_r(3)^-1=C_r(-3), SNF(3C_r)=3^r: exact")
    print("full Phi mixed Hasse exchanges checked:", exchange_checks)
    print("T4_PRODUCTION_HASSE_PREFIX_EXCHANGE_AUDIT: PASS")


if __name__ == "__main__":
    main()
