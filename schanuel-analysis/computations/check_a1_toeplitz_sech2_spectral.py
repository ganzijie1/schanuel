"""Low-memory checks for the periodic sech-squared spectral interface."""

from __future__ import annotations

import math

import mpmath as mp
import numpy as np


def fourier_coefficient(t: float, k: int) -> mp.mpf:
    a = mp.pi / t
    integrand = lambda x: (
        t * a * a * mp.sech(a * x) ** 2 * mp.cos(k * x) / (2 * mp.pi)
    )
    return mp.quad(integrand, [-mp.inf, mp.inf])


def expected_coefficient(t: float, k: int) -> mp.mpf:
    if k == 0:
        return mp.mpf(1)
    return t * k / (2 * mp.sinh(t * k / 2))


def matrix(B: int, t: float) -> tuple[np.ndarray, np.ndarray]:
    n = B + 1
    D = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(n):
            if i != j:
                d = i - j
                D[i, j] = d / (math.exp(t * d) - 1)
    S = np.diag(np.exp(t * np.arange(n) / 2))
    K = t * S @ D @ np.linalg.inv(S)
    return D, K


def main() -> None:
    mp.mp.dps = 40
    for q in (2, 3):
        t = mp.log(q)
        for k in range(5):
            assert abs(fourier_coefficient(t, k) - expected_coefficient(t, k)) < mp.mpf("1e-25")

    for B in range(1, 7):
        t = math.log(2)
        D, K = matrix(B, t)
        n = B + 1
        b = np.ones(n)
        v = np.exp(t * np.arange(n) / 2)
        krylov_d = np.column_stack([np.linalg.matrix_power(D, j) @ b for j in range(n)])
        krylov_k = np.column_stack([np.linalg.matrix_power(K, j) @ v for j in range(n)])
        eigenvalues, eigenvectors = np.linalg.eigh(K)
        projections = eigenvectors.T @ v
        spectral = np.prod(np.abs(projections))
        spectral *= np.prod(
            [abs(eigenvalues[j] - eigenvalues[i]) for i in range(n) for j in range(i + 1, n)]
        )
        assert np.allclose(K, K.T, rtol=1e-12, atol=1e-12)
        assert np.isclose(abs(np.linalg.det(krylov_k)), spectral, rtol=1e-7, atol=1e-10)
        scale = t ** (B * (B + 1) // 2) * math.exp(t * B * (B + 1) / 4)
        assert np.isclose(abs(np.linalg.det(krylov_k)), scale * abs(np.linalg.det(krylov_d)), rtol=1e-7)

    print(
        {
            "periodic_sech2_fourier_identity": "PASS",
            "symmetric_toeplitz_normalization": "PASS",
            "spectral_krylov_factorization": "PASS",
            "simple_loop_q2": "THEOREM_IN_REPORT",
            "polynomial_eigenvalue_gap": "THEOREM_VIA_SIMPLE_LOOP_ASYMPTOTICS",
            "boundary_projection_bound": "OPEN",
            "A1_SECH2_SPECTRAL_INTERFACE": "PASS",
        }
    )


if __name__ == "__main__":
    main()
