"""Check that an S3-equivariant cusp action fixing one cusp is scalar."""

import sympy as sp


def permutation_matrix(perm):
    matrix = sp.zeros(3)
    for j, i in enumerate(perm):
        matrix[i, j] = 1
    return matrix


def main() -> None:
    entries = sp.symbols("a0:9")
    t = sp.Matrix(3, 3, entries)
    generators = [
        permutation_matrix((1, 0, 2)),
        permutation_matrix((1, 2, 0)),
    ]
    equations = []
    for g in generators:
        equations.extend(list(t * g - g * t))

    p = sp.symbols("p")
    e0 = sp.Matrix([1, 0, 0])
    equations.extend(list(t * e0 - (p + 1) * e0))
    solution = sp.solve(equations, entries, dict=True)
    assert len(solution) == 1
    scalar = (p + 1) * sp.eye(3)
    assert sp.simplify(t.subs(solution[0]) - scalar) == sp.zeros(3)
    print("S3-equivariance plus T_p(c0)=(p+1)c0 forces T_p=(p+1)I.")


if __name__ == "__main__":
    main()
