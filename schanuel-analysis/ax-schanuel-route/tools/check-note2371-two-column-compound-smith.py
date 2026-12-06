"""Check the two-column compound content and the r<=2 energy margin."""

import collections
import itertools
import math

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


T = sp.symbols("T")


def reduced_matrix(size):
    f = sp.Poly(sp.prod(T - 2**i for i in range(1, size + 1)), T, domain=ZZ)
    g = sp.Poly(sp.prod(1 - 3**j * T for j in range(1, size + 1)), T, domain=ZZ)
    matrix = sp.zeros(size)
    for k in range(size):
        remainder = sp.rem(sp.Poly(T**k, T) * g, f)
        for i in range(size):
            matrix[i, k] = remainder.nth(i)
    return matrix


def gcd_of_minors(matrix, order):
    size = matrix.rows
    answer = 0
    for rows in itertools.combinations(range(size), order):
        for columns in itertools.combinations(range(size), order):
            answer = math.gcd(answer, abs(int(matrix.extract(rows, columns).det())))
    return answer


def main():
    for size in range(3, 8):
        matrix = reduced_matrix(size)
        smith = smith_normal_form(matrix, domain=ZZ)
        factors = [abs(int(smith[i, i])) for i in range(size)]
        delta = gcd_of_minors(matrix, size - 2)
        assert delta == math.prod(factors[: size - 2])
        assert abs(int(matrix.det())) // delta == factors[-2] * factors[-1]

    size = 24
    valuations = collections.Counter()
    for m in range(1, size + 1):
        for n in range(1, size + 1):
            for prime, exponent in sp.factorint(2**m * 3**n - 1).items():
                valuations[int(prime)] += int(exponent)

    layer_energy = collections.Counter()
    for prime, total_valuation in valuations.items():
        left = collections.Counter(pow(2, m, prime) for m in range(1, size + 1))
        right = collections.Counter(
            pow(pow(3, n, prime), -1, prime) for n in range(1, size + 1)
        )
        gcd_degree = sum(
            min(left[residue], right[residue])
            for residue in left.keys() & right.keys()
        )
        layer_energy[gcd_degree] += total_valuation * math.log(prime)

    retained = (layer_energy[1] + layer_energy[2]) / size**3
    double_deficit = math.log(6) / 3
    assert abs(retained - 0.6679234959826017) < 1e-12
    assert retained > double_deficit
    print("r<=2 energy/M^3:", retained)
    print("double Cauchy deficit and margin:", double_deficit, retained - double_deficit)
    print("PASS: the full two-column compound retains the top two Smith lengths")


if __name__ == "__main__":
    main()
