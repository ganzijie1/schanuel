"""Search for low-complexity formulas for the central transversality minors.

This is a falsification tool, not an interpolation proof.  Fits are performed
modulo a prime on an initial segment and must predict at least two held-out
exactly computed values.  A successful fit would still require an independent
degree/recurrence theorem before it could imply an all-B statement.
"""

from __future__ import annotations

import argparse

import sympy as sp

from t2_defect_quotient_minor import audit


PRIME = 1_000_003


def residue(value: sp.Rational, prime: int = PRIME) -> int:
    numerator = int(sp.numer(value)) % prime
    denominator = int(sp.denom(value)) % prime
    if denominator == 0:
        raise ZeroDivisionError("sample denominator vanishes modulo the prime")
    return numerator * pow(denominator, -1, prime) % prime


def nullspace_mod(matrix: list[list[int]], prime: int = PRIME):
    rows = [list(map(lambda x: x % prime, row)) for row in matrix]
    if not rows:
        return None
    row_count, column_count = len(rows), len(rows[0])
    pivot_columns = []
    pivot_row = 0
    for column in range(column_count):
        pivot = next(
            (r for r in range(pivot_row, row_count) if rows[r][column]), None
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        inverse = pow(rows[pivot_row][column], -1, prime)
        rows[pivot_row] = [(entry * inverse) % prime for entry in rows[pivot_row]]
        for r in range(row_count):
            if r != pivot_row and rows[r][column]:
                scale = rows[r][column]
                rows[r] = [
                    (left - scale * right) % prime
                    for left, right in zip(rows[r], rows[pivot_row])
                ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == row_count:
            break
    free = [c for c in range(column_count) if c not in pivot_columns]
    if len(free) != 1:
        return None
    vector = [0] * column_count
    vector[free[0]] = 1
    for r, column in reversed(list(enumerate(pivot_columns))):
        vector[column] = -sum(
            rows[r][c] * vector[c] for c in free
        ) % prime
    return vector


def rational_value(vector, numerator_degree, denominator_degree, x):
    split = numerator_degree + 1
    numerator = sum(vector[i] * pow(x, i, PRIME) for i in range(split)) % PRIME
    denominator = sum(
        vector[split + i] * pow(x, i, PRIME)
        for i in range(denominator_degree + 1)
    ) % PRIME
    if denominator == 0:
        return None
    return numerator * pow(denominator, -1, PRIME) % PRIME


def rational_holdout_search(points, max_degree=3):
    hits = []
    for numerator_degree in range(max_degree + 1):
        for denominator_degree in range(max_degree + 1):
            unknowns = numerator_degree + denominator_degree + 2
            training_count = unknowns - 1
            if len(points) - training_count < 2:
                continue
            matrix = []
            for x, y in points[:training_count]:
                matrix.append(
                    [pow(x, i, PRIME) for i in range(numerator_degree + 1)]
                    + [
                        -y * pow(x, i, PRIME)
                        for i in range(denominator_degree + 1)
                    ]
                )
            vector = nullspace_mod(matrix)
            if vector is None:
                continue
            if all(
                rational_value(
                    vector, numerator_degree, denominator_degree, x
                ) == y
                for x, y in points[training_count:]
            ):
                hits.append((numerator_degree, denominator_degree))
    return hits


def recurrence_holdout_search(values, max_order=3):
    hits = []
    for order in range(1, max_order + 1):
        # Fit on r equations and require all remaining equations as holdouts.
        if len(values) - 2 * order < 2:
            continue
        matrix = []
        right = []
        for n in range(order, 2 * order):
            matrix.append([values[n - i - 1] for i in range(order)])
            right.append(values[n])
        augmented = [row + [value] for row, value in zip(matrix, right)]
        rref = sp.polys.matrices.DomainMatrix.from_list_sympy(
            len(augmented), order + 1, augmented
        ).convert_to(sp.GF(PRIME)).rref()[0].to_Matrix()
        if any(all(int(rref[i, j]) % PRIME == 0 for j in range(order))
               and int(rref[i, order]) % PRIME for i in range(rref.rows)):
            continue
        # Only retain uniquely determined fits.
        coefficient_block = sp.Matrix(matrix).applyfunc(lambda x: x % PRIME)
        if coefficient_block.det() % PRIME == 0:
            continue
        coefficients = list(
            coefficient_block.inv_mod(PRIME)
            * sp.Matrix(right).applyfunc(lambda x: x % PRIME)
        )
        if all(
            values[n] % PRIME == sum(
                int(coefficients[i]) * values[n - i - 1]
                for i in range(order)
            ) % PRIME
            for n in range(2 * order, len(values))
        ):
            hits.append(order)
    return hits


def digit_profile(records, key):
    result = []
    for record in records:
        if key not in record:
            continue
        value = record[key]
        result.append((
            record["B"],
            len(str(abs(int(sp.numer(value))))),
            len(str(abs(int(sp.denom(value))))),
            1 if value > 0 else -1 if value < 0 else 0,
        ))
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=20)
    parser.add_argument("--max-degree", type=int, default=3)
    parser.add_argument("--max-order", type=int, default=3)
    args = parser.parse_args()
    records = [audit(B) for B in range(5, args.max_B + 1)]
    for parity, parity_records in (
        ("odd", [r for r in records if r["B"] % 2]),
        ("even", [r for r in records if not r["B"] % 2]),
    ):
        keys = ["canonical_transversality_minor"]
        if parity == "even":
            keys.append("canonical_recovered_transversality_minor")
        for key in keys:
            exact = [(r["B"], r[key]) for r in parity_records]
            points = [(B, residue(value)) for B, value in exact]
            residues = [value for _, value in points]
            print({
                "parity": parity,
                "sequence": key,
                "samples": len(points),
                "digit_profile_B_num_den_sign": digit_profile(parity_records, key),
                "rational_holdout_hits": rational_holdout_search(
                    points, args.max_degree
                ),
                "constant_recurrence_holdout_hits": recurrence_holdout_search(
                    residues, args.max_order
                ),
                "interpretation": (
                    "no fit is a proof; a hit still needs an independent "
                    "degree or recurrence bound"
                ),
            }, flush=True)


if __name__ == "__main__":
    main()
