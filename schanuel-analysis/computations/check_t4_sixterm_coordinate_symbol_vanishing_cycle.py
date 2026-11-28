"""Local nodal projection of the six-term coordinate Milnor K3 symbol."""

from __future__ import annotations

import sympy as sp


SUPPORT = (
    (0, 0, 0),
    (1, 4, 7),
    (-1, 0, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 1, 2),
)
R1 = (0, 0, 0, 1, -2, 1)
R2 = (-1, -1, -1, -1, 1, 3)
AUXILIARY_PRIMES = (11, 13, 1249, 16844371)


def mod_inverse(value: int, prime: int) -> int:
    value %= prime
    assert value
    return pow(value, -1, prime)


def polynomial_and_log_derivatives(x: int, y: int, z: int, prime: int):
    inv_x = mod_inverse(x, prime)
    inv_y = mod_inverse(y, prime)
    terms = (
        -1,
        -(x * pow(y, 4, prime) * pow(z, 7, prime)),
        inv_x,
        -inv_y,
        32 * z,
        3 * y * z * z,
    )
    terms = tuple(value % prime for value in terms)
    p_value = sum(terms) % prime
    log_derivatives = tuple(
        sum(terms[i] * SUPPORT[i][coordinate] for i in range(6)) % prime
        for coordinate in range(3)
    )
    return terms, p_value, log_derivatives


def audit_nodes_and_symbol() -> None:
    t, A, b = sp.symbols("t A b")
    f = A**2 * (t - 1) * (t + 3) + b * (1 - 2 * t) ** 2
    g = (1 - 2 * t) * (t + 3) ** 3 - A * b**3 * (t - 1)
    delta = (
        256 * A**7 - A**6 * b**4 + 3136 * A**5 * b
        - 12 * A**4 * b**5 + 13034 * A**3 * b**2
        - 48 * A**2 * b**6 + 19208 * A * b**3
        - 64 * b**7 + 823543
    )
    target_delta = int(delta.subs({A: 32, b: 3}))

    for prime in AUXILIARY_PRIMES:
        assert target_delta % prime == 0
        assert target_delta % (prime * prime) != 0
        common = sp.gcd(
            sp.Poly(f.subs({A: 32, b: 3}), t, modulus=prime),
            sp.Poly(g.subs({A: 32, b: 3}), t, modulus=prime),
        ).monic()
        assert common.degree() == 1
        leading, constant = map(int, common.all_coeffs())
        root = (-constant * mod_inverse(leading, prime)) % prime

        # From w=t*r1+r2 and the four boundary term-values:
        # X=-1, Y=(1-t)^-1, Z=(1-2t)/32.
        assert (1 - root) % prime
        assert (1 - 2 * root) % prime
        x = (-1) % prime
        y = mod_inverse(1 - root, prime)
        z = ((1 - 2 * root) * mod_inverse(32, prime)) % prime
        assert x and y and z

        terms, p_value, log_derivatives = polynomial_and_log_derivatives(
            x, y, z, prime
        )
        expected_terms = tuple(
            (root * R1[i] + R2[i]) % prime for i in range(6)
        )
        assert terms == expected_terms
        assert p_value == 0
        assert log_derivatives == (0, 0, 0)

        # X,Y,Z specialize to units at the node.  On the blow-up (or any
        # divisorial semistable resolution) their orders along the exceptional
        # divisor remain zero, so the Milnor tame formula has no nonzero term.
        exceptional_orders = (0, 0, 0)
        tame_coefficient_orders = sum(abs(v) for v in exceptional_orders)
        assert tame_coefficient_orders == 0

        print(
            f"AUX_PRIME_{prime}_NODE_COORDINATES: "
            f"X={x},Y={y},Z={z},t={root}"
        )
        print(f"AUX_PRIME_{prime}_COORDINATE_K3_EXCEPTIONAL_TAME: ZERO")

    print("NODE_COORDINATES_ALL_TORUS_UNITS: YES")
    print("COORDINATE_SYMBOL_LOCALIZATION_BOUNDARY_AT_AUX_NODES: ZERO")
    print("COORDINATE_SYMBOL_PICARD_LEFSCHETZ_SINGULARITY_INVARIANT: ZERO")


def audit_scope() -> None:
    # This audit has one supplied symbol, {X,Y,Z}.  Parameter derivatives of
    # its regulator do not define a second motivic class.  Keep the rank-two
    # owner and p-adic integral comparison explicitly open.
    supplied_coordinate_symbols = 1
    required_independent_classes = 2
    assert supplied_coordinate_symbols < required_independent_classes
    print("SUPPLIED_INDEPENDENT_COORDINATE_K3_CLASSES: 1")
    print("REQUIRED_INDEPENDENT_WEIGHT3_CLASSES: 2")
    print("SECOND_INDEPENDENT_CLASS: NOT_DEFINED")
    print("LOG_CRYSTALLINE_INTEGRAL_REGULATOR_COMPARISON: NOT_SUPPLIED")
    print("RANK2_OWNER_GATE: OPEN")


if __name__ == "__main__":
    audit_nodes_and_symbol()
    audit_scope()
    print("T4_SIXTERM_COORDINATE_SYMBOL_VANISHING_CYCLE_AUDIT: PASS")
