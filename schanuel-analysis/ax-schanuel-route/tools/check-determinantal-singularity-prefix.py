#!/usr/bin/env python3
"""Exact audit: the D=21,p=23 prefix resonance is determinantal-smooth."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import gcd
from pathlib import Path

from flint import fmpz_mat, nmod_mat
import sympy as sp


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


pas = load("pascal_exact", "analyze-exact-pascal-boundary-staircase.py")


def submatrix(matrix: fmpz_mat, rows: list[int], columns: list[int]) -> fmpz_mat:
    return fmpz_mat([[int(matrix[i, j]) for j in columns] for i in rows])


def determinant_divisor(matrix: fmpz_mat) -> int:
    rank = matrix.nrows()
    answer = 0
    for columns in combinations(range(matrix.ncols()), rank):
        answer = gcd(answer, abs(int(submatrix(matrix, list(range(rank)), list(columns)).det())))
    return answer


def jacobian_of_maximal_minors(matrix: fmpz_mat, prime: int) -> nmod_mat:
    """Rows are gradients of all maximal minors in the matrix-entry space."""
    R, width = matrix.nrows(), matrix.ncols()
    gradients = []
    for chosen in combinations(range(width), R):
        chosen = list(chosen)
        gradient = [0] * (R * width)
        for i in range(R):
            for local_j, j in enumerate(chosen):
                rows = [u for u in range(R) if u != i]
                columns = [u for u in chosen if u != j]
                cofactor = int(submatrix(matrix, rows, columns).det())
                if (i + local_j) % 2:
                    cofactor = -cofactor
                gradient[i * width + j] = cofactor % prime
        gradients.append(gradient)
    return nmod_mat(gradients, prime)


def D21_audit() -> None:
    D, p = 21, 23
    h = pas.deep.scan.ceil_two_thirds(D) + 1
    T = pas.deep.scan.tau(D) - h
    labels, rational = pas.deep.an.top_matrix(D, h, None)
    primitive, _ = pas.deep.rees.primitive_matrix(rational, D, T)
    transformed = primitive * pas.pascal_frame(labels)
    first6 = submatrix(transformed, list(range(5)), list(range(6)))
    first7 = submatrix(transformed, list(range(5)), list(range(7)))

    mod6 = nmod_mat(
        [[int(first6[i, j]) % p for j in range(6)] for i in range(5)], p
    )
    assert mod6.rank() == 4
    # Rank <=4 in Mat_(5x6) has codimension 2; Jacobian rank 2 means this
    # arithmetic resonance lies on its smooth rank-exactly-four stratum.
    jacobian = jacobian_of_maximal_minors(first6, p)
    assert jacobian.rank() == 2

    divisor6 = determinant_divisor(first6)
    divisor7 = determinant_divisor(first7)
    assert pas.deep.rees.remove_small_primes(divisor6, D) == 23
    assert pas.deep.rees.remove_small_primes(divisor7, D) == 1


def arbitrary_vertical_prime_audit() -> None:
    # diag(N,1,...,1) with one zero extra column has maximal-minor gcd N.
    # Modulo every p|N it has rank R-1, hence is a smooth point of the
    # universal rank-drop variety.  Ambient singularity type cannot bound N.
    R, N, p = 3, 101, 101
    matrix = fmpz_mat([
        [N, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ])
    assert determinant_divisor(matrix) == N
    reduced = nmod_mat([[int(matrix[i, j]) % p for j in range(4)] for i in range(3)], p)
    assert reduced.rank() == R - 1
    # Rank <=2 in Mat_(3x4) has expected codimension two and is smooth here.
    assert jacobian_of_maximal_minors(matrix, p).rank() == 2


def unimodular_fitting_invariance_audit() -> None:
    matrix = fmpz_mat([[6, 10, 15], [5, 9, 14]])
    left = fmpz_mat([[1, 1], [0, 1]])
    right = fmpz_mat([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    assert abs(int(left.det())) == abs(int(right.det())) == 1
    assert determinant_divisor(matrix) == determinant_divisor(left * matrix * right)


def spacing_deformation_audit() -> None:
    # Under (K,S)=(hX,hY), a compatible row r and a coefficient column
    # of total degree d scale by h^(r-d).  Every minor is therefore a
    # Laurent monomial in h times its h=1 minor.
    h = sp.symbols("h")
    base = sp.Matrix([[2, 3, 5], [7, 11, 13]])
    rows = [1, 2]
    degrees = [8, 9, 11]
    scaled = sp.diag(*[h**r for r in rows]) * base * sp.diag(
        *[h ** (-d) for d in degrees]
    )
    for columns in combinations(range(3), 2):
        actual = sp.factor(scaled[:, list(columns)].det())
        expected = (
            h ** (sum(rows) - sum(degrees[j] for j in columns))
            * base[:, list(columns)].det()
        )
        assert sp.factor(actual - expected) == 0

    # Clearing a power of h and then saturating by h leaves the arithmetic
    # factor N.  Thus a bad prime is a vertical cylinder over G_m, not a
    # component supported only at h=0.
    N = 101
    cleared_minors = [N * h**7, 0, 0, 0]
    nonzero = [sp.Poly(x, h, domain=sp.ZZ) for x in cleared_minors if x]
    content = gcd(*[abs(int(poly.content())) for poly in nonzero])
    assert content == N

    # D=3 has tau=6, while the genuine compatible row e_2 has degree 5.
    # The common polynomial clearing h^(tau-r) gives coefficient weight
    # h^(tau-d), so its entire leading form dies at h=0.  A row-dependent
    # clearing by the unknown true degree is needed to preserve it.
    tau, row, true_degree = 6, 2, 5
    assert tau - true_degree == 1
    assert sp.limit(h ** (tau - true_degree), h, 0) == 0


def main() -> None:
    D21_audit()
    arbitrary_vertical_prime_audit()
    unimodular_fitting_invariance_audit()
    spacing_deformation_audit()
    print("PASS: D=21,p=23 is a smooth rank-four determinantal point")
    print("PASS: smooth determinantal pullbacks can carry an arbitrary vertical prime")
    print("PASS: unimodular row/column frames preserve the maximal Fitting ideal")
    print("PASS: h-spacing gives Laurent diagonal equivalence, not removal of bad primes")


if __name__ == "__main__":
    main()
