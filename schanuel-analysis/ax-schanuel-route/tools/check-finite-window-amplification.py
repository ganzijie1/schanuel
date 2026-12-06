#!/usr/bin/env python3
"""Checks for Note 1466's finite-window amplification criterion."""

from math import comb, factorial, exp

import sympy as sp


def matrices(D, a, eta):
    m = D + 1
    r = m * m
    labels = [(j, k) for j in range(m) for k in range(m)]
    A = sp.Matrix([
        [0 if q < k else factorial(q) // factorial(q - k) * j ** (q - k)
         for j, k in labels]
        for q in range(r)
    ])
    C = sp.diag(*[sp.Rational(1, factorial(q)) for q in range(r)]) * A
    T = sp.zeros(r)
    Tinv = sp.zeros(r)
    pos = {label: i for i, label in enumerate(labels)}
    for j in range(m):
        for ell in range(m):
            for k in range(ell, m):
                T[pos[(j, ell)], pos[(j, k)]] = eta ** j * comb(k, ell) * a ** (k - ell)
        for k in range(m):
            for ell in range(k, m):
                Tinv[pos[(j, k)], pos[(j, ell)]] = eta ** (-j) * comb(ell, k) * (-a) ** (ell - k)
    return labels, C, T, Tinv


def exact_checks():
    a, eta = sp.symbols("a eta", nonzero=True)
    for D in range(1, 4):
        _, C, T, Tinv = matrices(D, a, eta)
        assert sp.simplify(Tinv * T) == sp.eye((D + 1) ** 2)

        # An exact specialization checks y=C*T*c and recovery.
        _, Cq, Tq, Tqinv = matrices(D, sp.Rational(2), sp.Rational(3))
        r = (D + 1) ** 2
        c = sp.Matrix([sp.Rational((-1) ** i * (i + 1), i + 2) for i in range(r)])
        y = Cq * Tq * c
        recovered = Tqinv * Cq.inv() * y
        assert recovered == c


def analytic_norm_checks():
    # Here eta=exp(a), so the analytic bound in Note 1466 applies.
    for D in range(1, 5):
        for av in (-0.7 + 1.2j, 0.4 - 0.8j, 2.0 + 0.3j):
            _, C, T, Tinv = matrices(D, complex(av), complex(sp.N(sp.exp(av), 30)))
            r = (D + 1) ** 2
            norm_Tinv = max(sum(abs(complex(Tinv[i, j])) for j in range(r))
                            for i in range(r))
            bound_Tinv = exp(D * max(0.0, -av.real)) * (1 + abs(av)) ** D
            assert norm_Tinv <= bound_Tinv * (1 + 1e-10)

            c = sp.Matrix([complex(((-1) ** i) * (i + 1) / (i + 3)) for i in range(r)])
            y = C * T * c
            Cinv = C.inv()
            norm_Cinv = max(sum(abs(complex(Cinv[i, j])) for j in range(r))
                            for i in range(r))
            max_c = max(abs(complex(v)) for v in c)
            max_y = max(abs(complex(v)) for v in y)
            assert max_y * norm_Tinv * norm_Cinv >= max_c * (1 - 1e-8)


def main():
    exact_checks()
    analytic_norm_checks()
    print("PASS: finite-window translation and amplification inequality")


if __name__ == "__main__":
    main()
