"""Smith indices along high-order arcs approaching the degree-zero stratum."""

from __future__ import annotations

import sympy as sp

from curve_certificate_comparison import quotient_data
from rank_one_bad_prime_scan import orbit_family
from structured_curve_bezout_experiment import W, Z, integer_system


def scan() -> None:
    for additive_degree in range(2, 7):
        for prime in (2, 3, 5):
            rows = []
            for spectral_top in (0, 1):
                values = []
                for exponent in (1, 2, 4, 8):
                    polynomial = (
                        1
                        + 2 * W
                        + prime**exponent
                        * Z**additive_degree
                        * W**spectral_top
                    )
                    family = orbit_family(
                        polynomial,
                        max_node=2,
                        jet_count=additive_degree + 1,
                        initial=3,
                        ratio=2,
                    )
                    matrix, constant = integer_system(family, 0)
                    data = quotient_data(matrix, constant)
                    assert data is not None
                    index = int(data["constant_index"])
                    values.append(
                        (exponent, index, int(sp.factorint(index).get(prime, 0)))
                    )
                assert len({index for _, index, _ in values}) == 1
                rows.append((spectral_top, values))
            print(f"A={additive_degree} p={prime} {rows}")


if __name__ == "__main__":
    scan()

