#!/usr/bin/env python3
"""Exact symbolic checks for Note 2018's conicality audit."""

import sympy as sp


def quadric_countermodel():
    m = sp.symbols("m", nonzero=True)
    for n in range(2, 8):
        x = sp.symbols(f"x1:{n+1}")
        y = sp.symbols(f"y1:{n+1}")
        z = sp.symbols("z")
        squares_x = sum(v**2 for v in x[:-1])
        squares_y = sum(v**2 for v in y[:-1])
        F = x[-1]-squares_x

        # Smoothness and nonhomogeneity.
        assert sp.diff(F, x[-1]) == 1
        degrees = {sum(mon) for mon, _ in sp.Poly(F, *x).terms()}
        assert degrees == {1, 2}

        # Scaling x -> y/m and clearing m^2 gives the image equation.
        image = sp.expand(m**2 * F.subs(dict(zip(x, [v/m for v in y]))))
        assert sp.simplify(image-(m*y[-1]-squares_y)) == 0

        # Every image has the same linear tangent cone y_n=0 at zero.
        linear = sum(term for term in sp.Add.make_args(image)
                     if sp.Poly(term, *y).total_degree() == 1)
        assert sp.expand(linear-m*y[-1]) == 0

        # The homogenized projective quadric has partials generating all
        # projective coordinates, hence has no projective singular point.
        projective = x[-1]*z-squares_x
        partials = [sp.diff(projective, v) for v in (*x, z)]
        generated_coordinates = set()
        for partial in partials:
            for variable in (*x, z):
                if sp.simplify(partial/variable).is_number:
                    generated_coordinates.add(variable)
        assert generated_coordinates == set((*x, z))


def generic_selected_point_and_return():
    m = sp.symbols("m")
    for n in range(2, 8):
        t = sp.symbols(f"t1:{n}")
        S = sum(v**2 for v in t)
        selected = (*t, S)
        value_at_multiple = sp.expand(
            m*selected[-1]-sum((m*v)**2 for v in selected[:-1]))
        assert sp.factor(value_at_multiple) == -m*(m-1)*S

        # No affine-linear relation vanishes at the generic tuple: after
        # substituting X_n=S, all coefficients must be zero.
        q = sp.symbols(f"q0:{n+1}")
        linear_relation = q[0] + sum(q[j+1]*selected[j]
                                     for j in range(n))
        polynomial = sp.Poly(linear_relation, *t)
        equations = polynomial.coeffs()
        solution = sp.solve(equations, q, dict=True)
        assert solution == [{coefficient: 0 for coefficient in q}]

        # Deleting t_k retains the other n-2 independent parameters plus S,
        # and t_k satisfies the displayed monic quadratic recovery equation.
        for k, tk in enumerate(t):
            other_square_sum = sum(v**2 for j, v in enumerate(t) if j != k)
            recovery = sp.expand(tk**2-(S-other_square_sum))
            assert recovery == 0


def euler_obstruction():
    for n in range(2, 8):
        x = sp.symbols(f"x1:{n+1}")
        squares = sum(v**2 for v in x[:-1])
        F = x[-1]-squares
        E_F = sp.expand(sum(v*sp.diff(F, v) for v in x))
        assert E_F == x[-1]-2*squares
        remainder = sp.rem(E_F, F, x[-1])
        assert sp.expand(remainder+squares) == 0


def discrete_scaling_eigenvalue_test():
    m = sp.Integer(2)
    x1, x2 = sp.symbols("x1 x2")
    c0, c1, c2, c3 = sp.symbols("c0:4")
    pieces = [c0, c1*x1, c2*x1*x2, c3*x1**3]
    F = sum(pieces)
    c = sp.symbols("c")
    eigen_equation = sp.Poly(
        sp.expand(F.subs({x1: m*x1, x2: m*x2})-c*F), x1, x2)
    coefficients = dict(eigen_equation.terms())
    assert sp.simplify(coefficients[(0, 0)]-c0*(1-c)) == 0
    assert sp.simplify(coefficients[(1, 0)]-c1*(2-c)) == 0
    assert sp.simplify(coefficients[(1, 1)]-c2*(4-c)) == 0
    assert sp.simplify(coefficients[(3, 0)]-c3*(8-c)) == 0
    # The four scaling eigenvalues are distinct, so an eigenpolynomial can
    # have nonzero terms in only one homogeneous degree.
    assert len({1, 2, 4, 8}) == 4


def nongeneric_radial_line():
    m, u = sp.symbols("m u")
    x1, x2, x3 = sp.symbols("x1 x2 x3")
    H = x3-x1*x2
    assert sp.diff(H, x3) == 1
    assert H.subs({x1: m*u, x2: 0, x3: 0}) == 0
    degrees = {sum(mon) for mon, _ in sp.Poly(H, x1, x2, x3).terms()}
    assert degrees == {1, 2}


def main():
    quadric_countermodel()
    generic_selected_point_and_return()
    euler_obstruction()
    discrete_scaling_eigenvalue_test()
    nongeneric_radial_line()
    print("Note 2018 conicality audit: PASS")


if __name__ == "__main__":
    main()
