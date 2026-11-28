"""Exact low-memory check of the Groebner--Morse/HPT contraction formulas."""

from fractions import Fraction

from sympy import Matrix, eye, zeros


def one_norm(matrix: Matrix) -> int:
    return max(sum(abs(matrix[i, j]) for i in range(matrix.rows))
               for j in range(matrix.cols))


def main() -> None:
    # A two-term complex with d0 h0 = h0 d0 = D0 id.
    d0 = 2 * eye(3)
    h0 = eye(3)
    D0 = 2

    # Strictly lower-filtration perturbation.  Its cube vanishes, while its
    # square is nonzero, so all three terms in the finite series are used.
    delta = Matrix([[0, 0, 0], [3, 0, 0], [5, -2, 0]])
    assert delta**2 != zeros(3)
    assert delta**3 == zeros(3)
    d = d0 + delta
    L = 3

    H = zeros(3)
    for n in range(L):
        H += (-1)**n * D0**(L - 1 - n) * h0 * (delta * h0)**n

    charge = D0**L
    assert d * H == charge * eye(3)
    assert H * d == charge * eye(3)

    # Path expansion of (I + delta/D0)^(-1), cleared by D0^L.
    finite_inverse = zeros(3)
    for n in range(L):
        finite_inverse += ((-delta) / D0)**n
    assert (eye(3) + delta / D0) * finite_inverse == eye(3)
    assert H == D0**(L - 1) * h0 * finite_inverse

    # Conservative path ledger: length <=2, branching <=2, cleared edge
    # weight <=5.  Formula (3.1) safely dominates the actual h0 norm.
    ell, branching, weight = 2, 2, 5
    path_bound = (ell + 1) * branching**ell * weight**ell
    assert one_norm(h0) <= path_bound

    # The elementary norm estimate underlying (4.4).
    hpt_bound = sum(
        D0**(L - 1 - n) * one_norm(h0) ** (n + 1)
        * one_norm(delta) ** n
        for n in range(L)
    )
    assert one_norm(H) <= hpt_bound

    # Strict filtration lowering alone does not give a linear denominator
    # budget when the level-s contraction costs D^s.
    D = 2
    quadratic_denominators = {}
    path_weight = Fraction(1)
    for level in range(1, 9):
        path_weight *= Fraction(1, D**level)
        expected = D ** (level * (level + 1) // 2)
        assert path_weight.denominator == expected
        quadratic_denominators[level] = expected

    print("PASS Groebner--Morse controlled contraction")
    print(f"nilpotence_depth={L}, charge={charge}")
    print(f"actual_H_norm={one_norm(H)}, elementary_bound={hpt_bound}")
    print(f"path_bound={path_bound}")
    print(f"quadratic_denominator_witness={quadratic_denominators}")


if __name__ == "__main__":
    main()
