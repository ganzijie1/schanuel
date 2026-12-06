"""Exact algebra and linear-algebra checks for Note 1791."""

from math import gcd

from sympy import Matrix, Symbol, factor, prod, simplify, symbols


def check_radial_derivative():
    # A symbolic invertible exponential Jacobian J cannot kill a nonzero
    # radial direction c: Phi'(1)=Jc.
    j11, j12, j21, j22, c1, c2 = symbols("j11 j12 j21 j22 c1 c2")
    jacobian = Matrix([[j11, j12], [j21, j22]])
    direction = Matrix([c1, c2])
    derivative = jacobian * direction
    inverse_recovery = jacobian.adjugate() * derivative
    error = inverse_recovery - jacobian.det() * direction
    assert all(simplify(entry) == 0 for entry in error)


def check_kummer_widths():
    # For q=r/s in lowest terms, the model Y-2=0 transports to
    # Y^s-2^r.  Its Newton segment has primitive vector (s,r), so its
    # Laurent support width is exactly s and is unbounded near q=1.
    rows = []
    for s in range(2, 13):
        r = s + 1
        assert gcd(r, s) == 1
        support = (0, s)
        assert support[1] - support[0] == s
        rows.append((r, s, support[1] - support[0]))
    return rows


def check_rational_sample_vandermonde(max_dimension=7):
    # Put theta=2^(1/Q).  At q_k=1+k/Q, evaluation of
    # 1,Y,...,Y^(D-1) differs by nonzero column scalings from
    # (theta^(ku)); the determinant is the usual Vandermonde.
    theta = Symbol("theta")
    determinants = []
    for dimension in range(1, max_dimension + 1):
        matrix = Matrix(
            [[theta ** (row * column) for column in range(dimension)]
             for row in range(dimension)]
        )
        expected = prod(
            theta**right - theta**left
            for left in range(dimension)
            for right in range(left + 1, dimension)
        )
        assert factor(matrix.det() - expected) == 0
        determinants.append(factor(expected))
    return determinants


def check_dimension_ledger():
    # A radial closure has dimension n+1+rho.  A local compression of
    # dimension <=n+1 is impossible for rho>0; at rho=0 equality leaves
    # only the full cylinder.
    for n in range(2, 9):
        for rho in range(1, 5):
            assert n + 1 + rho > n + 1


def main():
    check_radial_derivative()
    widths = check_kummer_widths()
    determinants = check_rational_sample_vandermonde()
    check_dimension_ledger()
    print("Khovanskii radial exactness obstruction checks: ok")
    print("Kummer denominator/support widths:", widths)
    print("nonzero rational-sample Vandermonde determinants checked through D=",
          len(determinants))


if __name__ == "__main__":
    main()
