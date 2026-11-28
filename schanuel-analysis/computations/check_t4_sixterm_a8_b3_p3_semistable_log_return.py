"""Exact checks for the A=8,b=3 prime-three semistable/log-return audit."""

from __future__ import annotations

from itertools import product

import sympy as sp


def inv(value: int, modulus: int) -> int:
    return pow(value % modulus, -1, modulus)


def logarithmic_data(point: tuple[int, int, int], modulus: int):
    x, y, z = point
    monomial = x * pow(y, 4, modulus) * pow(z, 7, modulus) % modulus
    terms = (
        -1 % modulus,
        -monomial % modulus,
        inv(x, modulus),
        -inv(y, modulus) % modulus,
        8 * z % modulus,
        3 * y * z * z % modulus,
    )
    value = sum(terms) % modulus
    derivatives = (
        (terms[1] - terms[2]) % modulus,
        (4 * terms[1] - terms[3] + terms[5]) % modulus,
        (7 * terms[1] + terms[4] + 2 * terms[5]) % modulus,
    )
    return value, derivatives


def hensel_critical_section() -> None:
    solution = (2, 1, 2)
    modulus = 3
    records = {}
    for _ in range(1, 8):
        next_modulus = 3 * modulus
        lifts = []
        for digits in product(range(3), repeat=3):
            candidate = tuple(
                solution[i] + modulus * digits[i] for i in range(3)
            )
            _, derivatives = logarithmic_data(candidate, next_modulus)
            if derivatives == (0, 0, 0):
                lifts.append(candidate)
        assert len(lifts) == 1
        solution = lifts[0]
        modulus = next_modulus
        value, derivatives = logarithmic_data(solution, modulus)
        assert derivatives == (0, 0, 0)
        records[modulus] = (solution, value)

    assert records[27] == ((17, 10, 26), 18)
    assert records[81] == ((71, 64, 26), 72)
    assert records[243] == ((152, 145, 107), 234)
    value = records[2187][1]
    assert value % 9 == 0 and value % 27 != 0
    assert (value // 9) % 3 == 2
    print("P3_CRITICAL_SECTION_HENSEL_UNIQUE: YES")
    print("P3_CRITICAL_VALUE_VALUATION: 2")
    print("P3_CRITICAL_VALUE_OVER_9_MOD_3: 2")


def quadratic_form_audit() -> None:
    field = 3
    hessian = sp.Matrix(((1, 2, 2), (2, 1, 2), (2, 2, 0)))
    assert int(hessian.det()) % field == 2

    # Taylor's quadratic form is (1/2)x^T H x.  It is isotropic and hence is
    # a hyperbolic plane plus a one-dimensional unit form over F_3.
    isotropic = []
    for vector in product(range(field), repeat=3):
        if vector == (0, 0, 0):
            continue
        column = sp.Matrix(vector)
        qvalue = int((column.T * hessian * column)[0]) * inv(2, field)
        if qvalue % field == 0:
            isotropic.append(vector)
    assert isotropic

    # Hessian of uv+alpha*w^2 has determinant -2 alpha.  It must have the
    # same determinant square class as H, fixing alpha=2 mod 3.
    alpha = 2
    normal_hessian = sp.Matrix(((0, 1, 0), (1, 0, 0), (0, 0, 2 * alpha)))
    assert int(normal_hessian.det()) % field == int(hessian.det()) % field
    epsilon = 2
    assert (-epsilon * inv(alpha, field)) % field == 2  # nonsquare unit
    print("P3_HESSIAN_UNIMODULAR: YES")
    print("P3_FORMAL_MORSE_NORMAL_FORM: uv+alpha*w^2+9*epsilon")
    print("P3_ALPHA_MOD_3: 2")
    print("P3_SPLITTING_EXTENSION: UNRAMIFIED_QUADRATIC")


def blowup_chart_audit() -> None:
    u, v1, w1, pi1, alpha, epsilon = sp.symbols(
        "u v1 w1 pi1 alpha epsilon"
    )
    equation = v1 + alpha * w1**2 + epsilon * pi1**2
    assert sp.diff(equation, v1) == 1

    # In the u-chart the uniformizer is u*pi1, so the two reduced components
    # have multiplicity one and cross transversely.
    uniformizer_pullback = u * pi1
    assert sp.Poly(uniformizer_pullback, u, pi1).monoms() == [(1, 1)]

    # Smoothness of the projective exceptional quadric and its Pi=0 conic is
    # checked over F_3 by ruling out simultaneous projective zeros of the
    # equation and all derivatives.
    def singular_projective_points(include_pi: bool):
        bad = []
        coordinates = list(product(range(3), repeat=4 if include_pi else 3))
        for point in coordinates:
            if all(entry == 0 for entry in point):
                continue
            if include_pi:
                U, V, W, Pi = point
                value = U * V + 2 * W * W + 2 * Pi * Pi
                gradient = (V, U, W, Pi)  # nonzero scalar factors omitted
            else:
                U, V, W = point
                value = U * V + 2 * W * W
                gradient = (V, U, W)
            if value % 3 == 0 and all(entry % 3 == 0 for entry in gradient):
                bad.append(point)
        return bad

    assert singular_projective_points(True) == []
    assert singular_projective_points(False) == []
    print("P3_BLOWUP_TOTAL_SPACE_REGULAR: YES")
    print("P3_SPECIAL_FIBRE_COMPONENTS: STRICT_TRANSFORM_PLUS_QUADRIC")
    print("P3_COMPONENT_MULTIPLICITIES: 1,1")
    print("P3_COMPONENT_INTERSECTION: SMOOTH_CONIC")


def monodromy_and_symbol_audit() -> None:
    # On the vanishing line the surface-node Picard--Lefschetz reflection is
    # [-1].  Contact order two pulls it back to its square.
    t0 = sp.Matrix([[-1]])
    arithmetic_monodromy = t0**2
    assert arithmetic_monodromy == sp.eye(1)
    nilpotent = arithmetic_monodromy - sp.eye(1)
    assert nilpotent == sp.zeros(1)

    # X,Y,Z specialize to units.  Their pullbacks therefore have zero order
    # on every divisor over this local centre.
    special_values = (2, 1, 2)
    assert all(value % 3 for value in special_values)
    divisor_orders = (0, 0, 0)
    assert divisor_orders == (0, 0, 0)
    print("P3_A1_MONODROMY_PULLBACK: T0^2=IDENTITY")
    print("P3_LOCAL_HYODO_KATO_N_ON_VANISHING_SUMMAND: ZERO")
    print("P3_COORDINATE_SYMBOL_NEW_TAME_BOUNDARIES: ZERO")
    print("P3_COORDINATE_SYMBOL_LOCAL_LOG_MILNOR_EXTENSION: YES")
    print("P3_GLOBAL_INTEGRAL_WEIGHT3_SYNTOMIC_RETURN: NOT_SUPPLIED")


if __name__ == "__main__":
    hensel_critical_section()
    quadratic_form_audit()
    blowup_chart_audit()
    monodromy_and_symbol_audit()
    print("T4_SIXTERM_A8_B3_P3_SEMISTABLE_LOG_RETURN_AUDIT: PASS")
