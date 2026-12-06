"""Check complementary Cauchy minors and their uniform cubic deficit."""

import itertools
import math

import sympy as sp


def log_minor(rows, columns):
    numerator = 0.0
    denominator = 0.0
    for position, i in enumerate(rows):
        for other in rows[position + 1 :]:
            numerator += math.log(2**other - 2**i)
    for position, j in enumerate(columns):
        for other in columns[position + 1 :]:
            numerator += math.log(3**other - 3**j)
    for i in rows:
        for j in columns:
            denominator += math.log(2**i * 3**j - 1)
    return numerator - denominator


def main():
    # Exact double-alternant audit for all complementary minors through M=6.
    for size in range(3, 7):
        matrix = sp.Matrix(
            size,
            size,
            lambda i, j: sp.Rational(1, 2 ** (i + 1) * 3 ** (j + 1) - 1),
        )
        order = size - 2
        for rows0 in itertools.combinations(range(size), order):
            for columns0 in itertools.combinations(range(size), order):
                rows = tuple(i + 1 for i in rows0)
                columns = tuple(j + 1 for j in columns0)
                exact = abs(matrix.extract(rows0, columns0).det())
                numerator = math.prod(
                    2**rows[j] - 2**rows[i]
                    for i in range(order)
                    for j in range(i + 1, order)
                ) * math.prod(
                    3**columns[j] - 3**columns[i]
                    for i in range(order)
                    for j in range(i + 1, order)
                )
                denominator = math.prod(
                    2**i * 3**j - 1 for i in rows for j in columns
                )
                assert exact == sp.Rational(numerator, denominator)

    threshold = math.log(6) / 6
    records = []
    for size in (8, 12, 16, 20, 30, 40):
        indices = tuple(range(1, size + 1))
        weights = {
            (i, j): math.log(2**i * 3**j - 1) for i in indices for j in indices
        }
        full_denominator = sum(weights.values())
        row_sums = {i: sum(weights[i, j] for j in indices) for i in indices}
        column_sums = {j: sum(weights[i, j] for i in indices) for j in indices}

        row_data = {}
        for omitted in itertools.combinations(indices, 2):
            selected = tuple(i for i in indices if i not in omitted)
            vandermonde = sum(
                math.log(2**selected[j] - 2**selected[i])
                for i in range(len(selected))
                for j in range(i + 1, len(selected))
            )
            row_data[omitted] = vandermonde

        column_data = {}
        for omitted in itertools.combinations(indices, 2):
            selected = tuple(j for j in indices if j not in omitted)
            vandermonde = sum(
                math.log(3**selected[j] - 3**selected[i])
                for i in range(len(selected))
                for j in range(i + 1, len(selected))
            )
            column_data[omitted] = vandermonde

        values = []
        for omitted_rows, row_vandermonde in row_data.items():
            for omitted_columns, column_vandermonde in column_data.items():
                denominator = full_denominator
                denominator -= sum(row_sums[i] for i in omitted_rows)
                denominator -= sum(column_sums[j] for j in omitted_columns)
                denominator += sum(
                    weights[i, j] for i in omitted_rows for j in omitted_columns
                )
                values.append(
                    (denominator - row_vandermonde - column_vandermonde) / size**3
                )
        records.append((size, min(values), max(values), threshold))

    assert records[-1][2] - records[-1][1] < 0.08
    assert abs((records[-1][1] + records[-1][2]) / 2 - threshold) < 0.08
    print("M, min and max complementary-minor deficit/M^3, limit:")
    for record in records:
        print(record)
    print("PASS: the two-column compound pays one uniform cubic Cauchy deficit")


if __name__ == "__main__":
    main()
