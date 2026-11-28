"""Exact quotient diagnostics for two independent near-return directions."""

import sympy as sp

from signed_return_packet import (
    certificate_data,
    coefficient_rank,
    primitive_integer_polynomial,
)
from two_flow_curve_quotient import (
    U,
    V,
    W,
    Z,
    invariant_derivatives,
    multiplier_basis,
    origin_vanishing_polynomial,
)


def two_direction_family(poly, first, second, radius, jet_count):
    derivatives = invariant_derivatives(poly, jet_count - 1)
    family = []
    for a in range(radius + 1):
        for b in range(radius + 1):
            if a == 0 and b == 0:
                continue
            m = a * first[0] + b * second[0]
            n = a * first[1] + b * second[1]
            linear_form = m * U + n * V
            rational_w = sp.Integer(2) ** m * sp.Integer(3) ** n
            for k, derivative in enumerate(derivatives):
                generator = primitive_integer_polynomial(
                    derivative.subs({Z: linear_form, W: rational_w})
                )
                family.append(((a, b, k), generator))
    return family


def run():
    first = (8, -5)
    second = (3, -2)
    assert abs(first[0] * second[1] - first[1] * second[0]) == 1
    curve = V**2 - U - 1
    for additive_degree, multiplicative_degree, order in ((2, 2, 5), (3, 2, 7)):
        poly = origin_vanishing_polynomial(
            additive_degree, multiplicative_degree, order, method="lll"
        )
        jets = min(order, additive_degree + 4)
        print(
            f"CASE A={additive_degree} B={multiplicative_degree} "
            f"T={order} K={jets}"
        )
        for radius in (1, 2):
            family = two_direction_family(poly, first, second, radius, jets)
            ambient_rank, _ = coefficient_rank(family)
            curve_rank, _ = coefficient_rank(family, curve)
            print(
                f"  radius={radius} generators={len(family)} "
                f"rank ambient/curve={ambient_rank}/{curve_rank}"
            )
            for v_degree in (0, 1):
                multipliers = multiplier_basis(0, v_degree)
                ambient = certificate_data(family, multipliers)
                quotient = certificate_data(family, multipliers, curve=curve)
                if ambient is None or quotient is None:
                    print(f"    mult V^0..{v_degree}: no quotient")
                    continue
                difference = quotient["log_covolume"] - ambient["log_covolume"]
                print(
                    f"    mult V^0..{v_degree}: "
                    f"logA={ambient['log_covolume']:.6f} "
                    f"logC={quotient['log_covolume']:.6f} "
                    f"log(C/A)={difference:.6f} "
                    f"smith A/C={ambient['log_smith_ratio']:.3f}/"
                    f"{quotient['log_smith_ratio']:.3f} "
                    f"gram A/C={ambient['log_gram_ratio']:.3f}/"
                    f"{quotient['log_gram_ratio']:.3f}"
                )


if __name__ == "__main__":
    run()
