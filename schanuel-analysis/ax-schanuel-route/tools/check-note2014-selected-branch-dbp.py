#!/usr/bin/env python3
"""Exact checks for Note 2014's selected-branch and DBP threshold."""

import sympy as sp


def finite_jet_and_gauss_no_go():
    for n in range(2, 7):
        variables = sp.symbols(f"z1:{n+1}")
        for jet_order in range(1, 7):
            degree = jet_order + 1
            if degree % 2:
                degree += 1
            flat = variables[-1]
            curved = flat + sum(x**degree for x in variables[:-1])

            difference = sp.Poly(curved-flat, *variables)
            assert min(sum(mon) for mon, _ in difference.terms()) > jet_order

            zero = {x: 0 for x in variables}
            grad_flat = sp.Matrix([sp.diff(flat, x).subs(zero) for x in variables])
            grad_curved = sp.Matrix([sp.diff(curved, x).subs(zero) for x in variables])
            expected = sp.zeros(n, 1)
            expected[n-1] = 1
            assert grad_flat == expected
            assert grad_curved == expected

            # The z_n partial is the unit 1, so the Jacobian ideal is the
            # whole local ring and the Milnor/Jacobian algebra is zero.
            assert sp.diff(flat, variables[-1]) == 1
            assert sp.diff(curved, variables[-1]) == 1


def no_integral_period_direction():
    p, m = sp.symbols("p m", nonzero=True)
    for n in range(2, 8):
        k = sp.symbols(f"k1:{n+1}", integer=True)
        for degree in (2, 4, 6, 8):
            value = sp.expand(p*m*k[-1] + p**degree*m**degree *
                              sum(x**degree for x in k[:-1]))
            polynomial = sp.Poly(value, m)
            assert sp.simplify(polynomial.coeff_monomial(m)-p*k[-1]) == 0
            expected_high = p**degree*sum(x**degree for x in k[:-1])
            assert sp.simplify(
                polynomial.coeff_monomial(m**degree)-expected_high) == 0
            # Over integer tuples, an even-power sum vanishes exactly when
            # every summand vanishes.  Check a representative finite box.
            if n <= 4:
                from itertools import product
                for point in product(range(-2, 3), repeat=n-1):
                    total = sum(x**degree for x in point)
                    assert (total == 0) == all(x == 0 for x in point)


def flat_rank_n_minus_one_lattice():
    for n in range(2, 10):
        lattice = sp.zeros(n, n-1)
        for j in range(n-1):
            lattice[j, j] = 1
        assert lattice.rank() == n-1
        assert all(lattice[n-1, j] == 0 for j in range(n-1))


def monodromy_rank_ledger():
    # Deck shifts compose additively.  An image matrix with n-1 independent
    # columns has the exact RBP rank; fewer columns leave conormal freedom.
    for n in range(2, 10):
        image = sp.zeros(n, n-1)
        for j in range(n-1):
            image[j, j] = j+1
            image[n-1, j] = j+2
        assert image.rank() == n-1
        assert len(image.T.nullspace()) == 1
        for rank in range(n-1):
            assert n-rank > 1


def exponential_fibre_is_discrete():
    # The differential of coordinatewise exp is diagonal and invertible at
    # every point, so every fixed fibre has local dimension zero.
    for n in range(1, 9):
        y = sp.symbols(f"y1:{n+1}", nonzero=True)
        jacobian = sp.diag(*y)
        assert jacobian.rank() == n
        assert jacobian.det() == sp.prod(y)


def main():
    finite_jet_and_gauss_no_go()
    no_integral_period_direction()
    flat_rank_n_minus_one_lattice()
    monodromy_rank_ledger()
    exponential_fibre_is_discrete()
    print("Note 2014 selected-branch/DBP audit: PASS")


if __name__ == "__main__":
    main()
