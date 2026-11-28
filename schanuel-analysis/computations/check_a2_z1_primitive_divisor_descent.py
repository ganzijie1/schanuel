"""Exact checks for the A2 primitive-divisor descent.

The corner decomposition is algebraic.  The listed sizes only guard the
implementation and certify the explicitly stated n=15 counterexample to
the unit-minor shortcut; they are not an all-n nonvanishing proof.
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def D(n: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0
                if i == j
                else sp.Rational(i - j, sp.Rational(2) ** (i - j) - 1)
                for j in range(n)
            ]
            for i in range(n)
        ]
    )


def det_exact(n: int):
    matrix = D(n)
    return DomainMatrix.from_list_sympy(n, n, matrix.tolist()).det()


def valuation(value, prime: int) -> int:
    numerator, denominator = sp.fraction(sp.cancel(value))

    def integer_valuation(integer: int) -> int:
        integer = abs(integer)
        result = 0
        while integer and integer % prime == 0:
            integer //= prime
            result += 1
        return result

    return integer_valuation(int(numerator)) - integer_valuation(int(denominator))


def residue_of_integral_rational(value, prime: int) -> int:
    numerator, denominator = sp.fraction(sp.cancel(value))
    assert int(denominator) % prime != 0
    return int(numerator) * pow(int(denominator), -1, prime) % prime


def matrix_mod_prime(n: int, prime: int, q: int) -> list[list[int]]:
    result = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(0)
                continue
            difference = i - j
            if difference >= 0:
                power = pow(q, difference, prime)
            else:
                power = pow(pow(q, -difference, prime), -1, prime)
            row.append(
                (difference % prime) * pow((power - 1) % prime, -1, prime)
                % prime
            )
        result.append(row)
    return result


def multiply_mod_prime(matrix, vector, prime: int) -> list[int]:
    return [sum(a * b for a, b in zip(row, vector)) % prime for row in matrix]


def scaled_balanced_reduction(n: int, d: int, prime: int) -> list[list[int]]:
    """Reduction of p^e D_n modulo p, computed without rational poles."""
    assert sp.n_order(2, prime) == d
    e = valuation(2**d - 1, prime)
    unit = (2**d - 1) // prime**e
    amplitude = d * pow(unit, -1, prime) % prime
    return [
        [0 if i == j or (i - j) % d else amplitude for j in range(n)]
        for i in range(n)
    ]


def corner_partition(n: int):
    matrix = D(n)
    m = n - 1
    a = matrix[0, m]
    b = matrix[m, 0]
    interior = matrix[1:m, 1:m]

    # Set one or both singular corners to zero.  Bilinearity of the
    # determinant then extracts the four exact corner sectors.
    neither = matrix.copy()
    neither[0, m] = neither[m, 0] = 0
    only_a = neither.copy()
    only_a[0, m] = a
    only_b = neither.copy()
    only_b[m, 0] = b
    both = matrix.det(method="domain-ge")

    sector_a = sp.cancel(only_a.det(method="domain-ge") - neither.det(method="domain-ge"))
    sector_b = sp.cancel(only_b.det(method="domain-ge") - neither.det(method="domain-ge"))
    sector_ab = sp.cancel(
        both
        - only_a.det(method="domain-ge")
        - only_b.det(method="domain-ge")
        + neither.det(method="domain-ge")
    )
    return a, b, interior.det(method="domain-ge"), sector_ab, sector_a, sector_b, neither.det(method="domain-ge")


def main() -> None:
    # Symmetric Toeplitz similarity (use an algebraic sqrt(2)).
    for n in range(2, 8):
        matrix = D(n)
        scale = sp.diag(*[sp.sqrt(2) ** (-i) for i in range(n)])
        symmetric = sp.simplify(scale.inv() * matrix * scale)
        assert symmetric == symmetric.T
        for i in range(n):
            for j in range(n):
                if i != j:
                    k = i - j
                    expected = sp.Rational(k, 1) / (
                        sp.sqrt(2) ** k - sp.sqrt(2) ** (-k)
                    )
                    assert sp.simplify(symmetric[i, j] - expected) == 0

    # Balanced primitive-divisor blocks.  The cases include both parities,
    # p=3 with a size-three block, and the d=6 Zsigmondy workaround.
    for n, d, prime in (
        (4, 2, 3),
        (5, 2, 3),
        (8, 4, 5),
        (9, 4, 5),
        (12, 5, 31),
        (13, 5, 31),
        (20, 10, 11),
        (21, 10, 11),
    ):
        reduction = scaled_balanced_reduction(n, d, prime)
        domain = sp.polys.matrices.DomainMatrix.from_list(reduction, sp.GF(prime))
        assert domain.det() != 0
        class_sizes = [len(range(residue, n, d)) for residue in range(d)]
        assert set(class_sizes) <= {2, 3}

    assert det_exact(2) == -2
    assert det_exact(3) == sp.Rational(16, 3)

    # Exact four-sector identity and the forced-transposition coefficient.
    for n in (5, 7, 9):
        a, b, interior, sector_ab, sector_a, sector_b, remainder = corner_partition(n)
        assert sp.cancel(sector_ab + a * b * interior) == 0
        assert sp.cancel(
            det_exact(n) - (sector_ab + sector_a + sector_b + remainder)
        ) == 0

    # Representative strict-descent cases.
    for n, prime in ((5, 5), (9, 17), (11, 11)):
        m = n - 1
        assert sp.n_order(2, prime) == m
        exponent = valuation(2**m - 1, prime)
        residual = valuation(det_exact(n - 2), prime)
        assert residual < exponent
        assert valuation(det_exact(n), prime) == -2 * exponent + residual

    # First exact failure of the p-unit shortcut.
    assert sp.n_order(2, 43) == 14
    assert valuation(det_exact(13), 43) == 1
    assert valuation(2**14 - 1, 43) == 1
    determinant_15 = det_exact(15)
    assert valuation(determinant_15, 43) == -1
    assert residue_of_integral_rational(43 * determinant_15, 43) == 42

    # The all-order inverse formula for the deleted Fourier matrix, checked
    # over several finite fields.  These sizes test the implementation of
    # the symbolic identity; the proof is multiplication of geometric sums.
    for prime, m, q in ((5, 4, 2), (17, 8, 2), (43, 14, 2), (29, 7, 7)):
        assert sp.n_order(q, prime) == m
        size = m - 1
        fourier = sp.polys.matrices.DomainMatrix.from_list(
            [[pow(q, i * j, prime) for j in range(size)] for i in range(size)],
            sp.GF(prime),
        )
        inverse_formula = sp.polys.matrices.DomainMatrix.from_list(
            [
                [
                    pow(m, -1, prime)
                    * (
                        pow(q, (-i * j) % m, prime)
                        - pow(q, (1 + i + j) % m, prime)
                    )
                    % prime
                    for j in range(size)
                ]
                for i in range(size)
            ],
            sp.GF(prime),
        )
        identity = sp.polys.matrices.DomainMatrix.eye(size, sp.GF(prime))
        assert (fourier * inverse_formula - identity).to_Matrix() == sp.zeros(size)

    residual_43 = matrix_mod_prime(13, 43, 2)
    null_vector = [22, 0, 3, 21, 2, 33, 0, 5, 21, 35, 24, 0, 1]
    assert multiply_mod_prime(residual_43, null_vector, 43) == [0] * 13
    residual_domain = sp.polys.matrices.DomainMatrix.from_list(
        residual_43, sp.GF(43)
    )
    assert residual_domain.rank() == 12

    print("A2 primitive-divisor descent checks passed; n=15 unit shortcut fails exactly.")


if __name__ == "__main__":
    main()
