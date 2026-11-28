"""Exact upper bounds for boundary-certificate norms as A grows at B=1."""

from __future__ import annotations

from math import log
from random import Random

import sympy as sp

from curve_certificate_comparison import quotient_data
from dual_certificate_norm_scan import hnf_certificate
from rank_one_bad_prime_scan import orbit_family
from structured_curve_bezout_experiment import W, Z, integer_system


def run() -> None:
    rng = Random(20261127)
    for additive_degree in range(1, 9):
        monomials = tuple(
            Z**i * W**j
            for j in range(2)
            for i in range(additive_degree + 1)
        )
        worst = 0
        for _ in range(12):
            while True:
                coefficients = [rng.choice((-1, 0, 1)) for _ in monomials]
                if any(coefficients) and sp.gcd_list(coefficients) == 1:
                    break
            polynomial = sum(
                value * monomial
                for value, monomial in zip(coefficients, monomials)
            )
            family = orbit_family(
                polynomial,
                max_node=2,
                jet_count=additive_degree + 1,
                initial=3,
                ratio=2,
            )
            matrix, constant_row = integer_system(family, 0)
            data = quotient_data(matrix, constant_row)
            assert data is not None
            vector = hnf_certificate(
                matrix, constant_row, int(data["constant_index"])
            )
            expected = sp.zeros(matrix.rows, 1)
            expected[constant_row] = int(data["constant_index"])
            assert matrix * vector == expected
            worst = max(worst, max(abs(int(value)) for value in vector))
        print(
            f"A={additive_degree} samples=12 max-certified-linf={worst} "
            f"lognorm={log(max(1, worst)):.6f} "
            f"AlogA={additive_degree * log(max(1, additive_degree)):.6f}"
        )


if __name__ == "__main__":
    run()
