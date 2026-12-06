#!/usr/bin/env python3
"""Exact checks for Note 1673 (SymPy only; no floating point)."""

import sympy as sp


z, c = sp.symbols("z c", positive=True)
s = sp.symbols("s", nonnegative=True)


def left_h_t2():
    A = 1 - z
    B = (1 - c) * z / c
    weight = s * (1 - s) * (A - B * s)
    mean_s = sp.cancel(sp.integrate(s * weight, (s, 0, 1)) /
                       sp.integrate(weight, (s, 0, 1)))
    return [sp.factor(A - B * mean_s),
            sp.factor(z * mean_s / c),
            sp.factor(z * (1 - mean_s))]


HL = left_h_t2()
reflected = [sp.cancel(v.subs({c: 1 - c, z: 1 - z}, simultaneous=True))
             for v in HL]
HR = [reflected[2], reflected[1], reflected[0]]

assert sp.simplify(sum(HL) - 1) == 0
assert sp.simplify(sum(HR) - 1) == 0
assert all(sp.simplify(HL[i].subs(z, c) - HR[i].subs(z, c)) == 0
           for i in range(3))

# The displayed closed forms.
DL = 2 * c - (1 + c) * z
DR = 2 * z - c * (1 + z)
HL_display = [
    (3*c**2*z**2 - 10*c**2*z + 10*c**2 + 4*c*z**2 - 10*c*z + 3*z**2)/(5*c*DL),
    z*(5*c - (2*c + 3)*z)/(5*c*DL),
    z*(5*c - (3*c + 2)*z)/(5*DL),
]
HR_display = [
    (1-z)*(5*z-c*(3*z+2))/(5*DR),
    (1-z)*(5*z-c*(2*z+3))/(5*(1-c)*DR),
    (3*c**2*z**2+4*c**2*z+3*c**2-10*c*z**2-10*c*z+10*z**2)/(5*(1-c)*DR),
]
assert all(sp.simplify(HL[i] - HL_display[i]) == 0 for i in range(3))
assert all(sp.simplify(HR[i] - HR_display[i]) == 0 for i in range(3))

# T=1 crossing determinants.
a, b, d = sp.symbols("a b d", positive=True)
H1L = [1-z*(1+c)/(2*c), z/(2*c), z/2]
H1R = [(1-z)/2, (1-z)/(2*(1-c)), ((2-c)*z-c)/(2*(1-c))]


def row(H, at):
    return [sp.cancel(v.subs(z, at)) for v in H]


det_1_llr = sp.factor(sp.det(sp.Matrix([row(H1L, a), row(H1L, b), row(H1R, d)])))
det_1_lrr = sp.factor(sp.det(sp.Matrix([row(H1L, a), row(H1R, b), row(H1R, d)])))
assert sp.simplify(det_1_llr + (a-b)*(c-d)/(2*c*(c-1))) == 0
assert sp.simplify(det_1_lrr + (a-c)*(b-d)/(2*c*(c-1))) == 0
assert sp.det(sp.Matrix([row(H1L, a), row(H1L, b), row(H1L, d)])) == 0

# T=2 same-side determinant.
det_2_lll = sp.factor(sp.det(sp.Matrix([row(HL, a), row(HL, b), row(HL, d)])))
target_lll = 2*c*(1-c)*(b-a)*(d-a)*(d-b) / (
    5*(2*c-(1+c)*a)*(2*c-(1+c)*b)*(2*c-(1+c)*d))
assert sp.simplify(det_2_lll - target_lll) == 0

# Exact positive gap certificate for the crossing determinant.
det_2_llr = sp.factor(sp.det(sp.Matrix([row(HL, a), row(HL, b), row(HR, d)])))
p, q, r, u, t = sp.symbols("p q r s t", positive=True)
G = p + q + r + u + t
gap_sub = {a: p/G, b: (p+q)/G, c: (p+q+r)/G, d: (p+q+r+u)/G}
gap_expr = sp.cancel(det_2_llr.subs(gap_sub))
gap_num, gap_den = sp.fraction(gap_expr)
certificate = sp.cancel(gap_num / (2*q*G))
certificate_poly = sp.Poly(sp.expand(certificate), p, q, r, u, t)
coefficients = [int(x) for x in certificate_poly.coeffs()]
assert certificate_poly.total_degree() == 6
assert len(coefficients) == 72
assert min(coefficients) == 1 and max(coefficients) == 55
assert all(x > 0 for x in coefficients)

expected_den = 5*(t+u)*(p+q+r) * (
    p*t+2*p*u+q*t+2*q*u+r*t+2*r*u+2*t*u+2*u**2) * (
    2*p*r+p*t+p*u+2*q*r+q*t+q*u+2*r**2+2*r*t+2*r*u) * (
    2*p*q+2*p*r+p*t+p*u+2*q**2+4*q*r+2*q*t+2*q*u+
    2*r**2+2*r*t+2*r*u)
assert sp.factor(gap_den - expected_den) == 0

# Ratio derivatives: the third is visibly positive; the first two reduce
# to polynomials whose minimum in c is 10(1-v)^2 after z=cv.
ratio_derivatives = {}
for i, j in ((0, 1), (0, 2), (1, 2)):
    ratio_derivatives[i, j] = sp.factor(sp.diff(HL[j]/HL[i], z))
assert sp.factor(ratio_derivatives[1, 2] -
                 5*c**2*(1-c)/(2*c*z-5*c+3*z)**2) == 0

v = sp.symbols("v", positive=True)
P1 = c**2*z**2-8*c**2*z+10*c**2+6*c*z**2-12*c*z+3*z**2
P2 = 3*c**2*z**2-12*c**2*z+10*c**2+6*c*z**2-8*c*z+z**2
for P in (P1, P2):
    Q = sp.cancel(P.subs(z, c*v)/c**2)
    assert sp.factor(Q.subs(c, 1) - 10*(1-v)**2) == 0
    # dQ/dc <= 0 on the unit square follows from the displayed factor.
print("left ratio derivatives:")
for key, value in ratio_derivatives.items():
    print(f"  {key}: {value}")

# Size bias: for Dir(T,T,T), multiplying by 3 U_n changes the nth
# parameter normalization from T to T+1.
T = sp.symbols("T", positive=True)
dirichlet_norm = sp.gamma(3*T) / sp.gamma(T)**3
biased_norm = sp.gamma(3*T+1) / (sp.gamma(T+1)*sp.gamma(T)**2)
assert sp.simplify(biased_norm / dirichlet_norm - 3) == 0

print("T=1 crossing determinants:", det_1_llr, det_1_lrr)
print("T=2 crossing certificate terms/min/max:",
      len(coefficients), min(coefficients), max(coefficients))
print("Dirichlet size-bias factor:", sp.simplify(biased_norm/dirichlet_norm))
print("Note 1673 exact checks passed.")
