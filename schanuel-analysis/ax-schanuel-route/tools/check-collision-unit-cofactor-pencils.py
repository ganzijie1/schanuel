"""Exact audits for Note 1749: valuation-initial cofactor pencils."""

import importlib.util
from pathlib import Path

import sympy as s


q, z, u, t = s.symbols("q z u t")


def load_clean_checker():
    source = Path(__file__).with_name(
        "check-clean-star-inverse-pole-compression.py")
    spec = importlib.util.spec_from_file_location("clean_inverse", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def v(m, value):
    return s.Matrix([value**r for r in range(m)])


def interpolation_vector(m, bb):
    nodes = [q + r for r in range(m + 1)]
    lagrange = [
        s.prod((z - nodes[j]) / (nodes[r] - nodes[j])
               for j in range(m + 1) if j != r)
        for r in range(m + 1)
    ]
    return s.simplify(sum(
        (lagrange[r] * bb**r * v(m, nodes[r]) for r in range(m + 1)),
        s.zeros(m, 1)))


def normalized_constant_matrix(C, m, d, bb):
    h = m - 1 if d == 0 else m - d
    rows = []
    for ell in range(m):
        row = s.zeros(1, m)
        for k in range(ell, m):
            row += (s.factorial(k) / s.factorial(k - ell)
                    * bb**(d * (k - ell)) * C[k, :])
        power = max(h - ell, 0)
        rows.append([
            s.cancel(entry / (q - d)**power).subs(q, d)
            for entry in row
        ])
    return s.Matrix(rows)


def pencil_constant_matrix(m, d, bb):
    h = m - 1 if d == 0 else m - d
    overlap = set(range(max(1, d), m))
    R = interpolation_vector(m, bb)
    Rd = R.subs(q, d)
    dRd = s.diff(R, q).subs(q, d)
    low_columns = []
    high_columns = []
    for a in range(1, m):
        Ra = Rd.subs(z, a)
        F = -Ra
        if a in overlap:
            E = -bb**d * dRd.subs(z, a)
            low_columns.append(E + t*F)
            high_columns.append(F)
        else:
            B = bb**a * v(m, a) - bb**d * Ra
            low_columns.append(B)
            high_columns.append(B + t*F)
    low = s.expand(s.Matrix.hstack(*(low_columns + [v(m, z)])).det())
    high = s.expand(s.Matrix.hstack(*(high_columns + [v(m, z)])).det())
    rows = []
    for ell in range(m):
        source = low if ell < h else high
        t_degree = ell if ell < h else ell - h
        polynomial = s.factorial(ell) * s.Poly(source, t).coeff_monomial(t**t_degree)
        rows.append([s.Poly(polynomial, z).coeff_monomial(z**r)
                     for r in range(m)])
    return s.Matrix(rows)


if __name__ == "__main__":
    checker = load_clean_checker()
    bb = s.Integer(3)
    for m in range(2, 5):
        C = checker.coefficient_matrix(m, bb)
        V = s.Matrix.hstack(*[v(m, a) for a in range(m)])
        for d in range(m):
            h = m - 1 if d == 0 else m - d
            direct = normalized_constant_matrix(C, m, d, bb)
            pencil = pencil_constant_matrix(m, d, bb)
            assert direct == pencil

            overlap = list(range(max(1, d), m))
            complement = [a for a in range(m) if a not in overlap]
            permutation = overlap + complement
            evaluated = direct * V[:, permutation]
            assert evaluated[h:, :h] == s.zeros(m - h, h)

            A = evaluated[:h, :h]
            Cblock = evaluated[:h, h:]
            D = evaluated[h:, h:]
            assert A.det() != 0 and D.det() != 0
            block_inverse = s.Matrix.vstack(
                s.Matrix.hstack(A.inv(), -A.inv()*Cblock*D.inv()),
                s.Matrix.hstack(s.zeros(m-h, h), D.inv()))
            reordered_V = V[:, permutation]
            assert s.simplify(reordered_V * block_inverse - direct.inv()) \
                == s.zeros(m)

    print("PASS: collision units equal the two cofactor pencils")

