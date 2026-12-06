"""Ideal-valued residual border audit for Note 881."""

import sympy as sp


mu = sp.symbols("mu")


def chain_border(blocks: int, residual):
    matrix = sp.zeros(blocks + 1)
    for index in range(blocks):
        matrix[index, index] = 7
        matrix[index, index + 1] = 1
    matrix[blocks, blocks] = residual
    return matrix


def main() -> None:
    for blocks in range(1, 12):
        residual = mu + sp.Symbol(f"g{blocks}")
        matrix = chain_border(blocks, residual)
        assert sp.simplify(matrix.det() - 7**blocks * residual) == 0
        assert matrix[:blocks, 1 : blocks + 1].det() == 1

        # Local ideal dependence: changing a local generator by a unit leaves
        # the determinant/Fitting support unchanged.
        unit = sp.Symbol(f"u{blocks}")
        changed = chain_border(blocks, unit * residual)
        assert sp.factor(changed.det() - 7**blocks * unit * residual) == 0

    # The split presentation has no unit complementary minor at the closed
    # (7,mu) point, while the bordered one does.
    split = sp.diag(7, mu)
    bordered = sp.Matrix([[7, 1], [0, mu]])
    assert split.det() == bordered.det() == 7 * mu
    assert bordered[0, 1] == 1

    print("ideal-valued Cartan border realizes residual-dependent Fitting support: passed")


if __name__ == "__main__":
    main()
