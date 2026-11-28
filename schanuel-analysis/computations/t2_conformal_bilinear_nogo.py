"""Exact no-go test for conformally invariant bilinear forms in T2.

If an invertible matrix M satisfies M.T * J * M = lambda * J for a
nondegenerate bilinear form J, its spectrum is stable under r -> lambda/r.
For the monic characteristic polynomial q(x)=sum a_k x^k in even dimension
n this forces

    a_(n-j) * lambda^(n-j) = det(M) * a_j

for every j.  A failure for one raw-solve-calibrated transfer rules out a
fixed nondegenerate symmetric, alternating, or unrestricted bilinear form.
"""

from __future__ import annotations

import sympy as sp

from t2_corrected_mode_spectral import calibrated_data, corrected_step


def reciprocal_residuals(matrix):
    x = sp.symbols("x")
    polynomial = sp.Poly(matrix.charpoly(x).as_expr(), x)
    n = matrix.rows
    assert n % 2 == 0 and polynomial.LC() == 1
    coefficients_desc = polynomial.all_coeffs()
    # a[k] is the coefficient of x^k.
    a = list(reversed(coefficients_desc))
    determinant = sp.factor(matrix.det(method="domain-ge"))
    assert a[0] == determinant and a[n] == 1
    assert a[1] != 0 and a[n - 1] != 0

    # The j=n-1 identity uniquely determines lambda.
    candidate = sp.factor(determinant * a[n - 1] / a[1])
    residuals = [
        sp.factor(a[n - j] * candidate ** (n - j) - determinant * a[j])
        for j in range(n + 1)
    ]
    return polynomial, determinant, candidate, residuals


def main():
    upper, graph = calibrated_data()
    results = []
    for right_mode in (6, 8, 12):
        matrix = corrected_step(upper, graph, right_mode)
        polynomial, determinant, candidate, residuals = reciprocal_residuals(matrix)
        first_failure = next(index for index, value in enumerate(residuals) if value != 0)
        results.append(
            {
                "right_mode": right_mode,
                "determinant": determinant,
                "forced_lambda": candidate,
                "first_failed_coefficient_identity": first_failure,
                "failure_residual": residuals[first_failure],
                "conformal_nondegenerate_bilinear_form": False,
                "charpoly_degree": polynomial.degree(),
            }
        )
    print(results)


if __name__ == "__main__":
    main()
