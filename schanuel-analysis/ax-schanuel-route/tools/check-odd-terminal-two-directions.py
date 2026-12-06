#!/usr/bin/env python3
"""Exact two-direction and saturated-lattice audit for odd terminal jets."""

import argparse
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial, gcd, log
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("even_transfer", HERE / "check-even-terminal-transfer.py")
EVEN = module_from_spec(SPEC)
SPEC.loader.exec_module(EVEN)


def add_block(qvector, cols, s, block, weight):
    for j, (ss, k, i) in enumerate(cols):
        if ss == s:
            qvector[j] += weight * block.get((k, i), Fraction(0))


def polynomial_local(u, v, k):
    """Local coefficients at t=k+z of t^2+u*t+v."""
    return [Fraction(k * k) + u * k + v, Fraction(2 * k) + u, Fraction(1)]


def complete_moments(s, m):
    e1 = Fraction(m * s * (s + 1), 2)
    power2 = Fraction(m * s * (s + 1) * (2 * s + 1), 6)
    power3 = Fraction(m * (s * (s + 1) // 2) ** 2)
    h2 = (e1 * e1 + power2) / 2
    h3 = (e1 ** 3 + 3 * e1 * power2 + 2 * power3) / 6
    return e1, h2, h3


def explicit_directions(D, cols):
    d = (D - 1) // 2
    # Direction A: the two tied balanced blocks from Note 1477.
    first = [Fraction(0)] * len(cols)
    left_bal = EVEN.rational_remainder(d, d + 2, lambda k: [Fraction(1)])
    right_bal = EVEN.rational_remainder(d + 1, d + 1,
                                        lambda k: [Fraction(1)])
    add_block(first, cols, d, left_bal, 1)
    add_block(first, cols, d + 1, right_bal, -1)

    # Direction B: four consecutive blocks, with third-difference weights.
    e0, b0, _ = complete_moments(d - 1, d + 3)
    e3, b3, _ = complete_moments(d + 2, d)
    a1 = (2 * e0 + e3) / 3
    a2 = (e0 + 2 * e3) / 3
    b1 = (2 * b0 + b3) / 3
    b2 = (b0 + 2 * b3) / 3
    e1, h21, _ = complete_moments(d, d + 2)
    e2, h22, _ = complete_moments(d + 1, d + 1)
    u1, u2 = a1 - e1, a2 - e2
    v1, v2 = b1 - h21 - u1 * e1, b2 - h22 - u2 * e2
    assert u1 == -d and u2 == -(d + 1)
    assert v1 == Fraction(d * (3*d**3 + 18*d**2 + 33*d + 10), 12)
    assert v2 == Fraction(d * (3*d**3 + 18*d**2 + 33*d + 14), 12)

    second = [Fraction(0)] * len(cols)
    outer_left = EVEN.rational_remainder(d - 1, d + 3,
                                         lambda k: [Fraction(1)])
    centre_left = EVEN.rational_remainder(
        d, d + 2, lambda k: polynomial_local(u1, v1, k))
    centre_right = EVEN.rational_remainder(
        d + 1, d + 1, lambda k: polynomial_local(u2, v2, k))
    outer_right = EVEN.rational_remainder(d + 2, d,
                                          lambda k: [Fraction(1)])
    for s, block, weight in ((d - 1, outer_left, 1),
                             (d, centre_left, -3),
                             (d + 1, centre_right, 3),
                             (d + 2, outer_right, -1)):
        add_block(second, cols, s, block, weight)
    return (EVEN.primitive_fraction_vector(first),
            EVEN.primitive_fraction_vector(second), (u1, v1, u2, v2))


def saturated_kernel(A):
    rank = A.rank()
    H, U = A.transpose().hnf(transform=True)
    basis = fmpz_mat([[U[i, j] for j in range(U.ncols())]
                      for i in range(rank, U.nrows())])
    assert basis.nrows() == 2
    assert A * basis.transpose() == fmpz_mat(A.nrows(), 2)
    return [[int(basis[i, j]) for j in range(basis.ncols())]
            for i in range(2)]


def saturate_explicit_pair(first, second):
    """Saturate ZA+ZB inside its two-dimensional rational row space.

    The nonzero rows of HNF([A;B]^t) generate the lattice of coordinate
    pairs (A_j,B_j).  Its dual basis gives all rational coefficients (x,y)
    for which xA+yB is integral.
    """
    M = fmpz_mat([first, second])
    H = M.transpose().hnf()
    rows = [[int(H[i, j]) for j in range(2)]
            for i in range(H.nrows())
            if any(H[i, j] for j in range(2))]
    assert len(rows) == 2
    a, b = rows[0]
    c, d = rows[1]
    determinant = a * d - b * c
    assert determinant > 0
    # Columns of H^(-1), viewed as coefficient rows.
    coefficient_rows = [(Fraction(d, determinant), Fraction(-c, determinant)),
                        (Fraction(-b, determinant), Fraction(a, determinant))]
    basis = []
    for x, y in coefficient_rows:
        vector = [x * u + y * v for u, v in zip(first, second)]
        assert all(value.denominator == 1 for value in vector)
        basis.append([int(value) for value in vector])
    assert abs(rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]) == determinant
    return basis, determinant


def lattice_coordinates(basis, vector):
    b0, b1 = basis
    for i in range(len(vector)):
        for j in range(i + 1, len(vector)):
            det = b0[i] * b1[j] - b0[j] * b1[i]
            if det:
                x = Fraction(vector[i] * b1[j] - vector[j] * b1[i], det)
                y = Fraction(b0[i] * vector[j] - b0[j] * vector[i], det)
                assert all(x * u + y * v == w
                           for u, v, w in zip(b0, b1, vector))
                assert x.denominator == y.denominator == 1
                return int(x), int(y)
    raise AssertionError("rank-two basis has no nonsingular projection")


def raw_jet_for_vector(D, cols, vector, T):
    return EVEN.next_raw_jet(D, cols, vector, T)


def rational_content(values):
    return EVEN.rational_content([Fraction(x) for x in values])


def determinant_divisors(columns):
    delta1 = EVEN.gcd_many(x for col in columns for x in col)
    delta2 = 0
    for i in range(len(columns[0])):
        for j in range(i + 1, len(columns[0])):
            minor = columns[0][i] * columns[1][j] - columns[0][j] * columns[1][i]
            delta2 = gcd(delta2, abs(minor))
    assert delta1 and delta2 and delta2 % delta1 == 0
    return delta1, delta2, (delta1, delta2 // delta1)


def rational_determinant_contents(columns):
    delta1 = rational_content([x for col in columns for x in col])
    minors = []
    for i in range(len(columns[0])):
        for j in range(i + 1, len(columns[0])):
            minors.append(columns[0][i] * columns[1][j]
                          - columns[0][j] * columns[1][i])
    delta2 = rational_content(minors)
    invariant2 = delta2 / delta1
    return delta1, delta2, (delta1, invariant2)


def smooth_remainder(value, bound):
    value = abs(value)
    for p in range(2, bound + 1):
        while value % p == 0:
            value //= p
    return value


def audit(D, verbose=True):
    assert D >= 3 and D % 2 == 1
    d = (D - 1) // 2
    N = (d + 1) * (d + 2)
    cols, labels, A = EVEN.jet_matrix(D, N)
    assert A.rank() == len(cols) - 2
    first, second, numerator_data = explicit_directions(D, cols)
    assert all(sum(A[i, j] * vector[j] for j in range(A.ncols())) == 0
               for vector in (first, second) for i in range(A.nrows()))
    basis, pair_index = saturate_explicit_pair(first, second)
    assert all(sum(A[i, j] * vector[j] for j in range(A.ncols())) == 0
               for vector in basis for i in range(A.nrows()))
    _, _, A_next = EVEN.jet_matrix(D, N + 1)
    assert A_next.rank() == len(cols)
    coordinates = [lattice_coordinates(basis, vector)
                   for vector in (first, second)]
    index = abs(coordinates[0][0] * coordinates[1][1]
                - coordinates[0][1] * coordinates[1][0])
    assert index == pair_index > 0

    raw_basis = [raw_jet_for_vector(D, cols, vector, N) for vector in basis]
    raw_explicit = [raw_jet_for_vector(D, cols, vector, N)
                    for vector in (first, second)]
    raw_divisors = determinant_divisors(raw_basis)
    hasse_basis = [[Fraction(value, factorial(p) * factorial(N - p))
                    for p, value in enumerate(column)]
                   for column in raw_basis]
    hasse_contents = rational_determinant_contents(hasse_basis)

    # Formula support: A has p=0,1; B has p=0,2,3.
    assert all(raw_explicit[0][p] == 0 for p in range(2, N + 1))
    assert raw_explicit[0][1] != 0
    assert raw_explicit[1][1] == 0
    assert all(raw_explicit[1][p] == 0 for p in range(4, N + 1))
    assert raw_explicit[1][3] != 0

    raw_smith_large = [smooth_remainder(x, D) for x in raw_divisors[2]]
    hasse_num_large = [smooth_remainder(x.numerator, D)
                       for x in hasse_contents[2]]
    if verbose:
        print(f"D={D} N={N} columns={len(cols)} index_explicit={index}")
        print(" numerator_data=", numerator_data)
        print(" explicit_coordinates=", coordinates)
        print(" explicit_raw_A=", raw_explicit[0])
        print(" explicit_raw_B=", raw_explicit[1])
        print(" raw_divisors_and_smith=", raw_divisors)
        print(" raw_smith_large_remainders=", raw_smith_large)
        print(" hasse_contents_and_invariants=", hasse_contents)
        print(" hasse_numerator_large_remainders=", hasse_num_large)
    return {
        "D": D, "N": N, "index": index, "coordinates": coordinates,
        "raw_explicit": raw_explicit, "raw_divisors": raw_divisors,
        "raw_smith_large": raw_smith_large,
        "hasse_contents": hasse_contents,
        "hasse_num_large": hasse_num_large,
        "numerator_data": numerator_data,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degrees", nargs="*", type=int, default=[3, 5, 7, 9])
    args = parser.parse_args()
    for D in args.degrees:
        audit(D)


if __name__ == "__main__":
    main()
