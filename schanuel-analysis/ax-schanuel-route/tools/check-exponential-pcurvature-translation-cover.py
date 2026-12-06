#!/usr/bin/env python3
"""Finite-field regression checks for Note 1588."""


def poly_add(left, right, p):
    out = dict(left)
    for degree, value in right.items():
        out[degree] = (out.get(degree, 0) + value) % p
        if out[degree] == 0:
            del out[degree]
    return out


def poly_derivative(poly, p):
    return {degree - 1: (degree * value) % p
            for degree, value in poly.items()
            if degree and (degree * value) % p}


def poly_multiply(left, right, p):
    out = {}
    for i, x in left.items():
        for j, y in right.items():
            out[i + j] = (out.get(i + j, 0) + x * y) % p
    return {degree: value for degree, value in out.items() if value}


def connection_operator(poly, potential_derivative, p):
    return poly_add(poly_derivative(poly, p),
                    {k: -v % p for k, v in
                     poly_multiply(potential_derivative, poly, p).items()}, p)


def iterate_connection(poly, potential_derivative, p):
    out = poly
    for _ in range(p):
        out = connection_operator(out, potential_derivative, p)
    return out


def check_restricted_power():
    for p in (2, 3, 5, 7, 11):
        for a_degree in range(2 * p + 2):
            for b_degree in range(-p - 2, p + 3):
                # D=d/da+b*d/db.  Represent a monomial by its a-polynomial;
                # Euler acts as the scalar b_degree.
                poly = {a_degree: 1}
                out = poly
                for _ in range(p):
                    out = poly_add(poly_derivative(out, p),
                                   {k: b_degree * v % p for k, v in out.items()}, p)
                euler = {a_degree: b_degree % p} if b_degree % p else {}
                assert out == euler
    print("[ok] D^[p]=b*d/db on all tested Laurent monomials")


def check_connection_and_pullback():
    for p in (2, 3, 5, 7, 11):
        # Base connection d-da: potential derivative is 1, so p-curvature
        # is multiplication by -1.
        for degree in range(2 * p + 1):
            test = {degree: 1}
            got = iterate_connection(test, {0: 1}, p)
            expected = {degree: (-1) % p}
            assert got == expected

        # Pull back by a=z^m.  For p not dividing m, curvature is
        # multiplication by -(m*z^(m-1))^p and is nonzero.
        for m in range(1, p):
            fp = {m - 1: m % p}
            got = iterate_connection({0: 1}, fp, p)
            expected = {p * (m - 1): -(m ** p) % p}
            assert got == expected
            assert got

        # Frobenius a=z^p has derivative zero and trivial pullback.
        assert iterate_connection({0: 1}, {}, p) == {}
    print("[ok] curvature is -1, survives separable pullback, and dies only after Frobenius")


def check_no_nonzero_formal_solution():
    for p in (2, 3, 5, 7, 11, 13):
        for initial in range(1, p):
            coeffs = [initial]
            for k in range(p - 1):
                coeffs.append(coeffs[-1] * pow(k + 1, -1, p) % p)
            assert coeffs[-1] != 0
            # The coefficient equation at k=p-1 is 0*c_p=c_(p-1).
            assert (p * 0 - coeffs[-1]) % p != 0
    print("[ok] y'=y has no formal solution through a nonzero F_p point")


def check_restricted_closure_dimension():
    # In the ordered basis (d/da_i, E_i), D_i=(e_i,e_i) and
    # D_i^[p]=E_i=(0,e_i).  These 2n vectors have full rank.
    import sympy as sp
    for n in range(1, 9):
        columns = []
        for i in range(n):
            column = [0] * (2 * n)
            column[i] = 1
            column[n + i] = 1
            columns.append(column)
        for i in range(n):
            column = [0] * (2 * n)
            column[n + i] = 1
            columns.append(column)
        matrix = sp.Matrix(2 * n, 2 * n,
                           lambda row, col: columns[col][row])
        assert matrix.det() == 1
    print("[ok] the restricted closure of D is the full tangent bundle")


if __name__ == "__main__":
    check_restricted_power()
    check_connection_and_pullback()
    check_no_nonzero_formal_solution()
    check_restricted_closure_dimension()
    print("All Note 1588 checks passed.")
