"""Exact Smith--Gram monotonicity scans in a fixed model curve quotient."""

from __future__ import annotations

from functools import reduce
from itertools import product
from math import gcd
from math import factorial
from math import log

import sympy as sp

from curve_certificate_comparison import quotient_data
from structured_curve_bezout_experiment import Z, W, integer_system, jet_family
from two_flow_curve_quotient import origin_vanishing_polynomial


def log_covolume(data: dict[str, object]) -> float:
    value = data["covolume_squared"]
    return 0.5 * (log(int(sp.numer(value))) - log(int(sp.denom(value))))


def growing_nodes() -> None:
    polynomial = 1 + 2 * Z + 3 * W + Z * W
    previous = float("inf")
    for max_node in range(1, 11):
        family = jet_family(polynomial, range(max_node + 1), range(2))
        matrix, constant_row = integer_system(family, 0)
        data = quotient_data(matrix, constant_row)
        assert data is not None and data["constant_index"] == 1
        current = log_covolume(data)
        assert current <= previous + 1e-10
        previous = current
        print(f"m=0..{max_node}: index=1 logcovol={current:.6f}")


def origin_filtered() -> None:
    cases = ((2, 1, 3), (3, 1, 5), (2, 2, 5))
    for additive_degree, multiplicative_degree, order in cases:
        polynomial = origin_vanishing_polynomial(
            additive_degree, multiplicative_degree, order, method="lll"
        )
        previous = float("inf")
        for max_node in range(2, 6):
            family = jet_family(polynomial, range(max_node + 1), range(min(order, 4)))
            matrix, constant_row = integer_system(family, 0)
            data = quotient_data(matrix, constant_row)
            assert data is not None
            current = log_covolume(data)
            assert current <= previous + 1e-10
            previous = current
        print(
            f"origin A={additive_degree} B={multiplicative_degree} order={order}: "
            f"final index={data['constant_index']} logcovol={previous:.6f}"
        )


def exhaustive_primitive_coefficients() -> None:
    for additive_degree, multiplicative_degree, max_node, count in (
        (1, 1, 2, 2),
        (2, 1, 2, 3),
    ):
        monomials = [
            Z**i * W**j
            for j in range(multiplicative_degree + 1)
            for i in range(additive_degree + 1)
        ]
        best = (-float("inf"), None)
        indices = set()
        checked = 0
        for coefficients in product((-1, 0, 1), repeat=len(monomials)):
            if not any(coefficients):
                continue
            if reduce(gcd, (abs(value) for value in coefficients), 0) != 1:
                continue
            if next(value for value in coefficients if value) < 0:
                continue
            polynomial = sum(
                value * monomial for value, monomial in zip(coefficients, monomials)
            )
            family = jet_family(polynomial, range(max_node + 1), range(count))
            matrix, constant_row = integer_system(family, 0)
            data = quotient_data(matrix, constant_row)
            assert data is not None
            current = log_covolume(data)
            index = int(data["constant_index"])
            indices.add(index)
            checked += 1
            if current > best[0]:
                best = (current, polynomial)
        print(
            f"exhaustive A={additive_degree} B={multiplicative_degree}: "
            f"checked={checked} indices={sorted(indices)} "
            f"bestlog={best[0]:.6f} P={best[1]}"
        )
        assert best[0] < 0
        # The orbit starts at W=3, so prime 3 is a fixed bad-fiber factor.
        # Record rather than erase it: the pure factorial divisibility claim
        # is already false for A=1, where index 3 occurs.
        structural_factor = 3 ** (additive_degree + 1) * factorial(
            additive_degree + 1
        )
        assert all(structural_factor % index == 0 for index in indices)


if __name__ == "__main__":
    growing_nodes()
    origin_filtered()
    exhaustive_primitive_coefficients()
