"""Separate orbit bad primes from rank-one boundary factorials.

The curve is U=V^2-1.  We vary the integral orbit W=c*r^m and exhaust all
primitive coefficient vectors in {-1,0,1} for small bidegrees.  The output is
diagnostic: it records adjacent Smith indices, not a general divisibility
theorem.
"""

from __future__ import annotations

from functools import reduce
from itertools import product
from math import gcd
from random import Random

import sympy as sp

from curve_certificate_comparison import quotient_data
from structured_curve_bezout_experiment import (
    U,
    V,
    W,
    Z,
    integer_system,
    invariant_derivative,
    reduce_curve,
)


def orbit_family(poly, max_node: int, jet_count: int, initial: int, ratio: int):
    derivatives = [poly]
    for _ in range(jet_count - 1):
        derivatives.append(sp.expand(invariant_derivative(derivatives[-1])))
    return [
        (
            (node, order),
            reduce_curve(
                derivatives[order].subs(
                    {Z: node * U + V, W: initial * ratio**node}
                )
            ),
        )
        for node in range(max_node + 1)
        for order in range(jet_count)
    ]


def primitive_polynomials(additive_degree: int):
    monomials = [
        Z**i * W**j for j in range(2) for i in range(additive_degree + 1)
    ]
    for coefficients in product((-1, 0, 1), repeat=len(monomials)):
        if not any(coefficients):
            continue
        if reduce(gcd, (abs(value) for value in coefficients), 0) != 1:
            continue
        if next(value for value in coefficients if value) < 0:
            continue
        yield sum(
            value * monomial for value, monomial in zip(coefficients, monomials)
        )


def index_set(additive_degree: int, initial: int, ratio: int) -> set[int]:
    result = set()
    for polynomial in primitive_polynomials(additive_degree):
        family = orbit_family(
            polynomial,
            max_node=2,
            jet_count=additive_degree + 1,
            initial=initial,
            ratio=ratio,
        )
        matrix, constant_row = integer_system(family, 0)
        data = quotient_data(matrix, constant_row)
        assert data is not None
        result.add(int(data["constant_index"]))
    return result


def sampled_index_set(
    additive_degree: int, initial: int, ratio: int, sample_count: int
) -> set[int]:
    rng = Random(20261125 + 100 * additive_degree + 10 * initial + ratio)
    monomials = [
        Z**i * W**j for j in range(2) for i in range(additive_degree + 1)
    ]
    result = set()
    checked = 0
    while checked < sample_count:
        coefficients = [rng.randint(-2, 2) for _ in monomials]
        if not any(coefficients):
            continue
        if reduce(gcd, (abs(value) for value in coefficients), 0) != 1:
            continue
        polynomial = sum(
            value * monomial for value, monomial in zip(coefficients, monomials)
        )
        family = orbit_family(
            polynomial,
            max_node=2,
            jet_count=additive_degree + 1,
            initial=initial,
            ratio=ratio,
        )
        matrix, constant_row = integer_system(family, 0)
        data = quotient_data(matrix, constant_row)
        assert data is not None
        result.add(int(data["constant_index"]))
        checked += 1
    return result


def prime_valuations(value: int) -> dict[int, int]:
    return {int(p): int(e) for p, e in sp.factorint(value).items()}


def run() -> None:
    cases = (
        (1, 1, 2),
        (1, 2, 2),
        (1, 3, 2),
        (1, 5, 2),
        (1, 3, 3),
        (2, 1, 2),
        (2, 3, 2),
    )
    for additive_degree, initial, ratio in cases:
        indices = index_set(additive_degree, initial, ratio)
        valuations = {
            prime: max(prime_valuations(index).get(prime, 0) for index in indices)
            for prime in sorted(
                set().union(*(prime_valuations(index) for index in indices))
            )
        }
        print(
            f"A={additive_degree} initial={initial} ratio={ratio}: "
            f"indices={sorted(indices)} max-valuations={valuations}"
        )

    for initial in (1, 3):
        indices = sampled_index_set(3, initial, 2, sample_count=300)
        print(f"A=3 sample initial={initial} ratio=2: indices={sorted(indices)}")
        assert all((initial * sp.factorial(3)) % index == 0 for index in indices)


if __name__ == "__main__":
    run()
