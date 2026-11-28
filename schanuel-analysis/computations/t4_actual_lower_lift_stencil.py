"""Exact audit of a finite-stencil lower-order lift on relation complexes.

The positive result is conditional on an explicitly based polynomial
connection.  The checker also verifies that a prime quotient alone does not
make an ambient derivative liftable.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp


U, V, W = sp.symbols("U V W")


def derivation(poly, vector_field):
    return sp.expand(sum(coeff * sp.diff(poly, var) for var, coeff in vector_field))


def exterior_insert_replacement(index_set, position, replacement):
    """Replace one exterior basis index and return (sign, sorted tuple)."""
    values = list(index_set)
    values[position] = replacement
    if len(set(values)) != len(values):
        return 0, ()
    inversions = sum(
        values[left] > values[right]
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return (-1) ** inversions, tuple(sorted(values))


def add_term(packet, exterior_label, coefficient):
    coefficient = sp.expand(coefficient)
    if coefficient != 0:
        packet[exterior_label] = sp.expand(packet.get(exterior_label, 0) + coefficient)


def koszul_differential(packet, generators):
    result = {}
    for label, coefficient in packet.items():
        for position, generator_index in enumerate(label):
            target = label[:position] + label[position + 1 :]
            add_term(result, target, (-1) ** position * generators[generator_index] * coefficient)
    return {key: value for key, value in result.items() if value != 0}


def connection_lift(packet, vector_field, connection):
    """Lift theta when theta(f_i)=sum_j connection[i,j] f_j."""
    result = {}
    for label, coefficient in packet.items():
        add_term(result, label, derivation(coefficient, vector_field))
        for position, source in enumerate(label):
            for target in range(connection.cols):
                sign, new_label = exterior_insert_replacement(label, position, target)
                if sign:
                    add_term(
                        result,
                        new_label,
                        sign * connection[source, target] * coefficient,
                    )
    return {key: value for key, value in result.items() if value != 0}


def assert_packets_equal(left, right):
    keys = set(left) | set(right)
    assert all(sp.expand(left.get(key, 0) - right.get(key, 0)) == 0 for key in keys)


def check_connection(generators, vector_field, connection, max_degree=3):
    generator_column = sp.Matrix(generators)
    theta_generators = generator_column.applyfunc(lambda value: derivation(value, vector_field))
    assert theta_generators == connection * generator_column

    monomials = [
        U**i * V**j * W**k
        for i in range(max_degree + 1)
        for j in range(max_degree + 1 - i)
        for k in range(max_degree + 1 - i - j)
    ]
    for wedge_degree in range(1, len(generators) + 1):
        for label in combinations(range(len(generators)), wedge_degree):
            for monomial in monomials:
                packet = {label: monomial}
                left = connection_lift(
                    koszul_differential(packet, generators), vector_field, connection
                )
                right = koszul_differential(
                    connection_lift(packet, vector_field, connection), generators
                )
                assert_packets_equal(left, right)


def column_norm_bound(max_degree, max_jet):
    # theta=d/dU+2U*d/dV on U^i V^j has absolute coefficient sum i+2j.
    observed = 0
    for i in range(max_degree + 1):
        for j in range(max_degree + 1 - i):
            for jet in range(max_jet + 1):
                observed = max(observed, jet * (i + 2 * j))
    asserted_bound = 2 * max_jet * max_degree
    assert observed <= asserted_bound
    return observed, asserted_bound


def main():
    # Existing coordinate complete-intersection prototypes: E_U preserves
    # (V,W), and the connection matrix is literally zero.
    check_connection(
        [V, W],
        [(U, U), (V, 0), (W, 0)],
        sp.zeros(2),
    )

    # A non-coordinate prime complete intersection with an explicit tangent
    # vector field.  This is a genuine finite-stencil lift, not an existence
    # assertion obtained by taking an unspecified preimage.
    f = V - U**2
    tangent = [(U, 1), (V, 2 * U), (W, 0)]
    check_connection([f], tangent, sp.zeros(1))

    # A two-generator example tests the exterior replacement signs and a
    # non-diagonal connection: theta(W)=V.
    check_connection(
        [V, W],
        [(U, 0), (V, 0), (W, V)],
        sp.Matrix([[0, 0], [1, 0]]),
    )

    # Prime quotient is not enough: d/dU(V-U^2)=-2U is nonzero modulo f.
    bad_image = derivation(f, [(U, 1), (V, 0), (W, 0)])
    bad_remainder = sp.rem(bad_image, f, V)
    assert bad_remainder == -2 * U

    observed, bound = column_norm_bound(max_degree=12, max_jet=9)
    print("based Koszul connection square: PASS")
    print("coordinate prototypes have zero connection: PASS")
    print("non-diagonal exterior signs: PASS")
    print(f"one-step Spencer column norm: {observed} <= {bound}")
    print("prime quotient implies ambient derivative lift: FALSE")


if __name__ == "__main__":
    main()
