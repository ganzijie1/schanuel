from __future__ import annotations

import math
import mpmath as mp
import sympy as sp

mp.mp.dps = 80


def expdet(t, beta):
    return mp.det(mp.matrix([[mp.exp(x * b) for b in beta] for x in t]))


def raw_det(z, q, beta):
    rows = []
    for x, mult in zip(z, q):
        for ell in range(mult):
            rows.append([b**ell * mp.exp(x * b) for b in beta])
    return mp.det(mp.matrix(rows))


def check_factorials_and_frequency():
    for n in range(1, 9):
        gn = math.prod(math.factorial(p) for p in range(1, n))
        gnp = math.prod(math.factorial(p) for p in range(1, n + 1))
        assert gnp == math.factorial(n) * gn
    beta = list(map(sp.Rational, [0, 2, 5]))
    e = sp.Rational(9)
    old = sp.prod(beta[j] - beta[i] for i in range(3) for j in range(i + 1, 3))
    newb = beta + [e]
    new = sp.prod(newb[j] - newb[i] for i in range(4) for j in range(i + 1, 4))
    assert sp.factor(new / old - sp.prod(e - b for b in beta)) == 0


def check_every_unbalanced_edge():
    z = [mp.mpf("-0.35"), mp.mpf("0.8"), mp.mpf("1.45")]
    q = [1, 2, 1]
    beta = [mp.mpf("0.1"), mp.mpf("0.65"), mp.mpf("1.3"), mp.mpf("2.1")]
    e = mp.mpf("3.0")
    offsets = [[mp.mpf("0.2")], [mp.mpf("-0.4"), mp.mpf("0.5")], [mp.mpf("0.1")]]
    old = raw_det(z, q, beta)
    for a in range(3):
        qp = q[:]
        qp[a] += 1
        target = raw_det(z, qp, beta + [e]) / old
        errors = []
        for eps in map(mp.mpf, ["2e-3", "4e-4", "8e-5"]):
            t = [z[m] + eps * offsets[m][ell]
                 for m in range(3) for ell in range(q[m])]
            xi = mp.mpf("1.3")
            y = z[a] + eps * xi
            ratio = expdet(t + [y], beta + [e]) / expdet(t, beta)
            local = eps**q[a] * mp.fprod(xi - offsets[a][ell]
                                         for ell in range(q[a]))
            recovered = mp.factorial(q[a]) * ratio / local
            # The distinct numerator appends y at the bottom, whereas
            # raw_det inserts the new jet inside node block a.  Their
            # ratio has the row-sorting sign (-1)^sum_{m>a} q_m.
            sorting_sign = (-1) ** sum(q[a + 1:])
            errors.append(abs(sorting_sign * recovered / target - 1))
        assert errors[2] < errors[1] < errors[0]
        assert errors[2] < mp.mpf("2e-3")


def check_row_factor():
    z = list(map(mp.mpf, ["-0.35", "0.8", "1.45"]))
    q = [1, 2, 1]
    offsets = [[mp.mpf("0.2")], [mp.mpf("-0.4"), mp.mpf("0.5")], [mp.mpf("0.1")]]
    eps, xi = mp.mpf("1e-7"), mp.mpf("1.3")
    for a in range(3):
        t = [z[m] + eps * offsets[m][ell]
             for m in range(3) for ell in range(q[m])]
        y = z[a] + eps * xi
        insertion = mp.fprod(abs(y - x) for x in t)
        local = eps**q[a] * mp.fprod(abs(xi - offsets[a][ell])
                                     for ell in range(q[a]))
        limit = mp.fprod(abs(z[a] - z[m])**q[m]
                         for m in range(3) if m != a)
        assert abs(insertion / local / limit - 1) < mp.mpf("1e-5")


def check_cap_exponent():
    x, delta = sp.symbols("x delta", positive=True)
    for n in range(1, 8):
        mass = sp.integrate(n * x**(n - 1), (x, 0, delta**2))
        assert sp.simplify(mass - delta**(2*n)) == 0


if __name__ == "__main__":
    check_factorials_and_frequency()
    check_every_unbalanced_edge()
    check_row_factor()
    check_cap_exponent()
    print("raw terminal residual HCIZ checks passed")
