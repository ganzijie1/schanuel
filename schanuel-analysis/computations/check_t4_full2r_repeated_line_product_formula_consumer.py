#!/usr/bin/env python3
"""Exact all-place audit of the full-2r repeated T2-line consumer."""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FULL2R-REPEATED-LINE-PRODUCT-FORMULA-CONSUMER-AUDIT.md"

Q_STAR = sp.Rational(
    1056932793185676481130030305204977552183871340468103821732692812658785182573475918537533434006633772323444,
    8303765625,
)
DELTA_STAR = sp.Integer(92870746128082648078624681843378474556399010528)


def valuation(value: int | sp.Integer, prime: int) -> int:
    value = abs(int(value))
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def hasse_translation(size: int, prime: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda row, column: (
            comb(column, row) * prime ** (column - row)
            if row <= column
            else 0
        ),
    )


def check_full_consumer(rank: int, selected_prime: int) -> None:
    size = 2 * rank
    translation = hasse_translation(size, selected_prime)
    assert translation.det() == 1
    assert translation.inv() == hasse_translation(size, -selected_prime)

    # T_p is an integral determinant-line isomorphism.  Its bottom return
    # remains rank 2r until exteriorization.
    bottom = DELTA_STAR * sp.eye(size)
    composite = bottom * translation
    assert composite.rank() == size
    assert composite.det() == DELTA_STAR**size

    # The target Gram and its old/halo Schur split retain the entire top
    # exterior norm.  Both diagonal Hasse blocks are unimodular.
    pullback_gram = Q_STAR * translation.T * translation
    assert pullback_gram.det() == Q_STAR**size
    old = pullback_gram[:rank, :rank]
    cross = pullback_gram[:rank, rank:]
    halo = pullback_gram[rank:, rank:]
    schur = sp.simplify(halo - cross.T * old.inv() * cross)
    lower = translation[rank:, rank:]
    assert old.det() == Q_STAR**rank
    assert schur == Q_STAR * lower.T * lower
    assert schur.det() == Q_STAR**rank

    # Squared determinant norms at infinity: the intermediate q_* metric
    # cancels between T_p and B_* on the same determinant line.
    top_norm_squared = pullback_gram.det()
    bottom_norm_squared = DELTA_STAR ** (2 * size) / Q_STAR**size
    composite_norm_squared = DELTA_STAR ** (2 * size)
    assert sp.factor(top_norm_squared * bottom_norm_squared) == composite_norm_squared

    # At finite places T_p has no determinant depth.  The fixed bottom
    # scalar has no depth at the active selected prime 11.
    assert valuation(translation.det(), selected_prime) == 0
    assert valuation(DELTA_STAR**size, selected_prime) == 0

    # Exact rational product formula for delta_*^size: the finite exponents
    # reconstruct the positive archimedean scalar.
    factorization = sp.factorint(DELTA_STAR)
    reconstructed = sp.prod(
        sp.Integer(prime) ** (size * exponent)
        for prime, exponent in factorization.items()
    )
    assert reconstructed == DELTA_STAR**size
    assert factorization == {
        2: 5,
        3: 2,
        7601170349: 1,
        42423449770825149612131734338263419: 1,
    }

    # Any existing one-row scalar fold kills Lambda^(2r).
    scalar_fold = sp.ones(1, size) * translation
    assert scalar_fold.rank() == 1
    assert (scalar_fold.T * scalar_fold).det() == 0

    # A formal high-precision diagonal would supply the desired p-depth,
    # pinpointing the missing map; it is not part of the endpoint.
    depths = list(range(size, 0, -1))
    formal_attachment = sp.diag(
        *[sp.Integer(selected_prime) ** depth for depth in depths]
    )
    attached = translation * formal_attachment
    assert valuation(attached.det(), selected_prime) == sum(depths)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "ENDPOINT-LOCAL Full2rRepeatedLineConsumer:          CONSTRUCTED",
        "COMPLETE 2r DETERMINANT THROUGH T2 BOTTOM RETURN:   PROVED",
        "FINITE/INFINITE q_* METRIC CANCELLATION:            PROVED",
        "SELECTED-PRIME VALUATION OF ENDPOINT DETERMINANT:   ZERO",
        "ROY-SMALL FULL-RANK ANALYTIC ATTACHMENT:             OPEN",
        "SelectedPrimeAnalyticExteriorAttachment(N,p,r)",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert anchor in text, anchor


def main() -> None:
    for rank in range(1, 5):
        check_full_consumer(rank, 11)
    check_report_contract()
    print("endpoint-local full-2r determinant consumer: PASS")
    print("finite/infinite intermediate metric cancellation: PASS")
    print("product formula for fixed bottom determinant: PASS")
    print("SELECTED_PRIME_ENDPOINT_VALUATION=0")
    print("RANK_ONE_SCALAR_FOLD_TOP_EXTERIOR=0")
    print("ROY_SMALL_FULL_RANK_ANALYTIC_ATTACHMENT=OPEN")
    print("T4_FULL2R_REPEATED_LINE_PRODUCT_FORMULA_CONSUMER=PASS")


if __name__ == "__main__":
    main()
