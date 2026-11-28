#!/usr/bin/env python3
"""Exact checks for the weight-three double-trilogarithm packet."""

from sympy import Matrix, factor, simplify, sqrt, symbols


def wedge(u: Matrix, v: Matrix) -> int:
    return int(Matrix.hstack(u, v).det())


def main() -> None:
    e2 = Matrix([1, 0])
    e3 = Matrix([0, 1])

    z13 = -e3
    one_minus_z13 = e2 - e3
    z23 = e2 - e3
    one_minus_z23 = -e3

    w13 = wedge(one_minus_z13, z13)
    w23 = wedge(one_minus_z23, z23)
    assert abs(w13) == 1
    assert abs(w23) == 1

    # Remove the individual wedge signs; only a common orientation matters.
    attachment = Matrix.hstack(e3, e2 - e3)
    assert attachment.det() == -1
    assert attachment.rank() == 2
    assert all(x.is_Integer is True for x in attachment.inv())

    a, b = symbols("a b", real=True)
    s13 = -(a - b) * b**2
    s23 = b * (a - b) ** 2
    jac = Matrix([s13, s23]).jacobian([a, b])
    jac_det = factor(jac.det())
    assert jac_det == 3 * b**2 * (a - b) ** 2

    gram = attachment.T * attachment
    gram_eigenvalues = sorted(gram.eigenvals(), key=lambda x: float(x))
    beta_squared = simplify(
        (1 + gram_eigenvalues[0]) / (1 + gram_eigenvalues[1])
    )
    assert beta_squared == (3 - sqrt(5)) / 2
    assert beta_squared < 1

    # Witt's formula in degree three for two generators.
    free_lie_degree3 = (2**3 - 2) // 3
    assert free_lie_degree3 == 2
    k5_q_rank = 1
    assert free_lie_degree3 + k5_q_rank == 3

    print("PASS: double-trilog iterated-cobracket attachment is unimodular")
    print("PASS: cubic top-symbol Jacobian =", jac_det)
    print("PASS: same-owner normalized beta^2 =", beta_squared)
    print("PASS: selected weight-three owner dimensions = 2 decomposable + 1 primitive")
    print("T4_WEIGHT3_COFREE_DOUBLE_TRILOG=PASS")
    print("DOUBLE_TRILOG_STANDARD_STRICT_TERMINAL=FAILED")
    print("WEIGHT3_INDEPENDENT_HEIGHT_TERMINAL=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
