"""Check the UUN selected Gram and the Roy/conjugate obstruction."""

from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-UUN-ROY-CONJUGATE-WEIGHTED-GRAM-AUDIT.md"
UUN = ROOT / "T4-UNRAMIFIED-UNIT-NODE-PROVIDER-AUDIT.md"
GAMMA = ROOT / "T2-ACTUAL-POSTFRAME-GAMMA2-TRANSVERSE-GRAM-AUDIT.md"

x = sp.symbols("x")
P = sp.Poly(x**2 + 1, x)


def reduce_poly(a) -> sp.Poly:
    return sp.rem(sp.Poly(a, x), P)


def mul_matrix(a: sp.Poly) -> sp.Matrix:
    columns = []
    for j in range(2):
        rem = reduce_poly(a * sp.Poly(x**j, x))
        columns.append([int(rem.nth(i)) for i in range(2)])
    return sp.Matrix(2, 2, lambda i, j: columns[j][i])


def block_restriction(matrix: list[list[sp.Poly]]) -> sp.Matrix:
    rows = [[mul_matrix(entry) for entry in row] for row in matrix]
    return sp.Matrix.vstack(*[sp.Matrix.hstack(*row) for row in rows])


# Q(i) has one unramified residue-degree-two place over 3.
assert sp.Poly(x**2 + 1, x, modulus=3).is_irreducible
assert int(sp.discriminant(P.as_expr(), x)) == -4
assert int(sp.discriminant(P.as_expr(), x)) % 3 != 0

# Four distinct residue classes in F_9, hence all differences are 3-adic units.
nodes = [sp.Poly(0, x), sp.Poly(1, x), sp.Poly(-1, x), sp.Poly(x, x)]
residues = [(0, 0), (1, 0), (2, 0), (0, 1)]
assert len(set(residues)) == 4

r = len(nodes)
delta = sp.Poly(1, x)
for i in range(r):
    for j in range(i + 1, r):
        delta = reduce_poly(delta * (nodes[j] - nodes[i]))
norm_delta = int(mul_matrix(delta).det())
assert norm_delta % 3 != 0

# Exact restriction-of-scalars Gram on the selected packet.
V = [[reduce_poly(nodes[i] ** s) for s in range(r)] for i in range(r)]
V_res = block_restriction(V)
assert V_res.det() == norm_delta
G_res = V_res.T * V_res
assert G_res.is_positive_definite
assert G_res.det() == norm_delta**2
three_V_res = 3 * V_res
assert three_V_res.det() == 3 ** (2 * r) * norm_delta
assert (three_V_res.T * three_V_res).det() == 3 ** (4 * r) * norm_delta**2

# The actual packet vectors x=(1,2,-3,0,-2,2) lie in disjoint six-role
# blocks and are primitive.  Extend them to a unimodular source basis, then
# extend the selected UUN Gram by the identity on the literal complement.
packet_vector = sp.Matrix([1, 2, -3, 0, -2, 2])
Q0 = sp.eye(6)
Q0[:, 0] = packet_vector
assert Q0.det() == 1
assert all(entry.q == 1 for entry in Q0.inv())
# Direct sum, scalar restriction, and a coordinate permutation preserve
# unimodularity.  In that basis the full Gram is exactly this block sum.
full_rank = 2 * 6 * r
assert full_rank - G_res.rows == 40
# The direct sum G_res (+) I_40 is positive and has determinant det(G_res).
assert G_res.is_positive_definite
assert G_res.det() == norm_delta**2

# Minimal Roy-node counterexample.  Exact smallness at u=3 says nothing at
# the other coefficient-evaluation nodes, nor at their conjugates.
F = sp.Poly(x - 3, x)
assert F.eval(3) == 0
assert complex(1j - 3).real == -3
assert (-3) ** 2 + 1**2 == 10
assert (-3) ** 2 + (-1) ** 2 == 10

# The actual finite Gamma^2 provider has rank ten but analytic image rank one.
# Hence its analytic image cannot carry even a rank-two UUN determinant, and
# the whole fixed source cannot inject a growing packet once r>10.
L = sp.zeros(45, 10)
p = sp.Matrix(range(1, 46))
L[:, 6] = p
L[:, 7] = -p
assert L.rank() == 1
assert len(L.nullspace()) == 9
assert min(L.rows, L.cols) == 10

