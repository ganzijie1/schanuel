"""Finite checks of the layer counts and terminal cosine lemma in Note 485."""

import sympy as sp


def determinant_mod_prime(rows, prime):
    determinant = 1
    for column in range(len(rows)):
        pivot = next(i for i in range(column, len(rows)) if rows[i][column] % prime)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant = -determinant
        value = rows[column][column] % prime
        determinant = determinant * value % prime
        inverse = pow(value, -1, prime)
        for i in range(column + 1, len(rows)):
            multiplier = rows[i][column] * inverse % prime
            for j in range(column, len(rows)):
                rows[i][j] = (rows[i][j] - multiplier * rows[column][j]) % prime
    return determinant % prime


def check_prime(q, auxiliary_prime):
    assert sp.isprime(q) and q > 3
    nonterminal_layers = (q - 1) // 2
    n = nonterminal_layers * 2 * q + (q - 1)
    assert n == q * q - 1

    # Exact reduction of z^(km)+z^(-km) in a field containing mu_(2Q).
    assert (auxiliary_prime - 1) % (2 * q) == 0
    generator = sp.primitive_root(auxiliary_prime)
    zeta = pow(generator, (auxiliary_prime - 1) // (2 * q), auxiliary_prime)
    matrix = [
        [
            (pow(zeta, (i + 1) * (j + 1), auxiliary_prime)
             + pow(zeta, -(i + 1) * (j + 1), auxiliary_prime))
            % auxiliary_prime
            for j in range(q - 1)
        ]
        for i in range(q - 1)
    ]
    assert determinant_mod_prime(matrix, auxiliary_prime) != 0

    # Every consecutive block of 2Q frequencies is complete modulo 2Q.
    for start in (1, q, q * q - 2 * q):
        residues = {(start + i) % (2 * q) for i in range(2 * q)}
        assert len(residues) == 2 * q


if __name__ == "__main__":
    for prime, auxiliary in ((5, 11), (7, 29), (11, 23)):
        check_prime(prime, auxiliary)
    print("two-vertical Tate layer-block checks passed")
