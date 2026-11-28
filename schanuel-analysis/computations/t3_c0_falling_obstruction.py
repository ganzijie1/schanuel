"""Exact obstruction to triangularizing C0 by the falling color basis.

C0 is the Euler operator on degree <= B polynomials evaluated at 2^j.  The
falling evaluation matrix E has columns (j)_s.  If E^{-1} C0 E had preserved
either degree filtration, it would be triangular.  It is already genuinely
two-sided and nonintegral for B=2.
"""

from math import lcm

from sympy import Matrix, diag


def falling(j, s):
    out = 1
    for i in range(s):
        out *= j - i
    return out


def conjugated_c0(B):
    vandermonde = Matrix(
        [[2 ** (j * m) for m in range(B + 1)] for j in range(B + 1)]
    )
    c0 = vandermonde * diag(*range(B + 1)) * vandermonde.inv()
    evaluation = Matrix(
        [[falling(j, s) for s in range(B + 1)] for j in range(B + 1)]
    )
    conjugated = evaluation.inv() * c0 * evaluation
    denominator = 1
    for entry in conjugated:
        denominator = lcm(denominator, int(entry.q))
    below = [(i, j, conjugated[i, j]) for i in range(B + 1)
             for j in range(B + 1) if i > j and conjugated[i, j] != 0]
    above = [(i, j, conjugated[i, j]) for i in range(B + 1)
             for j in range(B + 1) if i < j and conjugated[i, j] != 0]
    return conjugated, denominator, below, above


if __name__ == "__main__":
    for B in range(1, 6):
        matrix, denominator, below, above = conjugated_c0(B)
        if B >= 2:
            assert below and above
            assert denominator > 1
        print(
            {
                "B": B,
                "denominator": denominator,
                "below_entries": len(below),
                "above_entries": len(above),
                "matrix": matrix.tolist() if B <= 2 else "omitted",
            }
        )
