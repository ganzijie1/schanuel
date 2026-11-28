"""Shows that support matchings do not control Plucker coefficient rank."""

from __future__ import annotations

from itertools import combinations

import numpy as np
import sympy as sp
from scipy.optimize import linear_sum_assignment
from sympy.polys.matrices import DomainMatrix

from adjacent_ideal_span_scan import homogeneous_monomials
from degree_filtration_rank_scan import symbolic_matrix


def audit(ratio: int) -> dict[str, int | bool]:
    matrix, _, variables = symbolic_matrix(
        1, spectral_base=1, spectral_ratio=ratio
    )
    allowed = [
        monomial
        for monomial in homogeneous_monomials(variables, 4)
        if sp.Poly(monomial, *variables).degree(variables[1])
        + sp.Poly(monomial, *variables).degree(variables[3])
        >= 2
    ]
    rows = []
    for columns in combinations(range(matrix.cols), matrix.rows):
        minor = sp.Poly(
            matrix[:, columns].det(method="domain-ge"), *variables
        )
        rows.append(
            [minor.coeff_monomial(monomial) for monomial in allowed]
        )
    support = np.array(
        [[int(value != 0) for value in row] for row in rows], dtype=np.int8
    )
    selected_rows, selected_columns = linear_sum_assignment(1 - support)
    perfect = (
        int((1 - support)[selected_rows, selected_columns].sum()) == 0
        and len(set(selected_columns)) == len(allowed)
    )
    rank = DomainMatrix.from_list_sympy(
        len(rows), len(allowed), rows
    ).rank()
    return {
        "spectral_ratio": ratio,
        "support_has_perfect_matching": perfect,
        "coefficient_rank": rank,
        "flag_rank": len(allowed),
    }


if __name__ == "__main__":
    print(audit(1))
    print(audit(2))
