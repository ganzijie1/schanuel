"""Checks for the Euler-theta vector Minkowski volume audit."""

from __future__ import annotations

from fractions import Fraction
import math

import numpy as np


def check_ball_volumes() -> None:
    epsilon = 0.137
    for r in range(1, 15):
        product_discs = math.pi**r * epsilon ** (2 * r)
        euclidean_ball = product_discs / math.factorial(r)
        rms_ball = product_discs * r**r / math.factorial(r)
        assert math.isclose(euclidean_ball / product_discs, 1 / math.factorial(r))
        assert rms_ball >= product_discs
        assert math.log(rms_ball / product_discs) <= r + 1e-12


def check_fourier_parseval() -> None:
    for r in range(2, 10):
        zeta = np.exp(2j * np.pi / r)
        F = np.array([[zeta ** (a * j) for j in range(r)] for a in range(r)])
        assert np.allclose(F.conj().T @ F, r * np.eye(r), atol=1e-9)
        determinant_squared = abs(np.linalg.det(F)) ** 2
        assert math.isclose(determinant_squared, r**r, rel_tol=1e-8, abs_tol=1e-8)
        vector = np.arange(1, r + 1) + 1j * np.arange(r, 0, -1)
        assert math.isclose(
            np.vdot(F @ vector, F @ vector).real,
            r * np.vdot(vector, vector).real,
            rel_tol=1e-9,
        )


def check_tensor_repetition() -> None:
    A = np.array([[2.0, 1.0], [1.0, 3.0]])
    gram_det = np.linalg.det(A.T @ A)
    for r in range(1, 7):
        repeated = np.kron(np.eye(r), A)
        repeated_det = np.linalg.det(repeated.T @ repeated)
        assert math.isclose(repeated_det, gram_det**r, rel_tol=1e-8)


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    ell = t0 + t1
    scalar_v_max = (1 + ell) / 2
    vector_v_max = (1 + ell - t1) / 2
    required_rank_margin = 1 + ell - 2 * u
    assert ell == Fraction(9, 5)
    assert scalar_v_max == Fraction(7, 5) > u
    assert vector_v_max == Fraction(11, 10) < u
    assert u - vector_v_max == Fraction(1, 4)
    assert required_rank_margin == Fraction(1, 10)
    assert ell - t1 == t0 == Fraction(6, 5)
    assert 2 * u - 1 == Fraction(17, 10)
    assert ell - t1 < 2 * u - 1
    # A fixed-W-degree monic quotient has (ell_Q,rho_Q)=(t0,0),
    # hence the same dimension-minus-rank and the same failure.
    assert t0 - 0 == ell - t1


def main() -> None:
    check_ball_volumes()
    check_fourier_parseval()
    check_tensor_repetition()
    check_exponents()
    print("PASS: a complex rank-r vector ball pays epsilon^(2r)")
    print("PASS: Fourier normalization is unitary and Parseval preserves rank")
    print("PASS: tensor block Gram determinants repeat to the r-th power")
    print("PASS: full Euler vector permits v<11/10, below 27/20")
    print("PASS: simple relation reduction preserves the failing ell-rho=6/5")


if __name__ == "__main__":
    main()
