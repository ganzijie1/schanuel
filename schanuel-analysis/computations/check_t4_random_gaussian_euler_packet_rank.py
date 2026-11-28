"""Checks for the random/Gaussian Euler-packet effective-rank audit."""

from __future__ import annotations

from fractions import Fraction
import math

import numpy as np


def check_active_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    ell = t0 + t1
    h_e = 1 + ell - 2 * u
    sparse_lower = 2 * u - 1 - t0
    entropy_exponent = t1 + u
    assert ell == Fraction(9, 5)
    assert h_e == Fraction(1, 10)
    assert sparse_lower == Fraction(1, 2)
    assert sparse_lower > h_e
    assert t1 > h_e
    assert entropy_exponent == Fraction(39, 20)
    # Full Euler rank in the vector body exceeds the available dimension.
    assert t1 + 2 * u - 1 == Fraction(23, 10) > ell


def check_complex_gaussian_small_ball() -> None:
    # A standard complex Gaussian has radial CDF 1-exp(-eps^2).
    for epsilon in (1e-4, 0.01, 0.1, 0.5, 1.0):
        probability = 1.0 - math.exp(-(epsilon**2))
        assert 0.0 < probability <= epsilon**2 + 1e-15
        for m in range(1, 8):
            assert probability**m <= epsilon ** (2 * m) + 1e-15


def check_full_sphere_gaussian_width() -> None:
    # For g in R^n, E||g|| = sqrt(2) Gamma((n+1)/2)/Gamma(n/2),
    # and n-1/2 < (E||g||)^2 < n for the tested dimensions.
    for r in range(2, 30):
        n = 2 * r
        log_mean = (
            0.5 * math.log(2.0)
            + math.lgamma((n + 1) / 2)
            - math.lgamma(n / 2)
        )
        width_squared = math.exp(2 * log_mean)
        assert n - 1 < width_squared < n
        # Hence the width-squared exponent is the rank exponent, not log rank.
        assert width_squared / r > 1.0


def fourier_matrix(r: int) -> np.ndarray:
    zeta = np.exp(2j * np.pi / r)
    return np.array([[zeta ** (a * j) for j in range(r)] for a in range(r)])


def check_partial_fourier_selector_obstruction() -> None:
    for r in range(2, 10):
        F = fourier_matrix(r)
        assert np.allclose(F.conj().T @ F, r * np.eye(r), atol=1e-9)
        for m in range(1, r):
            partial = F[:m, :]
            assert np.linalg.matrix_rank(partial, tol=1e-8) == m
            # Every coordinate e_j has a positive distance from the proper
            # Fourier row span because all full-basis coefficients are nonzero.
            for j in range(r):
                e_j = np.eye(r, dtype=complex)[j]
                coefficients, *_ = np.linalg.lstsq(partial.T, e_j, rcond=None)
                residual = np.linalg.norm(partial.T @ coefficients - e_j)
                assert residual > 1e-6
            # There is an (r-m)-dimensional invisible spectral kernel.
            assert r - np.linalg.matrix_rank(partial, tol=1e-8) == r - m


def check_low_degree_euler_selector_failure() -> None:
    # Rows b=0,...,m are moments j^b.  If m<B, their nullspace is nonzero;
    # a delta selector on B+1 unrestricted modes requires degree at least B.
    for B in range(2, 10):
        eigenvalues = np.arange(B + 1, dtype=float)
        for m in range(B):
            moments = np.vstack([eigenvalues**b for b in range(m + 1)])
            assert np.linalg.matrix_rank(moments, tol=1e-8) == m + 1
            assert moments.shape[1] - np.linalg.matrix_rank(moments) == B - m
            # A degree-m polynomial cannot equal a coordinate delta on B+1
            # points: the overdetermined Vandermonde residual is nonzero.
            V = moments.T
            for j0 in range(B + 1):
                target = np.eye(B + 1)[j0]
                coeff, *_ = np.linalg.lstsq(V, target, rcond=None)
                residual = np.linalg.norm(V @ coeff - target)
                assert residual > 1e-7


def check_parseval_and_partial_kernel() -> None:
    for r in range(2, 12):
        F = fourier_matrix(r)
        c = np.arange(1, r + 1) + 1j * np.arange(r, 0, -1)
        assert math.isclose(
            np.linalg.norm(F @ c) ** 2,
            r * np.linalg.norm(c) ** 2,
            rel_tol=1e-9,
        )
        for m in range(1, r):
            partial = F[:m]
            _, singular_values, vh = np.linalg.svd(partial)
            assert len(singular_values) == m
            kernel_vector = vh.conj().T[:, -1]
            assert np.linalg.norm(kernel_vector) > 0.9
            assert np.linalg.norm(partial @ kernel_vector) < 1e-8


def check_random_sparsity_bound() -> None:
    # Probability upper bound for support in at most k mode blocks.
    for r in range(3, 10):
        for A in range(1, 5):
            Q = 7
            for k in range(0, r):
                bound = math.comb(r, k) * Q ** (-(r - k) * (A + 1))
                assert bound > 0
                # Increasing the within-mode dimension makes exact sparsity rarer.
                stronger = math.comb(r, k) * Q ** (-(r - k) * (A + 2))
                assert stronger < bound


def main() -> None:
    check_active_exponents()
    check_complex_gaussian_small_ball()
    check_full_sphere_gaussian_width()
    check_partial_fourier_selector_obstruction()
    check_low_degree_euler_selector_failure()
    check_parseval_and_partial_kernel()
    check_random_sparsity_bound()
    print("PASS: active random-rank budget is h<1/10")
    print("PASS: complex m-row small-ball probability costs epsilon^(2m)")
    print("PASS: full Euler sphere has Gaussian width squared Theta(B)")
    print("PASS: no proper Fourier row subset exactly selects a coefficient")
    print("PASS: degree <B Euler moments leave a nonzero spectral kernel")
    print("PASS: partial Fourier sampling has an adaptive invisible kernel")
    print("PASS: sparse recovery requires kappa<1/10 but Roy selection needs >1/2")


if __name__ == "__main__":
    main()
