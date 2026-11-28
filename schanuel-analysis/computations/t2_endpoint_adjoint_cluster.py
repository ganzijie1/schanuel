"""Exact adjoint-cluster audit for the true T2 bottom endpoint.

The bottom two-covector has 21 nonzero Plucker coordinates.  This checker
uses the raw-solve-calibrated mode transfers and proves two facts which do
not rely on a finite scan in B:

* the support graph of the e=6 second compound is strongly connected, and
  the 21 bottom coordinates reach all 45 coordinates in one graph step;
* on the actual bottom ray t=B-1, the first transported covector has 44
  uniformly nonzero coordinates for t>=8, and the sole missing coordinate
  (0,1) is uniformly opened by the following e=8 step.

The latter assertions use positivity of every coefficient after t=x+8.
They are polynomial certificates on the whole half-line, not interpolation.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_bottom_plucker_content import induced_covectors
from t2_corrected_mode_spectral import calibrated_data, corrected_step
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


PAIRS = list(combinations(range(10), 2))


def raw_step(mode_step: sp.Matrix, color) -> sp.Matrix:
    """Raw coefficient transfer at a fixed colour.

    The exact conjugacy is X_j(e)=D_j^-1 M_e D_j.  Diagonal conjugacy does
    not alter compound support, but it is retained for the endpoint orbit.
    """
    gauge = diagonal_powers(color, UPPER_COL_J)
    return gauge.inv() * mode_step * gauge


def compound_support(matrix: sp.Matrix) -> list[set[int]]:
    edges = [set() for _ in PAIRS]
    for source_index, source in enumerate(PAIRS):
        for target_index, target in enumerate(PAIRS):
            # If p is a row Plucker vector, p'_target is the sum of
            # p_source det(matrix[source,target]).
            if matrix.extract(source, target).det() != 0:
                edges[source_index].add(target_index)
    return edges


def reachable(edges: list[set[int]], starts: set[int]) -> set[int]:
    result = set(starts)
    frontier = set(starts)
    while frontier:
        following = set().union(*(edges[index] for index in frontier)) - result
        result.update(following)
        frontier = following
    return result


def shifted_one_sign(polynomial, variable, lower_bound: int) -> int:
    """Return the strict sign certified by translation, or raise."""
    x = sp.symbols("x", nonnegative=True)
    shifted = sp.Poly(
        sp.expand(polynomial.subs(variable, x + lower_bound)), x, domain=sp.QQ
    )
    coefficients = shifted.all_coeffs()
    if all(value > 0 for value in coefficients):
        return 1
    if all(value < 0 for value in coefficients):
        return -1
    raise AssertionError("translated polynomial has mixed coefficient signs")


def plucker_coordinates(covectors: sp.Matrix) -> list[sp.Expr]:
    return [
        sp.cancel(covectors.extract((0, 1), pair).det()) for pair in PAIRS
    ]


def main() -> None:
    t = sp.symbols("t", positive=True, integer=True)
    upper, graph = calibrated_data()
    mode6 = corrected_step(upper, graph, 6)
    mode8 = corrected_step(upper, graph, 8)

    bottom = induced_covectors(t)
    bottom_coordinates = plucker_coordinates(bottom)
    bottom_support = {
        index for index, value in enumerate(bottom_coordinates) if value != 0
    }
    assert len(bottom_support) == 21

    # Coordinate-cluster obstruction.  It is exact over Q because mode6 is
    # an exact rational matrix.  Colour conjugacy is diagonal and therefore
    # preserves this zero pattern for every admissible colour.
    edges = compound_support(mode6)
    one_step_union = set().union(*(edges[index] for index in bottom_support))
    assert len(one_step_union) == 45
    assert sum(map(len, edges)) == 1897
    assert all(len(reachable(edges, {index})) == 45 for index in range(45))

    # Actual bottom adjoint orbit.  The final regular forward step is
    # X_(t-1)(6), and the preceding one is X_(t-2)(8).
    first_covectors = (
        bottom * raw_step(mode6, t - 1)
    ).applyfunc(sp.cancel)
    first_coordinates = plucker_coordinates(first_covectors)
    first_zero_pairs = [
        PAIRS[index] for index, value in enumerate(first_coordinates) if value == 0
    ]
    assert first_zero_pairs == [(0, 1)]

    first_signs = {}
    for pair, value in zip(PAIRS, first_coordinates):
        if value == 0:
            continue
        numerator = sp.fraction(value)[0]
        first_signs[pair] = shifted_one_sign(numerator, t, 8)
    assert len(first_signs) == 44

    second_covectors = (
        first_covectors * raw_step(mode8, t - 2)
    ).applyfunc(sp.cancel)
    opened = sp.factor(second_covectors[:, (0, 1)].det())
    assert opened != 0
    opened_numerator = sp.fraction(sp.cancel(opened))[0]
    opened_sign = shifted_one_sign(opened_numerator, t, 8)
    assert opened_sign == -1

    expected_opened = sp.factor(
        -32
        * (86 * t + 193)
        * (
            62742735 * t**6
            + 50497015662 * t**5
            + 6712207378389 * t**4
            - 37081477527006 * t**3
            + 220021696659492 * t**2
            - 639851067534296 * t
            + 586915377936216
        )
        / (38919016528821 * (t - 2) ** 4 * (t - 1) ** 6)
    )
    assert sp.factor(opened - expected_opened) == 0

    print({
        "bottom_nonzero_plucker_coordinates": len(bottom_support),
        "mode6_compound_nonzero_entries": sum(map(len, edges)),
        "mode6_compound_support_strongly_connected": True,
        "bottom_cluster_one_step_coordinate_closure": len(one_step_union),
        "first_actual_adjoint_nonzero_coordinates_for_t_ge_8": 44,
        "first_actual_adjoint_unique_zero": first_zero_pairs[0],
        "second_actual_adjoint_opens_unique_zero_for_t_ge_8": True,
        "opened_coordinate_sign": opened_sign,
        "two_slice_union_support_for_t_ge_8": 45,
        "all_B_endpoint_pairing_nonzero_proved": False,
    })


if __name__ == "__main__":
    main()
