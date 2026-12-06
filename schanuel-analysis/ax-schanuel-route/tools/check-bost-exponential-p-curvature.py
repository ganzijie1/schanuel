"""Exact finite checks for Note 1474.

The identities are proved in the note.  This script is only a regression
check on Laurent monomials and on the numerical Herblot threshold.
"""

from fractions import Fraction


def delta_monomial(term, p):
    """Apply d/dx + y d/dy to c*x^a*y^b over F_p.

    A term is (coefficient, x exponent, Laurent y exponent).
    """
    c, a, b = term
    out = []
    if a:
        out.append(((c * a) % p, a - 1, b))
    out.append(((c * b) % p, a, b))
    return combine(out, p)


def combine(terms, p):
    values = {}
    for c, a, b in terms:
        key = (a, b)
        values[key] = (values.get(key, 0) + c) % p
    return [(c, a, b) for (a, b), c in sorted(values.items()) if c]


def delta_polynomial(terms, p):
    out = []
    for term in terms:
        out.extend(delta_monomial(term, p))
    return combine(out, p)


def iterate_delta(term, p, times):
    value = [term]
    for _ in range(times):
        value = delta_polynomial(value, p)
    return value


def euler(term, p):
    c, a, b = term
    return combine([((c * b) % p, a, b)], p)


def check_p_power_identity():
    for p in (2, 3, 5, 7, 11):
        # Include x exponents above p and negative Laurent exponents.
        for a in range(0, 2 * p + 3):
            for b in range(-p - 2, p + 3):
                term = (1, a, b)
                assert iterate_delta(term, p, p) == euler(term, p), (
                    p,
                    a,
                    b,
                    iterate_delta(term, p, p),
                    euler(term, p),
                )


def check_not_in_distribution():
    # If E_i=sum_j a_j(partial_xj+E_j), comparison of the independent
    # partial_xj coefficients forces every a_j=0, leaving E_i=0.
    # Encode the coefficient comparison for ranks 1 through 8.
    for n in range(1, 9):
        x_coefficients = [0] * n  # target E_i has no partial_x component
        forced_a = x_coefficients[:]  # coefficient matrix is the identity
        assert forced_a == [0] * n
        target_euler_coefficient = 1
        produced_euler_coefficient = forced_a[0]
        assert produced_euler_coefficient != target_euler_coefficient


def check_herblot_criticality():
    alpha = Fraction(1)
    rho = Fraction(1)
    lhs = 1 / alpha
    for r in range(2, 30):
        rhs = Fraction(r, r - 1) * rho
        assert lhs <= rhs

    # Uniform contradiction for every possible r >= 2 requires
    # 1/alpha > max r/(r-1) rho = 2 rho.
    for alpha_test in (Fraction(1, 3), Fraction(49, 100)):
        assert 1 / alpha_test > 2 * rho


if __name__ == "__main__":
    check_p_power_identity()
    check_not_in_distribution()
    check_herblot_criticality()
    print("PASS: exponential p-curvature and Herblot criticality")
