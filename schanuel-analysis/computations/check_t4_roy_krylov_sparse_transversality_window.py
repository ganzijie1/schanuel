#!/usr/bin/env python3
"""Checks the Roy--Krylov sparse-transversality window audit."""

from fractions import Fraction

import sympy as sp


Q = Fraction


def check_active_window():
    u = Q(27, 20)
    rho = Q(3, 5)
    capacity = 2 * u - 1
    gain = u + rho
    assert capacity == Q(17, 10)
    assert gain == Q(39, 20)
    assert capacity < gain
    assert rho > u - 1


def check_projective_threshold():
    # In P^(L-1), X of dimension d and a linear short space of codimension C
    # have intersection dimension at least d-C when this is nonnegative.
    samples = (
        (100, 30, 29),
        (100, 30, 30),
        (100, 30, 44),
        (57, 11, 20),
    )
    for L, C, d in samples:
        ambient = L - 1
        short_dimension = L - C - 1
        expected_lower = d + short_dimension - ambient
        assert expected_lower == d - C
        if d >= C:
            assert expected_lower >= 0


def check_reparametrization_invariance():
    # E(Gx)=EP after P=Gx: an invertible basis change does not rotate the set
    # of actual short polynomials.
    E = sp.Matrix([[1, 2, 0], [0, 1, 3]])
    G = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    assert G.det() == 1
    x = sp.Matrix(sp.symbols("x0:3"))
    P = G * x
    assert E * G * x == E * P
    assert all(entry.q == 1 for entry in G.inv())


def theta(poly, x):
    return sp.expand(x * sp.diff(poly, x))


def check_arithmetic_exceptional_component():
    x, a, b = sp.symbols("x a b")
    P = sp.expand((x - 1) ** 2 * (a * x + b))
    tau = sp.Poly(sp.expand(P * theta(theta(P, x), x) - theta(P, x) ** 2), x)
    middle = sp.factor(tau.coeff_monomial(x**3))
    assert sp.expand(middle + 2 * (a**2 - 7 * a * b + b**2)) == 0

    ratio = sp.symbols("ratio")
    discriminant = sp.discriminant(ratio**2 - 7 * ratio + 1, ratio)
    assert discriminant == 45
    assert not sp.sqrt(discriminant).is_rational

    # Modulo 7 the equation is a^2+b^2=0.  Exhaust P^1(F_7).
    projective_points = []
    p = 7
    for av in range(p):
        for bv in range(p):
            if (av, bv) == (0, 0):
                continue
            if (av * av + bv * bv) % p == 0:
                projective_points.append((av, bv))
    assert projective_points == []


def derivative_packet(polys, z, depth):
    packet = [polys]
    for _ in range(depth):
        previous = packet[-1]
        packet.append([sp.diff(poly, z) + j * poly for j, poly in enumerate(previous)])
    return packet


def multiply_spectral(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, lhs in enumerate(left):
        for j, rhs in enumerate(right):
            out[i + j] += lhs * rhs
    return [sp.expand(value) for value in out]


def check_contact_krylov_jacobian_rank():
    A, B, nu = 2, 2, 3
    z = sp.symbols("z")
    coefficients = sp.symbols(f"c0:{(A + 1) * (B + 1)}")
    polys = [
        sum(coefficients[j * (A + 1) + a] * z**a for a in range(A + 1))
        for j in range(B + 1)
    ]
    packet = derivative_packet(polys, z, 4)
    contact = sp.Matrix(
        [
            [sp.expand(sum(packet[h])).subs(z, 0).coeff(c) for c in coefficients]
            for h in range(nu)
        ]
    )
    assert contact.rank() == nu
    kernel = contact.nullspace()
    assert len(kernel) == 6

    parameters = sp.symbols("t0:6")
    coefficient_vector = sp.zeros(len(coefficients), 1)
    for i, basis_vector in enumerate(kernel):
        coefficient_vector += parameters[i] * basis_vector
    substitution = {c: coefficient_vector[i] for i, c in enumerate(coefficients)}
    f0 = [sp.expand(poly.subs(substitution)) for poly in polys]
    f1 = derivative_packet(f0, z, 1)[1]
    f2 = derivative_packet(f0, z, 2)[2]
    tau = [
        sp.expand(lhs - rhs)
        for lhs, rhs in zip(multiply_spectral(f0, f2), multiply_spectral(f1, f1))
    ]
    output_coordinates = []
    for amplitude in tau:
        poly = sp.Poly(amplitude, z)
        output_coordinates.extend(poly.coeff_monomial(z**k) for k in range(2 * A + 1))
    jacobian = sp.Matrix(output_coordinates).jacobian(parameters)
    point = {parameter: i + 1 for i, parameter in enumerate(parameters)}
    assert jacobian.subs(point).rank() == 6

    # Verify exact order nu at the chosen point.
    scalar_f = sum(f0[j] * sp.exp(j * z) for j in range(B + 1))
    jets = [sp.diff(scalar_f, z, h).subs(z, 0).subs(point) for h in range(nu + 1)]
    assert jets[:nu] == [0] * nu
    assert jets[nu] != 0


def check_secant_capacity_ledger():
    t0 = Q(6, 5)
    capacity = Q(17, 10)
    rho = Q(3, 5)
    minimum_rank_exponent = capacity - t0
    assert minimum_rank_exponent == Q(1, 2)
    assert minimum_rank_exponent < rho


def main():
    check_active_window()
    check_projective_threshold()
    check_reparametrization_invariance()
    check_arithmetic_exceptional_component()
    check_contact_krylov_jacobian_rank()
    check_secant_capacity_ledger()
    print("PASS: Roy--Krylov sparse-transversality window audit")


if __name__ == "__main__":
    main()
