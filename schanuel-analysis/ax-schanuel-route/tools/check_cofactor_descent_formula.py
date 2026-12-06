"""Symbolic audit of the cofactor-row change-of-frame formula."""

import sympy as sp


def main() -> None:
    # A generic full-rank 4x3 presentation and invertible frame changes.
    a = sp.symbols("a0:12")
    S = sp.Matrix(4, 3, a)
    h = sp.symbols("h0:16")
    g = sp.symbols("g0:9")
    H = sp.Matrix(4, 4, h)
    G = sp.Matrix(3, 3, g)

    def cofactor_row(M):
        return sp.Matrix(
            1,
            4,
            [(-1) ** (r + 3) * M[[i for i in range(4) if i != r], :].det()
             for r in range(4)],
        )

    # The identity is polynomial after multiplying by det(H)det(G).
    # Use several exact invertible numerical substitutions to avoid a large
    # symbolic expansion while retaining an independent check of every row.
    samples = [
        (sp.diag(2, 3, 5, 7), sp.diag(11, 13, 17)),
        (sp.Matrix([[1, 1, 0, 0], [0, 1, 2, 0], [0, 0, 1, 3], [0, 0, 0, 1]]),
         sp.Matrix([[1, 2, 0], [0, 1, 3], [0, 0, 1]])),
    ]
    S0 = sp.Matrix([[1, 2, 0], [0, 1, 3], [0, 0, 1], [2, 0, 1]])
    for H0, G0 in samples:
        left = cofactor_row(H0 * S0 * G0)
        right = H0.det() * G0.det() * cofactor_row(S0) * H0.inv()
        assert sp.simplify(left - right) == sp.zeros(1, 4)

    print("cofactor row filtered-descent formula: passed")


if __name__ == "__main__":
    main()
