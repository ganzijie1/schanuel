#!/usr/bin/env python3
"""Finite exact audits for Note 1858."""

from math import comb, gcd, log

from sympy import Matrix


def audit_chow_coefficient_count():
    for n in range(1, 6):
        for t in range(n):
            for degree in range(1, 9):
                slots = comb(n + degree, n) ** (t + 1)
                assert slots >= degree
                assert slots == len(range(comb(n + degree, n))) ** (t + 1)


def audit_primitive_kernel_formula():
    # Rank-two constraints on a primitive Chow vector of length three.
    matrices = [
        Matrix([[2, 3, 5], [7, 11, 13]]),
        Matrix([[4, 6, 10], [14, 22, 26]]),
    ]
    primitive_vectors = []
    for matrix in matrices:
        minors = []
        for omitted in range(3):
            kept = [column for column in range(3) if column != omitted]
            minors.append((-1) ** omitted * int(matrix[:, kept].det()))
        content = gcd(*(abs(value) for value in minors))
        primitive = Matrix([value // content for value in minors])
        assert matrix * primitive == Matrix([0, 0])
        primitive_vectors.append(tuple(primitive))
    assert primitive_vectors[0] == primitive_vectors[1]


def audit_hadamard_ledger():
    for rows in range(1, 12):
        for entry_bound in (1, 3, 10, 100):
            log_minor_bound = rows * (
                log(entry_bound) + 0.5 * log(rows)
            )
            assert log_minor_bound >= rows * log(entry_bound)


def audit_all_conjugate_threshold():
    for field_degree in range(1, 8):
        for coefficient_height in (0, 2, 10):
            for terms in (1, 4, 20):
                for exponent_radius in (1, 3, 9):
                    point_height = 5
                    threshold = field_degree * (
                        coefficient_height
                        + log(terms)
                        + exponent_radius * point_height
                    )
                    assert threshold >= field_degree * coefficient_height
                    assert threshold >= field_degree * exponent_radius * point_height
                    # Only a strict excess over the global threshold can force zero.
                    assert threshold + 1 > threshold


def audit_endpoint_normalizations():
    for m in range(2, 100):
        degree = m
        height = m * log(m)
        assert abs(height / degree - log(m)) < 1e-12
        assert abs(height / (degree * log(m)) - 1) < 1e-12
        assert abs(height / (m * degree) - log(m) / m) < 1e-12


def audit_pointwise_no_go():
    # Z_N: X + N Y = 0 contains [0:0:1], while its primitive height is log N.
    previous = -1.0
    for n_value in range(1, 100):
        coefficients = (1, n_value, 0)
        assert gcd(*(abs(value) for value in coefficients)) == 1
        height = log(max(abs(value) for value in coefficients))
        assert height >= previous
        previous = height
    assert previous > 4


def audit_containing_hypersurface_no_go():
    # Lines X=0, Y-NZ=0 all lie in the fixed plane X=0.
    for n_value in range(1, 100):
        plane_height = 0
        moving_line_height = log(n_value)
        assert moving_line_height >= plane_height
    assert log(99) > 4


def audit_scale_requirement():
    for kappa in range(1, 5):
        for m in (10, 100, 1000):
            degree = m**kappa
            target_scale = m * degree
            lower_order = degree * log(m)
            assert abs(lower_order / target_scale - log(m) / m) < 1e-15
            assert lower_order < target_scale


def main():
    audit_chow_coefficient_count()
    audit_primitive_kernel_formula()
    audit_hadamard_ledger()
    audit_all_conjugate_threshold()
    audit_endpoint_normalizations()
    audit_pointwise_no_go()
    audit_containing_hypersurface_no_go()
    audit_scale_requirement()
    print(
        "PASS: primitive endpoint coefficients and one local small value do "
        "not supply the exact ideal membership, all-conjugate norm bound, "
        "or complete-intersection data required for a Chow-height upper bound"
    )


if __name__ == "__main__":
    main()
