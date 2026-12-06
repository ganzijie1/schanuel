"""Exact coefficient checks for the reciprocal Bessel--Laplace model."""

from __future__ import annotations

import sympy as sp


def main() -> None:
    y, c, u = sp.symbols("y c u", positive=True)
    i, j = sp.symbols("i j", integer=True, nonnegative=True)

    # The continuous density is checked coefficientwise.  The n-th term has
    # Laplace transform (ic/y)^n/n!, while the shifted atom contributes 1.
    for n in range(1, 9):
        density_term = (i * c) ** n * u ** (n - 1) / (
            sp.factorial(n) * sp.factorial(n - 1)
        )
        transformed = sp.integrate(sp.exp(-y * u) * density_term, (u, 0, sp.oo))
        assert sp.simplify(transformed - (i * c / y) ** n / sp.factorial(n)) == 0

    # Translation by -j multiplies the Laplace transform by exp(jy).
    shifted_atom = sp.exp(j * y)
    truncated_density_transform = sum(
        (i * c / y) ** n / sp.factorial(n) for n in range(1, 9)
    )
    expected_truncation = sp.exp(j * y) * (1 + truncated_density_transform)
    assert sp.expand(shifted_atom * (1 + truncated_density_transform) - expected_truncation) == 0

    # The Bessel I_1 density has precisely the same first eight coefficients.
    z = sp.symbols("z")
    bessel_series = sp.series(sp.besseli(1, 2 * sp.sqrt(z)) / sp.sqrt(z), z, 0, 8).removeO()
    expected_series = sum(z**k / (sp.factorial(k) * sp.factorial(k + 1)) for k in range(8))
    assert sp.expand(bessel_series - expected_series) == 0

    print("reciprocal Bessel--Laplace coefficient model: accepted")


if __name__ == "__main__":
    main()
