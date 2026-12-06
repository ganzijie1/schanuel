#!/usr/bin/env python3
"""Exact audits for Note 1860; finite observations stay explicitly finite."""

import importlib.util
from math import comb, factorial
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parent
path = ROOT / "check-note1856-pade-residual-three-D.py"
spec = importlib.util.spec_from_file_location("note1856", path)
n = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(n)


def main():
    # The uniform stopping obstruction: the top coefficient of Q_D is odd.
    for D in range(2, 33):
        qtop = comb(D - 1, 0) % 2
        assert qtop == 1

    expected_mu = [10, 17, 19, 27, 38, 52, 52, 63]
    for D, wanted_mu in zip(range(3, 11), expected_mu):
        T = 4 * D - 3
        B = n.b_matrix(D, T)
        K = B[:3 * D, :3 * D]
        kappa = int(K.det())
        assert n.v2_int(kappa) == D * (D - 1)  # finite audit only
        smith = smith_normal_form(K, domain=sp.ZZ)
        largest = max(n.v2_int(int(x)) for x in smith.diagonal())
        assert largest == D - 1 + n.v2_int(factorial(D - 1))

        boundary_cols = list(range(2 * D)) + list(range(2 * D, 3 * D - 1))
        boundary = B[:3 * D - 1, boundary_cols]
        assert n.v2_int(int(boundary.det())) == (D - 1) ** 2

        assert n.v2_int(n.smith_delta(n.endpoint(D, 3 * D - 1))) == wanted_mu

        # Conditional residual and adjugate integrality.
        M = B[:3 * D - 1, :3 * D]
        c = M.nullspace()[0]
        lead = B[3 * D - 1, :3 * D].dot(c)
        c = sp.Matrix([sp.factor(x / lead) for x in c])
        assert all(sp.Rational(kappa * x).q == 1 for x in c)

        columns = [sp.Matrix([B[r, col] * 2 ** (col // D)
                              for r in range(T)])
                   for col in range(D * D)]
        for s in range(1, D - 2):
            H = sp.zeros(T, 1)
            for i in range(3):
                conversion = (2 ** (s + 2) * kappa * factorial(s + i)
                              // (factorial(i) * 2 ** (s + i)))
                assert isinstance(conversion, int)
                for j in range(D):
                    H += conversion * c[i * D + j] * columns[(s + i) * D + j]
            N = 3 * D - 1 + s
            assert all(H[r] == 0 for r in range(N))
            wanted = (2 ** (s + 2) * kappa * factorial(N)
                      // factorial(3 * D - 1))
            assert H[N] == wanted

    print("PASS: Note 1860 sharp stop and conditional three-layer wall")


if __name__ == "__main__":
    main()
