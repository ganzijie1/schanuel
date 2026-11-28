"""Smith saturation of structured full-reconstruction orbit minors.

Each maximal minor is kept with its natural integral normalization.  Only the
single content common to the whole Plucker packet is removed; normalizing the
minors one by one would change the lattice and gives a false saturation test.
"""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import gcd

import sympy as sp

from curve_certificate_comparison import quotient_data
from orbit_evaluation_minor_gcd import U, node_blocks


def coefficient_content(polynomials: list[sp.Poly]) -> int:
    coefficients = (
        abs(int(coefficient))
        for polynomial in polynomials
        for coefficient in polynomial.all_coeffs()
    )
    return reduce(gcd, coefficients, 0)


def structured_index(additive_degree: int, max_node: int) -> tuple[int, int]:
    """Return the constant-coordinate index and removed global content."""
    blocks = node_blocks(additive_degree, 1, max_node)
    determinants = []
    for first, second in combinations(range(max_node + 1), 2):
        square = sp.Matrix.vstack(blocks[first], blocks[second])
        determinants.append(sp.Poly(sp.expand(square.det()), U, domain=sp.ZZ))

    content = coefficient_content(determinants)
    assert content > 0
    primitive_packet = [
        sp.Poly(polynomial.as_expr() / content, U, domain=sp.ZZ)
        for polynomial in determinants
    ]
    degree = max(polynomial.degree() for polynomial in primitive_packet)

    columns = []
    for polynomial in primitive_packet:
        for shift in range(degree + 1):
            shifted = sp.Poly(U**shift * polynomial.as_expr(), U, domain=sp.ZZ)
            columns.append(
                [int(shifted.nth(power)) for power in range(2 * degree + 1)]
            )
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
    data = quotient_data(matrix, 0)
    assert data is not None
    return int(data["constant_index"]), content


def run() -> None:
    expected = {
        (1, 2): 1,
        (1, 3): 1,
        (2, 2): 55778,
        (2, 3): 2,
        (3, 2): 13861705602912853708476,
        (3, 3): 36,
    }
    for parameters, target in expected.items():
        index, content = structured_index(*parameters)
        print(
            f"A={parameters[0]} nodes=0..{parameters[1]}: "
            f"global-content={content} constant-index={index}"
        )
        assert index == target


if __name__ == "__main__":
    run()
