from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "CORRECTED-SYLVESTER-MAXTYPE-COMPRESSION-AUDIT.md"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


text = REPORT.read_text(encoding="utf-8")
for anchor in (
    "COMMON-P PRIMITIVE COMPLEMENTARY-MINOR COMPRESSION   FALSE",
    "EXACT H^(r-1) COUNTEREXAMPLE                         PROVED HERE",
    "CURVE-CONDITIONED GRID/BLOCK COMPRESSION              OPEN",
    "SCHANUEL                                               NOT CLAIMED",
):
    require(anchor in text, f"missing status anchor: {anchor}")

H, U, V, W, x, t = sp.symbols("H U V W x t")
r = 5
q = r - 1
Z = sp.Symbol("Z")
S = sp.zeros(q)
for i in range(q - 1):
    S[i, i + 1] = 1
K = (sp.eye(q) + H * S).col_join(sp.Matrix([[H] + [0] * (q - 1)]))

minors = []
for deleted_row in range(r):
    rows = [i for i in range(r) if i != deleted_row]
    minors.append(sp.factor(K.extract(rows, range(q)).det()))
expected = [-H ** (i + 1) for i in range(q)] + [1]
require(all(sp.simplify(a - b) == 0 for a, b in zip(minors, expected)),
        f"unexpected primitive minor vector: {minors}")
require(sp.gcd_list(minors) == 1, "maximal minors are not primitive")

# Positive-degree Taylor translation is square unipotent and preserves all
# maximal minors under right multiplication.
R = sp.Matrix(q, q, lambda a, j: sp.binomial(a + 1, j + 1) * x ** (a - j)
              if a >= j else 0)
require(R.det() == 1, "positive-degree Taylor translation is not unipotent")
translated_minors = []
for deleted_row in range(r):
    rows = [i for i in range(r) if i != deleted_row]
    translated_minors.append(sp.factor((K * R).extract(rows, range(q)).det()))
require(all(sp.simplify(a - b) == 0 for a, b in zip(minors, translated_minors)),
        "Taylor translation changed complementary minors")

# Check that the prescribed K really comes from one integer P(Z,W): rational
# Lagrange interpolation, followed by one common denominator, is sufficient.
ms = list(range(1, r + 1))
ws = [3 * 2**m for m in ms]
g = []
for a in range(1, r):
    vals = [K[i, a - 1] / sp.Integer(ms[i] ** a) for i in range(r)]
    g.append(sp.interpolate(list(zip(ws, vals)), W))
denominators = [term.q for poly in g for term in sp.Poly(poly, W, H).coeffs()]
D = sp.ilcm(*denominators)
P = 1 + sum(sp.expand(D * g[a - 1]) * Z**a for a in range(1, r))
require(sp.Poly(P, Z, W).content() == 1, "interpolated P_H is not primitive")
for i, (m, w) in enumerate(zip(ms, ws)):
    specialized = sp.Poly(sp.expand(P.subs({Z: m * U, W: w})), U)
    require(all(specialized.coeff_monomial(U**a) == D * K[i, a - 1]
                for a in range(1, r)), "interpolation did not realize K")

# For G=V, the Sylvester resultant is the specialization at V=0, up to the
# row-order sign used by the symbolic library.
Q = sp.expand(P.subs({Z: 2 * U + V, W: 12}, simultaneous=True))
res = sp.resultant(V, Q, V)
specialized = sp.expand(P.subs({Z: 2 * U, W: 12}, simultaneous=True))
require(sp.simplify(res - specialized) == 0 or sp.simplify(res + specialized) == 0,
        "linear Sylvester resultant identity failed up to row-order sign")

# The exponential deformation differentiates by D=partial_Z+W partial_W.
p00, p10, p01, p20, p11, p02 = sp.symbols("p00 p10 p01 p20 p11 p02")
Ptest = p00 + p10 * Z + p01 * W + p20 * Z**2 + p11 * Z * W + p02 * W**2
deformed = Ptest.subs({Z: Z + t, W: W * sp.exp(t)}, simultaneous=True)
D1 = sp.diff(Ptest, Z) + W * sp.diff(Ptest, W)
D2 = sp.diff(D1, Z) + W * sp.diff(D1, W)
require(sp.simplify(sp.diff(deformed, t).subs(t, 0) - D1) == 0,
        "first invariant Hasse derivative failed")
require(sp.simplify(sp.diff(deformed, t, 2).subs(t, 0) - D2) == 0,
        "second invariant Hasse derivative failed")

print("PASS: corrected Sylvester max-type compression audit")
print(f"  rank r={r}; interpolation denominator D={D}")
print("  primitive complementary-minor norm grows at least as H^(r-1)")
print("  exponential deformation reproduces D and D^2")
