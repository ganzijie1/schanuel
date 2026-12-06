"""Exact audits for Note 1756: h=1 and the h=2 Schur-chain formula."""

import importlib.util
from pathlib import Path

import sympy as s


def load_checker(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def normalized_matrix(C, m, d, bb, q):
    h = m - d
    rows = []
    for ell in range(m):
        row = s.zeros(1, m)
        for k in range(ell, m):
            row += (s.factorial(k)/s.factorial(k-ell)
                    * bb**(d*(k-ell))*C[k, :])
        rows.append([s.cancel(entry/(q-d)**max(h-ell, 0))
                     for entry in row])
    return s.Matrix(rows)


if __name__ == "__main__":
    clean = load_checker("check-clean-star-inverse-pole-compression.py")
    pencils = load_checker("check-collision-unit-cofactor-pencils.py")
    q = clean.q
    bb = s.Integer(3)
    expected_z = {
        3: [s.Integer(0)],
        4: [s.Integer(0), -s.Rational(1, 995328)],
        5: [s.Integer(0), s.Rational(5, 2972033482752),
            -s.Rational(25, 330225942528)],
        6: [s.Integer(0), -s.Rational(1, 17748888853923495936),
            s.Rational(19, 8874444426961747968),
            -s.Rational(13, 246512345193381888)],
    }

    for m in range(3, 7):
        d = m-2
        C = clean.interpolated_matrix(m)
        H = normalized_matrix(C, m, d, bb, q)
        overlap = [m-2, m-1]
        complement = list(range(m-2))
        Q = s.Matrix.hstack(*[pencils.v(m, a)
                              for a in overlap+complement])
        B = (H*Q).applyfunc(s.cancel)
        B0 = B.subs(q, d)
        B1 = B.diff(q).subs(q, d)
        A, Cblock = B0[:2, :2], B0[:2, 2:]
        D = B0[2:, 2:]
        A1, L1 = B1[:2, :2], B1[2:, :2]
        x0, x1 = A.inv()[:, 0], A.inv()[:, 1]
        y = L1*x0
        z = D.inv()*y
        assert list(z) == expected_z[m]

        K0 = H.subs(q, d).inv()
        K1 = -K0*H.diff(q).subs(q, d)*K0
        formula0 = Q*s.Matrix.vstack(x0, s.zeros(m-2, 1))
        formula1 = Q*s.Matrix.vstack(x1, s.zeros(m-2, 1))
        jet1 = Q*s.Matrix.vstack(-A.inv()*(A1*x0-Cblock*z), -z)
        assert K0[:, 0] == formula0
        assert K0[:, 1] == formula1
        assert K1[:, 0] == jet1

    # The first-order overlap-invariance obstruction is genuinely nonzero.
    assert expected_z[4] != [0, 0]
    print("PASS: h=2 inverse jets equal the one-solve Schur chain")

