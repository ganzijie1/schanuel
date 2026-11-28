"""Small exact charts for the distributed spectral-selector matrix."""

from itertools import combinations
from math import factorial

import sympy as sp


U, N = sp.symbols("U N")


def selector_matrix(additive_degree, spectral_degree, node_count, jet_count):
    rows = []
    for color in range(spectral_degree + 1):
        for derivative in range(additive_degree + 1):
            row = []
            for node in range(node_count):
                truncated_translation = sum(
                    (node * U * N) ** order / factorial(order)
                    for order in range(additive_degree + 1)
                )
                for jet in range(jet_count):
                    expression = sp.expand(
                        2 ** (node * color)
                        * truncated_translation
                        * (color + N) ** jet
                    )
                    row.append(expression.coeff(N, derivative))
            rows.append(row)
    return sp.Matrix(rows)


def square_determinant(additive_degree, spectral_degree, node_count, jet_count):
    matrix = selector_matrix(
        additive_degree, spectral_degree, node_count, jet_count
    )
    assert matrix.rows == matrix.cols
    determinant = sp.polys.matrices.DomainMatrix.from_Matrix(matrix).det().as_expr()
    result = {
        "A": additive_degree,
        "B": spectral_degree,
        "L": node_count,
        "K": jet_count,
        "determinant": sp.factor(determinant),
    }
    print(result, flush=True)
    return result


def first_two_minor_gcd(additive_degree, spectral_degree, node_count, jet_count):
    matrix = selector_matrix(
        additive_degree, spectral_degree, node_count, jet_count
    )
    nonzero = []
    for columns in combinations(range(matrix.cols), matrix.rows):
        determinant = sp.Poly(matrix[:, columns].det(), U, domain=sp.QQ)
        if determinant.is_zero:
            continue
        nonzero.append((columns, determinant))
        if len(nonzero) == 2:
            break
    assert len(nonzero) == 2
    common = sp.gcd(nonzero[0][1], nonzero[1][1])
    assert common.degree() == 0

    def labels(columns):
        return [(column // jet_count, column % jet_count) for column in columns]

    result = {
        "A": additive_degree,
        "B": spectral_degree,
        "L": node_count,
        "K": jet_count,
        "chart_1": labels(nonzero[0][0]),
        "chart_2": labels(nonzero[1][0]),
        "gcd": common.monic().as_expr(),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for case in [
        (1, 1, 2, 2),
        (2, 1, 2, 3),
        (2, 2, 3, 3),
        (3, 2, 2, 6),
        (3, 2, 3, 4),
    ]:
        square_determinant(*case)
    for case in [
        (1, 1, 3, 2),
        (2, 1, 3, 3),
        (2, 2, 4, 3),
    ]:
        first_two_minor_gcd(*case)