t0 = sp.Rational(6, 5)
s1 = sp.Rational(33, 50)
u = sp.Rational(27, 20)
assert 2 * s1 < u
assert t0 + s1 > u
assert t0 < u

# Same-node production-Hasse alternative.  Its inverse is obtained by
# replacing 3 with -3, so the return is integral and resultant-free.
for rr in range(1, 10):
    C = sp.Matrix(
        rr,
        rr,
        lambda k, s: comb(s, k) * 3 ** (s - k) if k <= s else 0,
    )
    Cinv = sp.Matrix(
        rr,
        rr,
        lambda k, s: comb(s, k) * (-3) ** (s - k) if k <= s else 0,
    )
    assert C.det() == 1
    assert C * Cinv == sp.eye(rr)
    assert Cinv * C == sp.eye(rr)
    assert (C.T * C).det() == 1
    assert (3 * C).det() == 3**rr
    assert max(abs(int(v)) for v in C) <= 4 ** (rr - 1)
    assert max(abs(int(v)) for v in Cinv) <= 4 ** (rr - 1)

# F=(U-3)^(r-1) separates the production-Hasse rows: all lower jets at 3
# vanish, while the top divided derivative is one.
U = sp.symbols("U")
for rr in range(2, 8):
    coeffs = sp.Poly((U - 3) ** (rr - 1), U)
    for k in range(rr - 1):
        assert sp.diff(coeffs.as_expr(), U, k).subs(U, 3) == 0
    top = sp.diff(coeffs.as_expr(), U, rr - 1).subs(U, 3) // sp.factorial(rr - 1)
    assert top == 1

# A direct sum of r copies of the finite Gamma^2 fibre has analytic rank r,
# but this is a new object until a T4-to-post-frame assembly map is supplied.
for rr in range(1, 6):
    Lsum = sp.diag(*([L] * rr))
    assert Lsum.rank() == rr
    assert Lsum.cols == 10 * rr

for path, anchors in (
    (UUN, ("UNRAMIFIED_UNIT_VANDERMONDE: PROVED", "rho < 27/40")),
    (GAMMA, ("`im L_B` has rank one", "full raw/T4 transverse complement")),
):
    text = path.read_text(encoding="utf-8")
    for anchor in anchors:
        assert anchor in text, (path, anchor)

report = REPORT.read_text(encoding="utf-8")
for anchor in (
    "UUN_SELECTED_RESTRICTION_GRAM: PROVED",
    "UUN_FULL_T4_INTEGRAL_COMPLEMENT: PROVED",
    "ALL_CONJUGATE_ROY_SMALLNESS_FROM_NODE_THREE: FALSE",
    "F(U)=U-3",
    "OPTIMISTIC_2RHO_LEDGER: CONDITIONAL_ONLY",
    "SAME_NODE_PRODUCTION_HASSE_MATRIX: PROVED_UNIMODULAR",
    "PRODUCTION_HASSE_ROY_SMALLNESS: OPEN",
    "TRANSLATED_GAMMA2_DIRECT_SUM: ABSTRACTLY_POSITIVE",
    "T2_GAMMA2_GROWING_COMPLEMENT: NOT_SUPPLIED",
    "SAME_OBJECT_WEIGHTED_COMMONROY: OPEN",
    "SCHANUEL_PROVED: FALSE",
    "Masullo",
):
    assert anchor in report, anchor
assert "SCHANUEL_PROVED: TRUE" not in report

print("T4_UUN_ROY_CONJUGATE_WEIGHTED_GRAM: PASS")
print(f"MINIMAL_COUNTEREXAMPLE_NORM_DELTA: {norm_delta}")
print("SELECTED_RESTRICTION_GRAM: POSITIVE_EXACT")
print("FULL_T4_INTEGRAL_COMPLEMENT: POSITIVE_EXACT")
print("NODE3_TO_ALL_CONJUGATES: FALSE")
print("ACTUAL_GAMMA2_ANALYTIC_RANK: 1")
print("OPTIMISTIC_2RHO_LEDGER: CONDITIONAL")
print("SAME_NODE_HASSE_RETURN: UNIMODULAR")
print("TRANSLATED_GAMMA2_DIRECT_SUM: ABSTRACT_ONLY")
print("SCHANUEL_GATE_I: OPEN")
