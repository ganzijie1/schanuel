"""Exact low-memory checker for the based multilevel lowering complex."""

import math
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from check_afrec_hidden_lowering_leading_matrix import packet_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AFREC-BASED-MULTILEVEL-LOWERING-COMPLEX.md"


def degree(row, weights):
    return max((weights[j] for j, value in enumerate(row) if value), default=-1)


def primitive(source, image):
    content = 0
    for value in source + image:
        content = math.gcd(content, abs(value))
    if content > 1:
        source = [value // content for value in source]
        image = [value // content for value in image]
    first = next((value for value in source if value), 1)
    if first < 0:
        source = [-value for value in source]
        image = [-value for value in image]
    return source, image


def valuation(value, prime):
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def run_lowering():
    monomials, rows, _labels, _polynomials = packet_rows()
    weights = [exponent[1] + exponent[3] for exponent in monomials]
    generators = []
    for i, row in enumerate(rows):
        source = [0] * len(rows)
        source[i] = 1
        generators.append((source, row[:]))

    records = []
    all_pivots = []
    for h in (4, 3, 2):
        high = [item for item in generators if degree(item[1], weights) == h]
        low = [item for item in generators if degree(item[1], weights) < h]
        columns = [j for j, weight in enumerate(weights) if weight == h]
        leading = sp.Matrix([[item[1][j] for j in columns] for item in high])
        rank = leading.rank()
        _, pivot_rows = leading.T.rref()
        _, pivot_columns = leading.rref()
        pivot_rows = list(pivot_rows[:rank])
        pivot_columns = list(pivot_columns[:rank])
        square = leading.extract(pivot_rows, pivot_columns)
        determinant_value = int(square.det())
        adjugate = square.adjugate()
        pivots = [high[i] for i in pivot_rows]
        all_pivots.append(pivots)

        smith = fmpz_mat([[int(value) for value in row] for row in leading.tolist()]).snf()
        smith_diagonal = [
            abs(int(smith[i, i]))
            for i in range(min(smith.nrows(), smith.ncols()))
            if smith[i, i]
        ]

        following = low[:]
        max_lower_source = 0
        max_lower_image = 0
        nonzero_lowered = 0
        for index, item in enumerate(high):
            if index in pivot_rows:
                continue
            selected = sp.Matrix([[item[1][columns[j]] for j in pivot_columns]])
            coefficients = list(selected * adjugate)
            source = [determinant_value * value for value in item[0]]
            image = [determinant_value * value for value in item[1]]
            for coefficient, pivot in zip(coefficients, pivots):
                coefficient = int(coefficient)
                source = [x - coefficient * y for x, y in zip(source, pivot[0])]
                image = [x - coefficient * y for x, y in zip(image, pivot[1])]
            assert degree(image, weights) < h
            source, image = primitive(source, image)
            if any(image):
                following.append((source, image))
                nonzero_lowered += 1
                max_lower_source = max(max_lower_source, max(abs(x) for x in source))
                max_lower_image = max(max_lower_image, max(abs(x) for x in image))

        records.append(
            {
                "h": h,
                "current": len(generators),
                "high": len(high),
                "rank": rank,
                "lowered": nonzero_lowered,
                "next": len(following),
                "det": abs(determinant_value),
                "smith": smith_diagonal,
                "max_lower_source": max_lower_source,
                "max_lower_image": max_lower_image,
            }
        )
        generators = following

    assert not generators
    return records, all_pivots


def check_records():
    records, pivot_levels = run_lowering()
    expected = [
        (4, 53, 47, 5, 42, 48, 118098, [1, 3, 9, 27, 162], 6, 1620),
        (3, 48, 48, 8, 29, 29, 172186884, [1, 3, 3, 9, 9, 27, 54, 162], 48, 2916),
        (2, 29, 29, 5, 0, 0, 153055008, [1, 3, 3, 18, 18], 0, 0),
    ]
    for record, values in zip(records, expected):
        actual = (
            record["h"], record["current"], record["high"], record["rank"],
            record["lowered"], record["next"], record["det"], record["smith"],
            record["max_lower_source"], record["max_lower_image"],
        )
        assert actual == values

    determinant_product = math.prod(record["det"] for record in records)
    content_product = math.prod(math.prod(record["smith"]) for record in records)
    assert valuation(determinant_product, 2) == 8
    assert valuation(determinant_product, 3) == 40
    assert valuation(content_product, 2) == 5
    assert valuation(content_product, 3) == 32
    assert determinant_product == 2**8 * 3**40
    assert content_product == 2**5 * 3**32

    pivot_source_maxima = [
        max(max(abs(x) for x in pivot[0]) for pivot in level)
        for level in pivot_levels
    ]
    pivot_image_maxima = [
        max(max(abs(x) for x in pivot[1]) for pivot in level)
        for level in pivot_levels
    ]
    assert pivot_source_maxima == [1, 2, 12]
    assert pivot_image_maxima == [648, 648, 648]


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "lower_h(g)=delta_h g-(v_P adj(P_h)) dot (pivot generators)",
        "product_h |delta_h|=2^8 3^40",
        "product_h c_h=2^5*3^32",
        "FINITE BASED MULTILEVEL LOWERING ALGORITHM          PROVED",
        "UNIVERSAL PLUECKER-ONLY GENERATION                  INSUFFICIENT",
        "SIMULTANEOUS ADJACENT COMMON-BULK HEIGHT BOUND      OPEN",
        "FINITE-CUTOFF FREA                                  OPEN",
        "SCHANUEL                                            NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main():
    check_records()
    check_report_scope()
    print("PASS: AFREC based multilevel lowering complex")


if __name__ == "__main__":
    main()
