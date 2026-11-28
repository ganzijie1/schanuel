#!/usr/bin/env python3
"""Regression checker for StableReesCokernelTail on p=(Y-X^2).

This is an exact integral check of the finite-window maps.  The all-degree
t-torsion statement comes from the explicit quotient isomorphism
Z[t,X,Y]/(Y-X^2) ~= Z[t,X], recorded in the accompanying contract.
No arbitrary-prime claim is made.
"""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_actual_rho_monic_product_subclass import monic_relation_window


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def coordinate_inclusion(old_labels, new_labels) -> sp.Matrix:
    new_index = {label: row for row, label in enumerate(new_labels)}
    result = sp.zeros(len(new_labels), len(old_labels))
    for column, label in enumerate(old_labels):
        result[new_index[label], column] = 1
    return result


def check_window(cutoff: int) -> dict[str, object]:
    old = monic_relation_window(cutoff)
    new = monic_relation_window(cutoff + 1)
    ambient, quotient, rho, drel, section, decomposition = old
    ambient_next, quotient_next, rho_next, drel_next, _, _ = new

    ambient_inclusion = coordinate_inclusion(ambient, ambient_next)
    quotient_inclusion = coordinate_inclusion(quotient, quotient_next)

    old_multipliers = list(range(drel.cols))
    new_multipliers = list(range(drel_next.cols))
    # monic_relation_window orders multipliers by the same weighted-monomial
    # rule as ambient monomials, so the old relation columns form a prefix.
    relation_inclusion = coordinate_inclusion(old_multipliers, new_multipliers)

    assert rho_next * ambient_inclusion == quotient_inclusion * rho
    assert ambient_inclusion * drel == drel_next * relation_inclusion
    assert rho * section == sp.eye(len(quotient))
    assert rho * drel == sp.zeros(len(quotient), drel.cols)
    assert abs(int(decomposition.det())) == 1

    transition_factors = smith_factors(quotient_inclusion)
    assert transition_factors == (1,) * len(quotient)
    assert quotient_inclusion.rank() == len(quotient)
    assert len(quotient_next) - quotient_inclusion.rank() == 1

    relation_factors = smith_factors(drel) if drel.cols else ()
    assert not relation_factors or set(relation_factors) == {1}
    bar_rho = rho * section
    assert smith_factors(bar_rho) == (1,) * len(quotient)

    coefficients = list(rho) + list(drel) + list(section) + list(quotient_inclusion)
    assert all(abs(int(value)) <= 1 for value in coefficients)

    return {
        "cutoff": cutoff,
        "ambient_rank": len(ambient),
        "quotient_rank": len(quotient),
        "relation_rank": drel.cols,
        "transition_cokernel_rank": 1,
        "transition_smith": transition_factors,
        "relation_smith_units": True,
        "unimodular_split": True,
        "coefficient_height_log": 0,
    }


def main() -> None:
    records = [check_window(cutoff) for cutoff in range(13)]
    certificate = {
        "instance": "Z[t,X,Y]/(Y-X^2), wt(X)=1, wt(Y)=2",
        "fixed_rees_presentation": True,
        "t_torsion_free_reason": "explicit isomorphism to Z[t,X]",
        "monic_principal_schreyer_length": 1,
        "checked_cutoffs": [0, 12],
        "window_records": records,
        "primitive_adjacent_transitions": True,
        "free_transition_cokernel": True,
        "smith_factors_all_units": True,
        "height_bound": "all emitted coefficients have absolute value <= 1",
        "arbitrary_prime_claimed": False,
        "actual_production_endpoint_claimed": False,
    }
    print(certificate)
    print("STABLE_REES_COKERNEL_TAIL_MONIC_INSTANCE=PASS")


if __name__ == "__main__":
    main()
