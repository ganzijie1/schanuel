"""Calibrates local weak-Popov reduction on the symbolic A=1 map."""

from __future__ import annotations

from itertools import combinations

import numpy as np
import sympy as sp

from adjacent_ideal_span_scan import homogeneous_monomials
from degree_filtration_rank_scan import symbolic_matrix
from local_series_row_reducer import LocalSeriesRowReducer


MODULUS = 1_000_003
PRECISION = 40


def run(center: int) -> dict[str, int | dict[int, int]]:
    q = sp.symbols("q")
    matrix, _, variables = symbolic_matrix(
        1, spectral_base=1, spectral_ratio=q
    )
    allowed = []
    for monomial in homogeneous_monomials(variables, 4):
        polynomial = sp.Poly(monomial, *variables)
        if polynomial.degree(variables[1]) + polynomial.degree(variables[3]) >= 2:
            allowed.append(monomial)

    reducer = LocalSeriesRowReducer(len(allowed), PRECISION, MODULUS)
    local = sp.symbols("e")
    for columns in combinations(range(matrix.cols), matrix.rows):
        minor = sp.Poly(matrix[:, columns].det(method="domain-ge"), *variables)
        row = np.zeros((len(allowed), PRECISION), dtype=np.int64)
        for index, monomial in enumerate(allowed):
            coefficient = sp.Poly(
                sp.expand(minor.coeff_monomial(monomial).subs(q, center + local)),
                local,
                modulus=MODULUS,
            )
            for (degree,), value in coefficient.terms():
                row[index, degree] = int(value) % MODULUS
        reducer.add(row)
    return {
        "center": center,
        "rank": reducer.rank,
        "valuation": reducer.determinant_valuation or 0,
        "histogram": reducer.valuation_histogram(),
    }


if __name__ == "__main__":
    print(run(0))
    print(run(1))
