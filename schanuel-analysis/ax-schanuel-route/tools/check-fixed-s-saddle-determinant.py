"""Exact and numerical checks for Note 1679."""

from fractions import Fraction
from math import factorial

import mpmath as mp
import sympy as sp

mp.mp.dps = 60


def rising(x, n):
    out = 1
    for j in range(n):
        out *= x + j
    return out


def dirichlet_poly_entry(a, T, n, k):
    """H_n(-k)=E_{Dir(T+e_n)} A^(k-1), exactly."""
    s = len(a)
    d = k - 1
    z = sp.symbols("z")
    series = sp.Integer(1)
    for ai in a:
        series *= sum(sp.rf(T, q) * (ai * z) ** q / sp.factorial(q)
                      for q in range(d + 1))
        series = sp.series(series, z, 0, d + 1).removeO()
    extra = sum((a[n] * z) ** q for q in range(d + 1))
    coeff = sp.expand(series * extra).coeff(z, d)
    return sp.factorial(d) * coeff / sp.rf(s * T + 1, d)


# Exact polynomial-flag determinant, including the S=3 closed form.
for s in (2, 3, 4):
    aa = [sp.Rational(j + 1, j + 2) for j in range(s)]
    for T in (1, 2, 5):
        mat = sp.Matrix([[dirichlet_poly_entry(aa, T, n, k)
                          for k in range(1, s + 1)] for n in range(s)])
        vand = sp.prod(aa[j] - aa[i]
                       for i in range(s) for j in range(i + 1, s))
        rhs = vand * sp.prod(
            sp.factorial(d) / sp.rf(s * T + 1, d) for d in range(s)
        )
        assert sp.simplify(mat.det() - rhs) == 0

a1, a2, a3, TT = sp.symbols("a1 a2 a3 TT")
vand3 = (a2 - a1) * (a3 - a1) * (a3 - a2)
closed3 = 2 * vand3 / ((3 * TT + 1) ** 2 * (3 * TT + 2))
product3 = vand3 * sp.prod(
    sp.factorial(d) / sp.rf(3 * TT + 1, d) for d in range(3)
)
assert sp.simplify(closed3 - product3) == 0

# Sign: x increases, hence a=1/x decreases and (-1)^m Delta(a)>0.
for s in range(2, 7):
    aa = [Fraction(1, j + 1) for j in range(s)]
    vand = sp.prod(aa[j] - aa[i]
                   for i in range(s) for j in range(i + 1, s))
    m = s * (s - 1) // 2
    assert ((-1) ** m) * vand > 0


def H_integral(a, T, n, beta):
    """One-dimensional gamma integral for E_Dir(alpha) A^(-q)."""
    q = mp.mpf(beta) + 1
    if q <= 0:
        raise ValueError("numerical integral uses q=beta+1>0")
    alpha = [mp.mpf(T) + (1 if i == n else 0) for i in range(len(a))]
    total = sum(alpha)

    def integrand(y):
        # t=y/(1-y), including dt/dy.
        t = y / (1 - y)
        value = t ** (q - 1) / (1 - y) ** 2
        for ai, shape in zip(a, alpha):
            value *= (1 + mp.mpf(ai) * t) ** (-shape)
        return value

    integral = mp.quad(integrand, [0, mp.mpf("0.5"), 1])
    return mp.gamma(total) / (mp.gamma(total - q) * mp.gamma(q)) * integral


def vandermonde(values):
    return mp.fprod(values[j] - values[i]
                    for i in range(len(values))
                    for j in range(i + 1, len(values)))


# Cauchy sorting sign and generalized-power sign.
xx = [mp.mpf("1.1"), mp.mpf("1.8"), mp.mpf("2.7")]
ss = [mp.mpf("0.2"), mp.mpf("0.7"), mp.mpf("1.4")]
cc = mp.matrix([[1 / (xn + sa) for sa in ss] for xn in xx])
cauchy_rhs = (vandermonde(xx) * vandermonde(ss)
              / mp.fprod(xn + sa for xn in xx for sa in ss))
assert mp.almosteq(mp.det(cc), cauchy_rhs)
power = mp.matrix([[sa ** beta for beta in (mp.mpf("0.2"),
                                              mp.mpf("1.3"),
                                              mp.mpf("2.8"))]
                   for sa in ss])
assert mp.det(power) > 0


# The projective moment and scalar gamma integral give the same M entry.
xcheck = [mp.mpf("1.2"), mp.mpf("1.9"), mp.mpf("2.8")]
acheck = [1 / value for value in xcheck]
Tcheck = 4
betacheck = mp.mpf("1.35")
ncheck = 1
hside = (mp.fprod(value ** (-Tcheck) for value in xcheck)
         * acheck[ncheck]
         * H_integral(acheck, Tcheck, ncheck, betacheck))
Ncheck = len(xcheck) * Tcheck
Ccheck = (mp.gamma(Ncheck + 1)
          / (mp.gamma(Ncheck - betacheck) * mp.gamma(betacheck + 1)))


def gamma_integrand(svalue):
    value = svalue ** betacheck / (xcheck[ncheck] + svalue)
    for xm in xcheck:
        value *= (xm + svalue) ** (-Tcheck)
    return value


gside = Ccheck * mp.quad(gamma_integrand, [0, 1, mp.inf])
assert mp.almosteq(hside, gside, rel_eps=mp.mpf("1e-40"))


# Numerical convergence of the S=3 determinant to Theorem 2.1.
a = [mp.mpf("1"), mp.mpf("0.625"), mp.mpf("0.4")]
betas = [mp.mpf("0.2"), mp.mpf("1.1"), mp.mpf("2.4")]
s = 3
m = 3
abar = sum(a) / s
ratios = []
for T in (20, 40, 80):
    matrix = mp.matrix([[H_integral(a, T, n, beta)
                         for beta in betas] for n in range(s)])
    actual = mp.det(matrix)
    lead = ((-1) ** m * vandermonde(a) * vandermonde(betas)
            / (s * T) ** m
            * abar ** (-sum(betas) - s - m))
    ratio = actual / lead
    ratios.append(ratio)
    assert ratio > 0
assert abs(ratios[-1] - 1) < abs(ratios[0] - 1)
assert abs(ratios[-1] - 1) < mp.mpf("0.08")

print("exact negative-integer determinant through S=4: passed")
print("three-centre closed form and sign convention: passed")
print("gamma integral, Cauchy sign, and power sign: passed")
print("S=3 fixed-frequency Laplace ratios:",
      ", ".join(mp.nstr(r, 12) for r in ratios))
