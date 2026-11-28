from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ROY-CONTROLLED-INTEGRAL-GRAPH-NORMAL-FORM-AUDIT.md"


def delta_r(M, r):
    value = 0
    for rows in combinations(range(M.rows), r):
        for cols in combinations(range(M.cols), r):
            value = gcd(value, abs(int(M.extract(rows, cols).det())))
    return value


def block_matrix(A0, A1, B1):
    r = A0.rows
    return A0.row_join(A1).col_join(sp.zeros(r).row_join(B1))


# A nontrivial integral graph chart obtained from an arbitrary unimodular
# kernel/complement basis U=[K,C].
r = 2
I = sp.eye(r)
S = sp.Matrix([[1, 2], [0, 1]])
T = sp.Matrix([[2, -1], [1, 3]])
U = I.row_join(T).col_join(S.row_join(I + S * T))
assert U.det() == 1

A0 = sp.diag(2, 3)
A1 = sp.Matrix([[7, -2], [5, 4]])
B1 = sp.Matrix([[2, 1], [0, 3]])
G = block_matrix(A0, A1, B1)
M = G * U.inv()
assert all(x.q == 1 for x in M)
A, B = M[:r, :], M[r:, :]
K, C = U[:, :r], U[:, r:]
assert B * K == sp.zeros(r)
assert A * K == A0
assert B * C == B1
assert delta_r(B, r) == abs(int(B1.det()))
assert abs(int((A * K).det())) == abs(int(M.det())) // delta_r(B, r)
assert abs(int(M.det())) // delta_r(A, r) == (
    abs(int(A0.det() * B1.det())) // delta_r(A, r)
)

# Primitive exterior contraction: the Plucker vector of a primitive kernel
# basis is primitive, and evaluation by wedge^r A gives det(AK).
plucker_K = []
for rows in combinations(range(2 * r), r):
    plucker_K.append(int(K.extract(rows, range(r)).det()))
content_K = 0
for x in plucker_K:
    content_K = gcd(content_K, abs(x))
assert content_K == 1
assert int((A * K).det()) == int(A0.det())


# Two sharp same-marginal-scale families.  The large parameter is either a
# removable graph shear or an intrinsic diagonal block.
H = sp.symbols("H", integer=True, positive=True)
Bsharp = sp.zeros(r).row_join(I)
A_cancel = I.row_join(H * I)
A_large = (H * I).row_join(I)
M_cancel = A_cancel.col_join(Bsharp)
M_large = A_large.col_join(Bsharp)
assert M_cancel.det() == 1
assert sp.expand(M_large.det()) == H ** r


def conditional(A, B):
    sigma_A = A * A.T
    sigma_B = B * B.T
    W = A * B.T
    return sp.simplify(sigma_B - W.T * sigma_A.inv() * W)


assert conditional(A_cancel, Bsharp) == I / (1 + H ** 2)
assert conditional(A_large, Bsharp) == H ** 2 * I / (1 + H ** 2)


# Unit Smith data do not control the height of a unimodular completion.
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


for n in range(4, 12):
    a, b = fib(n), fib(n + 1)
    k = sp.Matrix([a, b])
    Brow = sp.Matrix([[b, -a]])
    assert delta_r(Brow, 1) == 1
    best = None
    for x in range(-3 * b, 3 * b + 1):
        for y in range(-3 * b, 3 * b + 1):
            if abs(a * y - b * x) == 1:
                size = max(abs(x), abs(y))
                best = size if best is None else min(best, size)
    assert best == fib(n - 1)
    assert Brow * k == sp.zeros(1, 1)


# Consecutive derivative orbit and the lowest-tail jet flag.  Entries are
# a_{k+j}; exact order L means a_s=0 for s<L and a_L=c.
def orbit_tail_blocks(r, c):
    L = 4 * r + 1
    T0 = L - 2 * r + 1
    tail = {L: c}
    for s in range(1, 4 * r + 1):
        tail[L + s] = c + 2 * s + 1

    def coeff(index):
        return 0 if index < L else tail[index]

    Xeval = sp.Matrix([
        [coeff(k + j) for j in range(2 * r)]
        for k in range(T0, T0 + 2 * r)
    ])
    Bjet = Xeval[:r, :]
    Ajet = Xeval[r:, :]
    return Ajet, Bjet, Xeval


for rr, c in [(2, 3), (3, 5), (4, -2)]:
    Ajet, Bjet, Xeval = orbit_tail_blocks(rr, c)
    assert Bjet[:, :rr] == sp.zeros(rr)
    assert abs(int(Bjet[:, rr:].det())) == abs(c) ** rr
    assert abs(int(Ajet[:, :rr].det())) == abs(c) ** rr
    graph = Ajet.col_join(Bjet)
    assert abs(int(graph.det())) == abs(c) ** (2 * rr)
    assert abs(int(Xeval.det())) == abs(c) ** (2 * rr)


text = REPORT.read_text(encoding="utf-8")
required = [
    "INTEGRAL_GRAPH_NORMAL_FORM_EXISTS_WITHOUT_DENOMINATORS: PROVED",
    "GRAPH_COMPLETION_HEIGHT_CONTROLLED_BY_SMITH_FACTORS:      FALSE",
    "EXTERIOR_CONTRACTION_BYPASSES_COMPLETION_HEIGHT:           PROVED",
    "DERIVATIVE_ORBIT_LOWEST_TAIL_GRAPH_FORM:                   PROVED_CONDITIONALLY",
    "DERIVATIVE_ORBIT_DIAGONAL_CONTENT_COST:                    r log|c| PER BLOCK",
    "GRAPH_FORM_ALONE_IMPLIES_SUBCRITICAL_BOUND:                FALSE",
    "SCHANUEL_PROVED:                                           FALSE",
]
for token in required:
    assert token in text

print("controlled integral graph normal form audit: PASS")
