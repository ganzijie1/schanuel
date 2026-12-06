#!/usr/bin/env python3
"""Exact finite-field audit of the two raw Q=7, p=59 weight branches."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp
from flint import fmpz_mod_ctx, fmpz_mod_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


base = load("division_rank", "check-primitive-eisenstein-division-rank.py")
profiles = load("profiles", "check-q5-residual-distribution.py")


def determinant_mod(rows, modulus):
    return int(
        fmpz_mod_mat(
            [[value % modulus for value in row] for row in rows],
            fmpz_mod_ctx(modulus),
        ).det()
    )


def branch_values():
    prime, size, precision = 59, 48, 3
    modulus = prime**precision
    packets = [
        base.packet_polynomial(7, torsion)
        for torsion in base.TWO_TORSION_X
    ]
    coefficients = profiles.polynomial_coefficients(
        packets[1] * packets[2], modulus
    )
    maximum_weight = 32 + 58 * 58 + 6 * (size - 1)
    rows, _ = profiles.derivative_rows(
        prime, precision, maximum_weight // 2 - 1
    )

    result = {}
    for start in (4, 32):
        values = []
        for parameter in range(prime):
            weight = start + 58 * parameter
            raw = [
                profiles.monic_remainder(
                    rows[weight // 2 - 1 + 3 * row],
                    coefficients,
                    modulus,
                )
                for row in range(size)
            ]
            divided = raw[:29]
            for row in range(19):
                divided.append(
                    [
                        ((raw[29 + row][column] + 64 * raw[row][column])
                         % modulus) // prime
                        for column in range(size)
                    ]
                )
            determinant = determinant_mod(divided, modulus)
            assert determinant % prime == 0
            values.append(determinant // prime % prime)
        result[start] = values
    return result


def interpolation_polynomial(values, variable, prime):
    # 1-(X-a)^(p-1) is the delta function at a on F_p.
    expression = sum(
        value * (1 - (variable - point) ** (prime - 1))
        for point, value in enumerate(values)
    )
    return sp.Poly(expression, variable, modulus=prime)


def main():
    prime = 59
    variable = sp.symbols("s")
    values = branch_values()
    f4 = interpolation_polynomial(values[4], variable, prime)
    f32 = interpolation_polynomial(values[32], variable, prime)

    assert [i for i, value in enumerate(values[4]) if value == 0] == [55]
    assert [i for i, value in enumerate(values[32]) if value == 0] == [52]
    assert sp.gcd(f4, f32).degree() == 0
    direct_resultant = int(
        sp.resultant(f4.as_expr(), f32.as_expr(), variable)
    ) % prime
    assert direct_resultant == 58

    reflected = sp.Poly(
        f32.as_expr().subs(variable, 48 - variable),
        variable,
        modulus=prime,
    )
    reflected_gcd = sp.gcd(f4, reflected).monic()
    assert reflected_gcd == sp.Poly(variable + 4, variable, modulus=prime)
    derivative_f4 = int(f4.diff().eval(55)) % prime
    derivative_reflected = int(reflected.diff().eval(55)) % prime
    assert derivative_f4 == 11
    assert derivative_reflected == 20
    assert sp.gcd(
        sp.div(f4, reflected_gcd)[0],
        sp.div(reflected, reflected_gcd)[0],
    ).degree() == 0

    affine_constant_multiples = []
    for slope in range(1, prime):
        for intercept in range(prime):
            ratios = []
            compatible = True
            for parameter in range(prime):
                left = values[4][parameter]
                right = values[32][
                    (slope * parameter + intercept) % prime
                ]
                if left == 0 or right == 0:
                    if left != right:
                        compatible = False
                        break
                else:
                    ratios.append(right * pow(left, -1, prime) % prime)
            if compatible and len(set(ratios)) == 1:
                affine_constant_multiples.append(
                    (slope, intercept, ratios[0])
                )
    assert affine_constant_multiples == []

    print("direct gcd: 1")
    print(f"direct resultant mod 59: {direct_resultant}")
    print("raw roots: branch 4 -> 55, branch 32 -> 52")
    print("after s -> 48-s, gcd: s+4 (one simple common factor)")
    print("derivatives at reflected root: 11 and 20=-39 mod 59")
    print("affine reparameterizations giving a constant multiple: none")


if __name__ == "__main__":
    main()
