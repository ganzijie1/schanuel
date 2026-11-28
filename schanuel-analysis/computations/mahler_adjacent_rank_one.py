"""Symbolic audit of Mahler's adjacent rank-one transfer factorization."""

import sympy as sp


def audit(dimension: int):
    assert dimension >= 2
    z = sp.symbols("z")
    beta = sp.Matrix(1, dimension - 1, sp.symbols(f"b0:{dimension - 1}"))
    gamma = sp.Matrix(dimension - 1, 1, sp.symbols(f"c0:{dimension - 1}"))
    identity = sp.eye(dimension - 1)
    left = sp.eye(dimension)
    left[0, 1:] = beta
    boundary = sp.diag(z, *([1] * (dimension - 1)))
    right = sp.eye(dimension)
    right[1:, 0] = gamma
    transfer = left * boundary * right
    assert sp.expand(transfer[0, 0]) == z + (beta * gamma)[0]
    assert transfer.det() == z
    assert transfer == sp.Matrix.vstack(
        sp.Matrix.hstack(sp.Matrix([[z + (beta * gamma)[0]]]), beta),
        sp.Matrix.hstack(gamma, identity),
    )
    print({"dimension": dimension, "determinant": transfer.det()}, flush=True)


if __name__ == "__main__":
    for size in range(2, 9):
        audit(size)
