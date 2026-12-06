"""Exact audits for Note 1758: the zero-node leakage cancellation."""

import importlib.util
from pathlib import Path

import sympy as s


x = s.symbols("x")


def load_checker(name):
    source = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def normalized_matrix(C, m, d, bb, q):
    rows = []
    for ell in range(m):
        row = s.zeros(1, m)
        for k in range(ell, m):
            row += (s.factorial(k)/s.factorial(k-ell)
                    * bb**(d*(k-ell))*C[k, :])
        rows.append([s.cancel(entry/(q-d)**max(2-ell, 0))
                     for entry in row])
    return s.Matrix(rows)


if __name__ == "__main__":
    clean = load_checker("check-clean-star-inverse-pole-compression.py")
    pencils = load_checker("check-collision-unit-cofactor-pencils.py")
    q = clean.q
    bb = s.Integer(3)

    # Polynomial reproduction by derivatives of consecutive cardinal bases.
    for n in range(1, 10):
        nodes = list(range(n+1))
        cardinal = [s.prod((x-j)/(r-j) for j in nodes if j != r)
                    for r in nodes]
        for a in nodes:
            for degree in range(n+1):
                assert s.simplify(sum(s.diff(cardinal[r], x).subs(x, a)
                                      * r**degree for r in nodes)
                                  - s.diff(x**degree, x).subs(x, a)) == 0

    expected_relative = {
        3: [0],
        4: [0, 1],
        5: [0, -s.Rational(1, 45), 1],
        6: [0, s.Rational(1, 936), -s.Rational(19, 468), 1],
        7: [0, -s.Rational(1, 14050), s.Rational(23, 8430),
            -s.Rational(47, 843), 1],
    }

    for m in range(3, 8):
        d = m-2
        C = clean.interpolated_matrix(m)
        H = normalized_matrix(C, m, d, bb, q)
        Q = s.Matrix.hstack(*[pencils.v(m, a)
                              for a in [m-2, m-1]+list(range(m-2))])
        B = (H*Q).applyfunc(s.cancel)
        B0, B1 = B.subs(q, d), B.diff(q).subs(q, d)
        A, D = B0[:2, :2], B0[2:, 2:]
        L1 = B1[2:, :2]
        y = L1*A.inv()[:, 0]
        z = D.inv()*y
        assert z[0] == 0
        if m == 3:
            relative = [s.Integer(0)]
        else:
            relative = [s.factor(entry/z[-1]) for entry in z]
        assert relative == expected_relative[m]

        # Delete the zero-node column and the first row: the remaining
        # square system recovers the same particular solution.
        if m > 3:
            reduced = D[1:, 1:]
            assert reduced.det() != 0
            assert reduced.inv()*y[1:, :] == z[1:, :]

    print("PASS: first Schur leakage has zero v(0) coordinate")

