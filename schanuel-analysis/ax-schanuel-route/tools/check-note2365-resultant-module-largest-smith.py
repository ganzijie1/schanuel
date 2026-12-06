"""Check compression and LCM divisibility of the Newton resonance module."""

import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def newton(base, size):
    matrix = sp.zeros(size)
    for i in range(size):
        matrix[i, i] = base ** (i + 1)
        if i + 1 < size:
            matrix[i + 1, i] = 1
    return matrix


def resonance_matrix(left_size, right_size):
    return sp.kronecker_product(newton(2, left_size), newton(3, right_size)) - sp.eye(
        left_size * right_size
    )


def grid_lcm(size):
    answer = 1
    for m in range(1, size + 1):
        for n in range(1, size + 1):
            answer = sp.ilcm(answer, 2**m * 3**n - 1)
    return int(answer)


def main():
    smith_records = []
    for size in range(2, 6):
        smith = smith_normal_form(resonance_matrix(size, size), domain=ZZ)
        invariants = [abs(int(smith[i, i])) for i in range(size**2)]
        nonunits = [value for value in invariants if value > 1]
        assert len(nonunits) == size
        lcm_value = grid_lcm(size)
        assert nonunits[-1] % lcm_value == 0
        smith_records.append((size, len(nonunits), nonunits[-1] // lcm_value))

    threshold = math.log(6) / 6
    energy_records = []
    for size in (4, 6, 8, 10, 12, 15, 18):
        normalized = math.log(grid_lcm(size)) / size**3
        assert normalized > 2 * threshold
        energy_records.append((size, normalized, normalized / threshold))

    print("M, number of nonunit invariants, largest/lcm:", smith_records)
    print("M, log lcm/M^3, ratio to Cauchy deficit:")
    for record in energy_records:
        print(*record)
    print("PASS: the largest Smith invariant contains the full two-dimensional grid LCM")


if __name__ == "__main__":
    main()
