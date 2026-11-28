"""Exact minors for the A=1 distributed-selector one-extra-node target.

This is a discovery tool.  It computes a canonical square chart and the
charts obtained by replacing one column with a column from the extra node.
It does not promote a bounded gcd calculation to an all-B theorem.
"""

from __future__ import annotations

import argparse
from functools import reduce

import sympy as sp

from distributed_spectral_selector_matrix import selector_matrix


U = sp.symbols("U")


def toeplitz_control_matrix(B: int) -> sp.Matrix:
    size = B + 1
    matrix = sp.zeros(size)
    for i in range(size):
        for j in range(size):
            if i != j:
                difference = i - j
                matrix[i, j] = difference / (sp.Integer(2) ** difference - 1)
    one = sp.ones(size, 1)
    return sp.Matrix.hstack(*(matrix**power * one for power in range(size)))


def control_record(B: int) -> dict:
    control = toeplitz_control_matrix(B)
    determinant = sp.factor(control.det())
    return {
        "B": B,
        "control_determinant": str(determinant),
        "control_determinant_nonzero": determinant != 0,
        "numerator_factorization": str(sp.factorint(abs(int(sp.numer(determinant))))),
        "denominator_factorization": str(sp.factorint(int(sp.denom(determinant)))),
    }


def symbolic_q_control_determinant(B: int):
    q = sp.symbols("q")
    size = B + 1
    matrix = sp.zeros(size)
    for i in range(size):
        for j in range(size):
            if i != j:
                difference = i - j
                matrix[i, j] = difference / (q**difference - 1)
    one = sp.ones(size, 1)
    control = sp.Matrix.hstack(*(matrix**power * one for power in range(size)))
    return sp.factor(control.det())


def primitive(poly: sp.Poly) -> sp.Poly:
    return poly.primitive()[1].monic()


def record(B: int) -> dict:
    A = 1
    K = 2
    full = selector_matrix(A, B, B + 2, K)
    row_count = full.rows
    base_columns = list(range(row_count))
    base = sp.Poly(full[:, base_columns].det(), U, domain=sp.QQ)
    assert not base.is_zero

    extra_columns = [row_count, row_count + 1]
    replacements = []
    for extra in extra_columns:
        for removed in range(row_count):
            columns = base_columns.copy()
            columns[removed] = extra
            determinant = sp.Poly(full[:, columns].det(), U, domain=sp.QQ)
            if not determinant.is_zero:
                replacements.append((extra, removed, determinant))

    gcd = reduce(sp.gcd, (item[2] for item in replacements), base)
    first_coprime = next(
        (
            (extra, removed, determinant)
            for extra, removed, determinant in replacements
            if sp.gcd(base, determinant).degree() == 0
        ),
        None,
    )
    return {
        "B": B,
        "base_degree": base.degree(),
        "base_factorization": str(sp.factor(base.as_expr())),
        "nonzero_single_replacements": len(replacements),
        "all_displayed_minor_gcd_degree": gcd.degree(),
        "one_replacement_coprime_to_base": first_coprime is not None,
        "coprime_replacement": (
            None
            if first_coprime is None
            else {
                "extra_column": first_coprime[0],
                "removed_column": first_coprime[1],
                "degree": first_coprime[2].degree(),
                "factorization": str(sp.factor(first_coprime[2].as_expr())),
            }
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=4)
    args = parser.parse_args()
    records = [record(B) for B in range(1, args.max_B + 1)]
    control_records = [control_record(B) for B in range(1, args.max_B + 1)]
    assert all(r["all_displayed_minor_gcd_degree"] == 0 for r in records)
    assert all(r["control_determinant_nonzero"] for r in control_records)
    print({
        "finite_records": records,
        "finite_toeplitz_control_records": control_records,
        "all_B_right_unimodularity_proved": False,
        "A1_ONE_EXTRA_NODE_MINOR_SCAN": "PASS",
    })


if __name__ == "__main__":
    main()
