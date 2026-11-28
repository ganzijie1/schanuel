"""Exact adjacent Mahler transfers for the exponential perfect system."""

from math import factorial

import sympy as sp


Z = sp.symbols("z")


def type_i_vector(profile: tuple[int, ...], normalize_component: int):
    labels = [
        (component, degree)
        for component, bound in enumerate(profile)
        for degree in range(bound)
    ]
    order = sum(profile) - 1
    constraints = sp.Matrix(
        [
            [
                factorial(k) // factorial(k - degree) * component ** (k - degree)
                if degree <= k
                else 0
                for component, degree in labels
            ]
            for k in range(order)
        ]
    )
    kernel = constraints.nullspace()
    assert len(kernel) == 1
    vector = kernel[0]
    target = labels.index(
        (normalize_component, profile[normalize_component] - 1)
    )
    vector /= vector[target]
    polynomials = []
    cursor = 0
    for bound in profile:
        polynomials.append(
            sp.expand(sum(vector[cursor + degree] * Z**degree for degree in range(bound)))
        )
        cursor += bound
    return polynomials


def mahler_matrix(base_profile: tuple[int, ...]):
    rows = []
    for row in range(len(base_profile)):
        profile = list(base_profile)
        profile[row] += 1
        rows.append(type_i_vector(tuple(profile), row))
    return sp.Matrix(rows)


def common_denominator(expressions):
    result = 1
    for expression in expressions:
        polynomial = sp.Poly(sp.cancel(expression), Z)
        for coefficient in polynomial.all_coeffs():
            result = sp.ilcm(result, int(sp.denom(coefficient)))
    return int(result)


def spectral_weight(profile: tuple[int, ...], component: int):
    return factorial(profile[component]) * sp.prod(
        (component - other) ** profile[other]
        for other in range(len(profile))
        if other != component
    )


def audit(base_profile: tuple[int, ...], changed: int = 0):
    adjacent = list(base_profile)
    adjacent[changed] += 1
    old = mahler_matrix(base_profile)
    new = mahler_matrix(tuple(adjacent))
    transfer = new * old.inv()
    transfer = transfer.applyfunc(sp.cancel)
    assert sp.expand(transfer.det()) == Z
    permutation = [changed] + [index for index in range(len(base_profile)) if index != changed]
    permuted = transfer.extract(permutation, permutation)
    lower = permuted[1:, 1:]
    assert lower == sp.eye(len(base_profile) - 1)
    beta = permuted[0, 1:]
    gamma = permuted[1:, 0]
    assert sp.expand(permuted[0, 0] - Z - (beta * gamma)[0]) == 0
    weights = sp.diag(
        *(spectral_weight(base_profile, component) for component in range(len(base_profile)))
    )
    balanced = (weights.inv() * transfer * weights).applyfunc(sp.cancel)
    for row in range(len(base_profile)):
        for column in range(len(base_profile)):
            if row == changed and column == changed:
                expected = Z + sum(
                    sp.Rational(base_profile[other], other - changed)
                    for other in range(len(base_profile))
                    if other != changed
                )
            elif row == changed:
                expected = sp.Rational(base_profile[column], changed - column)
            elif column == changed:
                expected = -1
            else:
                expected = int(row == column)
            assert balanced[row, column] == expected
    denominator = common_denominator(list(beta) + list(gamma))
    result = {
        "profile": base_profile,
        "changed": changed,
        "shear_denominator": denominator,
        "balanced_transfer": balanced,
        "transfer": transfer,
    }
    print(result, flush=True)
    return result


def audit_equal_profile_formula(spectral_degree: int, profile_size: int):
    profile = (profile_size,) * (spectral_degree + 1)
    node_derivatives = [
        sp.prod(index - other for other in range(spectral_degree + 1) if other != index)
        for index in range(spectral_degree + 1)
    ]
    for changed in range(spectral_degree + 1):
        transfer = audit(profile, changed)["transfer"]
        for other in range(spectral_degree + 1):
            if other == changed:
                continue
            expected_gamma = -sp.Rational(
                node_derivatives[other], node_derivatives[changed]
            ) ** profile_size
            expected_beta = (
                sp.Rational(profile_size, changed - other)
                * sp.Rational(
                    node_derivatives[changed], node_derivatives[other]
                )
                ** profile_size
            )
            assert transfer[other, changed] == expected_gamma
            assert transfer[changed, other] == expected_beta
            assert sp.cancel(expected_beta * expected_gamma) == sp.Rational(
                profile_size, other - changed
            )


if __name__ == "__main__":
    cases = [
        (1, 1),
        (2, 1),
        (2, 2),
        (3, 2),
        (1, 1, 1),
        (2, 1, 1),
        (2, 2, 1),
        (2, 2, 2),
    ]
    for case in cases:
        for coordinate in range(len(case)):
            audit(case, coordinate)
    for degree in range(1, 3):
        for size in range(1, 4):
            audit_equal_profile_formula(degree, size)
