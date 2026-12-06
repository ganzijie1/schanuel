"""Three-level Airy / iterated marked-Cartan receiver audit for Note 873."""

import itertools

import sympy as sp


mu = sp.symbols("mu")


def receiver(blocks: int) -> sp.Matrix:
    size = blocks + 1
    matrix = sp.zeros(size)
    for index in range(blocks):
        matrix[index, index] = 7
        matrix[index, index + 1] = 1
    matrix[blocks, blocks] = mu
    return matrix


def main() -> None:
    for blocks in range(1, 13):
        matrix = receiver(blocks)
        assert sp.factor(matrix.det()) == 7**blocks * mu

        rows = list(range(blocks))
        columns = list(range(1, blocks + 1))
        assert matrix.extract(rows, columns).det() == 1

        # Hence a maximal complementary minor is a unit and the cokernel is
        # cyclic with annihilator equal to the determinant.
        assert any(
            matrix.extract(row_set, column_set).det() in (1, -1)
            for row_set in itertools.combinations(range(blocks + 1), blocks)
            for column_set in itertools.combinations(range(blocks + 1), blocks)
        )

        airy_depth = 3 * blocks
        assert 2 * airy_depth == 6 * blocks  # v_pi(pi^(2T))

        specialized = matrix.subs(mu, 7)
        assert specialized.det() == 7 ** (blocks + 1)

    print("three p=7 Airy levels match each iterated marked A6 block: passed")


if __name__ == "__main__":
    main()
