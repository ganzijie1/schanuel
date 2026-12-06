"""Marked A_(p-1) Cartan transmitter audit for Note 872."""

import itertools

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


mu = sp.symbols("mu")


def cartan_a(rank: int) -> sp.Matrix:
    matrix = sp.zeros(rank)
    for index in range(rank):
        matrix[index, index] = 2
        if index + 1 < rank:
            matrix[index, index + 1] = -1
            matrix[index + 1, index] = -1
    return matrix


def main() -> None:
    for p in (3, 5, 7, 11, 13):
        rank = p - 1
        cartan = cartan_a(rank)
        assert cartan.det() == p

        smith = smith_normal_form(cartan, domain=ZZ)
        diagonal = [abs(smith[index, index]) for index in range(rank)]
        assert diagonal == [1] * (rank - 1) + [p]

        endpoint = sp.zeros(rank, 1)
        endpoint[0, 0] = 1
        inverse_endpoint = cartan.inv() * endpoint
        expected = sp.Matrix([sp.Rational(rank - index, p) for index in range(rank)])
        assert inverse_endpoint == expected

        bordered = sp.zeros(p)
        bordered[:rank, :rank] = cartan
        bordered[:rank, rank] = endpoint
        bordered[rank, rank] = mu
        assert sp.factor(bordered.det()) == p * mu

        rows = list(range(rank))
        columns = list(range(rank - 1)) + [rank]
        assert bordered.extract(rows, columns).det() == 1

        # The unit complementary minor makes Fitt_1 the unit ideal, while
        # the split block has no unit maximal complementary minor locally at
        # (p,mu).
        assert any(
            bordered.extract(row_set, column_set).det() in (1, -1)
            for row_set in itertools.combinations(range(p), rank)
            for column_set in itertools.combinations(range(p), rank)
        )

    print("marked A_(p-1) Cartan lattice realizes the cyclic p*mu transmitter: passed")


if __name__ == "__main__":
    main()
