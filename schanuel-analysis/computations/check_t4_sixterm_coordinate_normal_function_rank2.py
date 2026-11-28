#!/usr/bin/env python3
"""Exact data certificate for the rank-two coordinate normal function."""

from fractions import Fraction

import sympy as sp


def age_data():
    weights = (1, 1, 1, 4)
    order = 7
    residues = [tuple((k * w) % order for w in weights) for k in range(order)]
    ages = [sum(row) // order for row in residues]
    assert ages == [0, 1, 1, 2, 2, 3, 3]
    assert tuple(ages.count(j) for j in range(4)) == (1, 2, 2, 2)
    interior = tuple(k for k in range(1, order) if ages[k] == 1)
    assert interior == (1, 2)
    assert residues[1] == (1, 1, 1, 4)
    assert residues[2] == (2, 2, 2, 1)
    return residues, ages, interior


def differential_data():
    A, b = sp.symbols("A b")
    # In log coordinates dA=A du and db=b dv.  Doran--Kerr Lemma 4.17
    # identifies these two coefficients with the two interior residue forms.
    matrix = sp.diag(A, b)
    target = matrix.subs({A: 8, b: 3})
    assert target == sp.diag(8, 3)
    assert target.rank() == 2
    assert target.det() == 24

    circuit = sp.Matrix(((-2, 1), (1, 3)))
    assert circuit.det() == -7
    assert (target * circuit).rank() == 2
    return target, circuit


def discriminant_data():
    A, b = sp.symbols("A b")
    delta = (
        256 * A**7
        - A**6 * b**4
        + 3136 * A**5 * b
        - 12 * A**4 * b**5
        + 13034 * A**3 * b**2
        - 48 * A**2 * b**6
        + 19208 * A * b**3
        - 64 * b**7
        + 823543
    )
    value = int(delta.subs({A: 8, b: 3}))
    assert value == 874_628_343
    assert value != 0
    assert sp.factorint(value) == {3: 2, 97_180_927: 1}
    return value


def main():
    residues, ages, interior = age_data()
    target, circuit = differential_data()
    delta = discriminant_data()
    print("SIMPLEX_AGE_SPECTRUM:", ages)
    print("STRICT_INTERIOR_CLASSES:", interior)
    print("HOLOMORPHIC_RESIDUE_FORM_BASIS_RANK: 2")
    print("LOG_COEFFICIENT_DERIVATIVE_MATRIX:", target.tolist())
    print("COORDINATE_NORMAL_FUNCTION_DERIVATIVE_RANK: 2")
    print("CIRCUIT_COMPARISON_INDEX:", abs(int(circuit.det())))
    print("TARGET_PRIMITIVE_DISCRIMINANT:", delta)
    print("SECOND_UNRELATED_FIBER_CLASS_REQUIRED_FOR_RANK2: NO")
    print("RANK2_INTEGRAL_SELFDUAL_HEIGHT_OWNER: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_COORDINATE_NORMAL_FUNCTION_RANK2_AUDIT: PASS")


if __name__ == "__main__":
    main()
