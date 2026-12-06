#!/usr/bin/env python3
"""Formal symbolic audit of the corrected outer-Gaussian coefficient."""

import sympy as sp


def assert_rational_zero(expression, generator):
    numerator = sp.together(sp.expand(expression)).as_numer_denom()[0]
    assert sp.Poly(sp.expand(numerator), generator).is_zero


def gaussian_expectation(polynomial, variable, mean):
    """Expectation of a cubic polynomial under N(mean,1)."""
    replacements = {
        variable ** 3: mean ** 3 + 3 * mean,
        variable ** 2: mean ** 2 + 1,
        variable: mean,
    }
    poly = sp.Poly(sp.expand(polynomial), variable)
    result = 0
    for (power,), coefficient in poly.terms():
        if power == 0:
            moment = 1
        elif power == 1:
            moment = replacements[variable]
        elif power == 2:
            moment = replacements[variable ** 2]
        elif power == 3:
            moment = replacements[variable ** 3]
        else:
            raise AssertionError("unexpected Gaussian moment")
        result += coefficient * moment
    return sp.factor(result)


def check_outer_expansion():
    alpha, z, s = sp.symbols("alpha z s", positive=True)
    sigma = sp.symbols("sigma", nonzero=True)
    I = sp.I

    # Contributions at relative R^-1/2 after u=R exp(i s/sqrt(R)).
    # They come respectively from the outer exponential, the branch
    # logarithm, q^-1/2, and the corrected Legendre endpoint.
    correction = (
        -I * s ** 3 / 6
        - sigma * I * alpha * z * s ** 2 / 4
        - I * alpha * z ** 2 * s
        - sp.Rational(2, 3) * sigma * I * alpha * z ** 3
        + sigma * I * z
        + I * s / 4
        - sigma * I / (16 * alpha * z)
    )
    mean = sigma * alpha * z
    average = gaussian_expectation(correction, s, mean)
    average = sp.expand(average).subs(sigma ** 3, sigma).subs(sigma ** 2, 1)

    K = (-sp.Rational(5, 12) * alpha ** 3 * z ** 3
         - alpha ** 2 * z ** 3
         - sp.Rational(2, 3) * alpha * z ** 3
         - alpha * z / 2 + z - 1 / (16 * alpha * z))
    assert sp.simplify(average - sigma * I * K) == 0

    beta = alpha + alpha ** 2 / 2
    # Completing the shifted outer Gaussian produces exp(alpha^2 z^2/2).
    completed = sp.expand(alpha * z ** 2 + mean ** 2 / 2 - beta * z ** 2)
    assert sp.simplify(completed.subs(sigma ** 2, 1)) == 0
    return K, beta


def check_seven_moment_jet():
    alpha, delta = sp.symbols("alpha delta", positive=True)
    I = sp.I
    K, beta = check_outer_expansion()
    z_symbol = next(symbol for symbol in K.free_symbols if symbol.name == "z")
    alpha_symbol = next(symbol for symbol in K.free_symbols if symbol.name == "alpha")
    K = K.subs(alpha_symbol, alpha)
    K1 = sp.simplify(K.subs(z_symbol, 1))
    # A_0(z)=z^-1/2 exp(beta z^2), z=exp(tau/2).
    logarithmic_slope = beta.subs(alpha_symbol, alpha) - sp.Rational(1, 4)
    expected_slope = alpha + alpha ** 2 / 2 - sp.Rational(1, 4)
    assert sp.simplify(logarithmic_slope - expected_slope) == 0

    for sigma in (1, -1):
        moments = []
        for j in range(8):
            # At one power below Lambda^j there are exactly three choices:
            # the scalar endpoint/Gaussian correction, one derivative of
            # A_0, or one merger of two phase derivatives.  Here
            # phi'(0)=sigma*i and phi''(0)=sigma*i/2.
            scalar = alpha * sigma * I * K1
            amplitude_term = j * logarithmic_slope / (sigma * I)
            curvature_term = (sp.binomial(j, 2) * (sigma * I / 2)
                              / (sigma * I) ** 2)
            first = sp.simplify(scalar + amplitude_term + curvature_term)
            expected = sigma * I * (
                alpha * K1 - logarithmic_slope * j
                - sp.Rational(1, 4) * j * (j - 1)
            )
            assert_rational_zero(first - expected, alpha)
            A_j = (1 - sp.Rational(7, 6) * alpha - alpha ** 2
                   - sp.Rational(5, 12) * alpha ** 3 - j * alpha / 2)
            B_j = (j * (alpha - sp.Rational(1, 4))
                   + sp.Rational(1, 4) * j * (j - 1)
                   + sp.Rational(1, 16))
            assert_rational_zero(
                first - sigma * I * (alpha * A_j - B_j), alpha
            )
            moments.append(first)

        # Applying 1+theta/D with D=delta*Lambda^2 adds only a constant.
        for j in range(7):
            corrected = sp.simplify(moments[j] + sigma * I / delta)
            expected = sigma * I * (
                alpha * K1 + 1 / delta - logarithmic_slope * j
                - sp.Rational(1, 4) * j * (j - 1)
            )
            assert_rational_zero(corrected - expected, alpha)

        # The second finite difference in j is 2*c_sigma=-sigma*i/2.
        corrected_jets = [sp.simplify(moments[j] + sigma * I / delta)
                          for j in range(7)]
        for j in range(5):
            second = sp.simplify(
                corrected_jets[j + 2] - 2 * corrected_jets[j + 1]
                + corrected_jets[j]
            )
            assert_rational_zero(second + sigma * I / 2, alpha)


if __name__ == "__main__":
    check_outer_expansion()
    check_seven_moment_jet()
    print("Note 1994 outer-Gaussian first-correction audit: PASS")
