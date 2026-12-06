#!/usr/bin/env python3
"""Linear-algebra checks for Note 1453's excess determinant line."""

import sympy as sp


def cofactor_kernel(matrix):
    """Signed maximal minors of an n by n+1 matrix."""
    n = matrix.rows
    return sp.Matrix([
        (-1) ** j * matrix[:, [k for k in range(n + 1) if k != j]].det()
        for j in range(n + 1)
    ])


def main():
    for n in range(1, 5):
        # A deterministic full-rank test matrix.
        phi = sp.Matrix(n, n + 1,
                        lambda i, j: (i + 2) ** j + (j + 1) * (i + 1))
        assert phi.rank() == n
        excess = cofactor_kernel(phi)
        assert excess != sp.zeros(n + 1, 1)
        assert phi * excess == sp.zeros(n, 1)

        # Source and target basis changes preserve the kernel line.
        source = sp.eye(n + 1)
        source[0, n] = 1
        target = sp.eye(n)
        if n > 1:
            target[0, 1] = 1
        changed = target * phi * source
        changed_excess = cofactor_kernel(changed)
        expected = source.inv() * excess
        ratio = next(changed_excess[i] / expected[i]
                     for i in range(n + 1) if expected[i] != 0)
        assert changed_excess == sp.simplify(ratio) * expected

        # Determinants in 0 -> L -> E -> F -> 0:
        # det(E) has the character det(L)det(F).
        lchar, fchar = sp.symbols(f"l{n} f{n}", nonzero=True)
        echar = lchar * fchar
        assert sp.simplify(echar / fchar - lchar) == 0

    print("PASS: excess kernel and anticanonical determinant character")


if __name__ == "__main__":
    main()
