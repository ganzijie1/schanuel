"""Exact Smith--Plucker diagnostics for a signed near-return packet.

The packet consists of shifts (ell*m, ell*n), 1 <= ell <= packet_length,
and consecutive D-jets.  Rational powers caused by negative shifts are
cleared minimally and each generator is made primitive over Z.
"""

from functools import reduce
from math import gcd

import sympy as sp

from two_flow_curve_quotient import (
    U,
    V,
    W,
    Z,
    invariant_derivatives,
    macaulay_matrix,
    multiplier_basis,
    origin_vanishing_polynomial,
    quotient_data,
)


def lcm(left, right):
    return abs(left * right) // gcd(left, right) if left and right else 0


def primitive_integer_polynomial(expression):
    polynomial = sp.Poly(sp.expand(expression), U, V, domain=sp.QQ)
    denominator = reduce(
        lcm, (int(sp.denom(coefficient)) for coefficient in polynomial.coeffs()), 1
    )
    integral = sp.Poly(polynomial.as_expr() * denominator, U, V, domain=sp.ZZ)
    content = reduce(gcd, (abs(int(c)) for c in integral.coeffs() if c), 0)
    return sp.Poly(integral.as_expr() / content, U, V, domain=sp.ZZ)


def signed_packet_family_from_multiples(poly, base_m, base_n, multiples, jet_count):
    derivatives = invariant_derivatives(poly, jet_count - 1)
    family = []
    for ell in multiples:
        m = ell * base_m
        n = ell * base_n
        rational_w = sp.Integer(2) ** m * sp.Integer(3) ** n
        linear_form = m * U + n * V
        for k, derivative in enumerate(derivatives):
            generator = primitive_integer_polynomial(
                derivative.subs({Z: linear_form, W: rational_w})
            )
            family.append(((ell, k), generator))
    return family


def signed_packet_family(
    poly, base_m, base_n, packet_length, jet_count, symmetric=False
):
    multiples = list(range(1, packet_length + 1))
    if symmetric:
        multiples = list(range(-packet_length, 0)) + multiples
    return signed_packet_family_from_multiples(
        poly, base_m, base_n, multiples, jet_count
    )


def coefficient_rank(family, curve=None):
    expressions = []
    monomials = set()
    for _, generator in family:
        expression = generator.as_expr()
        if curve is not None:
            expression = sp.rem(sp.Poly(expression, V), sp.Poly(curve, V)).as_expr()
        polynomial = sp.Poly(expression, U, V)
        data = dict(polynomial.terms())
        expressions.append(data)
        monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    matrix = sp.Matrix(
        [[data.get(monomial, 0) for data in expressions] for monomial in ordered]
    )
    return matrix.rank(), matrix.shape


def certificate_data(family, multipliers, curve=None):
    try:
        matrix, constant = macaulay_matrix(family, multipliers, curve=curve)
    except ValueError as error:
        if "constant monomial" in str(error):
            return None
        raise
    return quotient_data(matrix, constant)


def diagnostic(poly, base_pair, packet_lengths, jet_counts, curve):
    base_m, base_n = base_pair
    degree_z = sp.degree(poly, Z)
    print(
        f"SIGNED PACKET base={base_pair} degZ={degree_z} degW={sp.degree(poly, W)}"
    )
    for packet_length in packet_lengths:
        for jet_count in jet_counts:
            family = signed_packet_family(
                poly, base_m, base_n, packet_length, jet_count
            )
            ambient_rank, ambient_shape = coefficient_rank(family)
            curve_rank, curve_shape = coefficient_rank(family, curve)
            assert ambient_rank <= degree_z + 1
            print(
                f"  L={packet_length} K={jet_count} generators={len(family)} "
                f"rank={ambient_rank}/{curve_rank} "
                f"shape={ambient_shape}/{curve_shape}"
            )
            for v_degree in (1, 2, 3):
                multipliers = multiplier_basis(0, v_degree)
                ambient_q = certificate_data(family, multipliers)
                curve_q = certificate_data(family, multipliers, curve=curve)
                if ambient_q is None or curve_q is None:
                    quotient_text = "no rank-one certificate quotient"
                else:
                    difference = (
                        curve_q["log_covolume"] - ambient_q["log_covolume"]
                    )
                    quotient_text = (
                        f"logA={ambient_q['log_covolume']:.6f} "
                        f"logC={curve_q['log_covolume']:.6f} "
                        f"log(C/A)={difference:.6f}"
                    )
                print(f"    mult V^0..{v_degree}: {quotient_text}")


def main():
    curve = V**2 - U - 1
    cases = [
        (3, 2, 7),
        (4, 3, 12),
    ]
    for additive_degree, multiplicative_degree, order in cases:
        poly = origin_vanishing_polynomial(
            additive_degree, multiplicative_degree, order, method="lll"
        )
        diagnostic(
            poly,
            base_pair=(8, -5),
            packet_lengths=(1, 2, 3),
            jet_counts=(2, 4, min(order, 8)),
            curve=curve,
        )


if __name__ == "__main__":
    main()
