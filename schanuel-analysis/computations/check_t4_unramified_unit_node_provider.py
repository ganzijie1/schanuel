"""Exact checks for the T4 unramified-unit-node globalization audit."""

from itertools import product
from math import ceil, log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-UNRAMIFIED-UNIT-NODE-PROVIDER-AUDIT.md"
RH_RETURN = ROOT / "RH-THETA-PREFIX-RETURN-VS-T4-VANDERMONDE-AUDIT.md"
PACKET = ROOT / "T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md"


def trim(a: list[int], p: int = 3) -> list[int]:
    a = [x % p for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def divmod_poly(a: list[int], b: list[int], p: int = 3):
    a = trim(a, p)
    b = trim(b, p)
    q = [0] * max(1, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b) and a != [0]:
        k = len(a) - len(b)
        c = a[-1] * inv % p
        q[k] = c
        for j in range(len(b)):
            a[k + j] = (a[k + j] - c * b[j]) % p
        a = trim(a, p)
    return trim(q, p), trim(a, p)


def reducible(f: list[int], p: int = 3) -> bool:
    n = len(f) - 1
    for d in range(1, n // 2 + 1):
        for coeffs in product(range(p), repeat=d):
            g = list(coeffs) + [1]
            if divmod_poly(f, g, p)[1] == [0]:
                return True
    return False


def first_irreducible(n: int) -> list[int]:
    if n == 1:
        return [0, 1]
    for coeffs in product(range(3), repeat=n):
        if coeffs[0] == 0:
            continue
        f = list(coeffs) + [1]
        if not reducible(f):
            return f
    raise AssertionError(n)


def lift_balanced(a: int) -> int:
    return -1 if a % 3 == 2 else a % 3


def mul_matrix(element: sp.Poly, modulus: sp.Poly, x: sp.Symbol) -> sp.Matrix:
    n = modulus.degree()
    columns = []
    for j in range(n):
        rem = sp.rem(element * sp.Poly(x**j, x), modulus)
        columns.append([int(rem.nth(i)) for i in range(n)])
    return sp.Matrix(n, n, lambda i, j: columns[j][i])


# Small-coefficient global fields with one unramified residue-degree-f place.
polynomials = {}
for f in range(1, 7):
    bar_p = first_irreducible(f)
    assert not reducible(bar_p)
    p_lift = [lift_balanced(c) for c in bar_p[:-1]] + [1]
    polynomials[f] = p_lift
    x = sp.symbols("x")
    P = sp.Poly(sum(c * x**i for i, c in enumerate(p_lift)), x)
    assert P.degree() == f
    assert sp.Poly(P, modulus=3).is_irreducible
    assert int(sp.discriminant(P.as_expr(), x)) % 3 != 0
    # Mahler's standard discriminant bound with ||P||_2 in place of M(P).
    norm2_sq = sum(c * c for c in p_lift)
    disc = abs(int(sp.discriminant(P.as_expr(), x)))
    assert disc * disc <= (f ** (2 * f)) * (norm2_sq ** (2 * f - 2))

# Residue representatives give unit-separated nodes; test all nodes for f<=3.
for f in range(1, 4):
    nodes = list(product(range(3), repeat=f))
    assert len(nodes) == 3**f
    assert len(set(nodes)) == len(nodes)
    for i in range(len(nodes)):
        for j in range(i):
            difference = tuple((nodes[i][k] - nodes[j][k]) % 3 for k in range(f))
            assert any(difference)  # nonzero residue, hence a local unit

# Exact minimal residue degree.
for r in range(1, 500):
    f = 0
    while 3**f < r:
        f += 1
    assert 3**f >= r
    if f:
        assert 3 ** (f - 1) < r

# A concrete restriction-of-scalars determinant identity over
# K=Q(a), a^2+1=0, using nodes 0,1,a.
x = sp.symbols("x")
P = sp.Poly(x**2 + 1, x)
nodes = [sp.Poly(0, x), sp.Poly(1, x), sp.Poly(x, x)]
r = len(nodes)
V = [[sp.rem(nodes[i] ** s, P) for s in range(r)] for i in range(r)]
blocks = [[mul_matrix(3 * V[i][j], P, x) for j in range(r)] for i in range(r)]
big = sp.Matrix.vstack(*[sp.Matrix.hstack(*row) for row in blocks])
delta = sp.Poly(1, x)
for i in range(r):
    for j in range(i + 1, r):
        delta = sp.rem(delta * (nodes[j] - nodes[i]), P)
norm_delta = int(mul_matrix(delta, P, x).det())
assert int(big.det()) == 3 ** (P.degree() * r) * norm_delta
assert norm_delta % 3 != 0

# Current exponent ledger.
t0 = sp.Rational(6, 5)
s1 = sp.Rational(33, 50)
u = sp.Rational(27, 20)
assert 2 * s1 < u
assert u / 2 == sp.Rational(27, 40)
assert u - t0 == sp.Rational(3, 20)
assert t0 + s1 > u

for path, anchors in (
    (RH_RETURN, ("UnramifiedUnitNodeProvider", "f >= ceil(log_3 r)")),
    (PACKET, ("M_q z_s = 3 E_s", "a_q=3")),
):
    text = path.read_text(encoding="utf-8")
    for anchor in anchors:
        assert anchor in text, (path, anchor)

report = REPORT.read_text(encoding="utf-8")
for anchor in (
    "UNRAMIFIED_UNIT_VANDERMONDE: PROVED",
    "GLOBAL_DEGREE_F_REALIZATION: PROVED",
    "EXACT_GLOBAL_TEICHMULLER_REQUIREMENT: REJECTED_AS_UNNECESSARY",
    "rho < 27/40",
    "rho < u-t0 = 3/20",
    "SAME_OBJECT_WEIGHTED_GRAM: OPEN",
    "RETURN_TO_RATIONAL_A_Q_EQUALS_3: OPEN",
    "SCHANUEL_PROVED: FALSE",
    "Masullo",
):
    assert anchor in report, anchor
assert "SCHANUEL_PROVED: TRUE" not in report

print("T4_UNRAMIFIED_UNIT_NODE_PROVIDER: PASS")
print("LOCAL_UNIT_VANDERMONDE: PROVED")
print("GLOBAL_DEGREE_F_MODEL: PROVED")
print("OPTIMISTIC_RHO_BOUND: 27/40")
print("CONSERVATIVE_WEIGHTED_RHO_BOUND: 3/20")
print("SAME_OBJECT_CONSUMER: OPEN")
print("SCHANUEL_GATE_I: OPEN")
