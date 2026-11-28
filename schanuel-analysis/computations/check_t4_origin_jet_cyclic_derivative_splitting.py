from math import factorial, gcd, isqrt
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-CYCLIC-DERIVATIVE-SPLITTING-AUDIT.md"


def columns(A, B):
    return [(i, j) for i in range(A + 1) for j in range(B + 1)]


def jet_matrix(A, B, rows):
    cols = columns(A, B)
    return sp.Matrix([
        [0 if i > k else factorial(k) // factorial(k - i) * j ** (k - i)
         for i, j in cols]
        for k in rows
    ])


def derivation_matrix(A, B):
    cols = columns(A, B)
    pos = {c: n for n, c in enumerate(cols)}
    M = sp.zeros(len(cols), len(cols))
    for n, (i, j) in enumerate(cols):
        if i:
            M[pos[(i - 1, j)], n] += i
        M[n, n] += j
    return M


def determinantal_divisor(M):
    S = smith_normal_form(M, domain=ZZ)
    rank = M.rank()
    out = 1
    for i in range(rank):
        out *= abs(int(S[i, i]))
    return out


def adjacent_index(A, B, T, q):
    d0 = determinantal_divisor(jet_matrix(A, B, range(T)))
    d1 = determinantal_divisor(jet_matrix(A, B, range(T + q)))
    assert d1 % d0 == 0
    return d1 // d0


def primitive_exact_order_vector(A, B, L):
    JL = jet_matrix(A, B, range(L))
    next_row = jet_matrix(A, B, [L])
    for v in JL.nullspace():
        if (next_row * v)[0] != 0:
            den = 1
            for x in v:
                den = sp.ilcm(den, int(sp.denom(x)))
            w = [int(den * x) for x in v]
            content = 0
            for x in w:
                content = gcd(content, abs(x))
            return sp.Matrix([x // content for x in w])
    raise AssertionError("no exact-order vector")


def check_orbit(A, B, T, q):
    L = T + q - 1
    P = primitive_exact_order_vector(A, B, L)
    D = derivation_matrix(A, B)
    JT = jet_matrix(A, B, range(T))
    Jadj = jet_matrix(A, B, range(T, T + q))
    JLrow = jet_matrix(A, B, [L])
    c = int((JLrow * P)[0])
    assert c != 0

    orbit = []
    v = P
    for _ in range(q):
        assert JT * v == sp.zeros(T, 1)
        orbit.append(v)
        v = D * v

    packet = sp.Matrix.hstack(*reversed(orbit))
    image = Jadj * packet
    assert image.det() == c ** q

    all_rows = jet_matrix(A, B, range(T + q - 1))
    shifted_rows = jet_matrix(A, B, range(1, T + q))
    assert all_rows * D == shifted_rows

    assert max(sum(abs(int(D[i, j])) for i in range(D.rows))
               for j in range(D.cols)) <= A + B

    dadj = adjacent_index(A, B, T, q)
    assert abs(c) ** q % dadj == 0
    return c, dadj


def perfect_power(n, q):
    if q == 2:
        return isqrt(n) ** 2 == n
    root = int(round(n ** (1.0 / q)))
    return any(r >= 0 and r ** q == n for r in range(max(0, root - 2), root + 3))


for args in [(2, 2, 4, 2), (3, 3, 6, 3), (3, 4, 8, 3)]:
    check_orbit(*args)

assert adjacent_index(2, 2, 4, 2) == 4
assert perfect_power(4, 2)

d = adjacent_index(3, 4, 8, 3)
assert d == 16 * 48 * 48 == 36864
assert not perfect_power(d, 3)

text = REPORT.read_text(encoding="utf-8")
required = [
    "ONE_EXACT_ORDER_SEED_GIVES_Q_INDEPENDENT_DIRECTIONS: PROVED",
    "DERIVATIVE_ORBIT_IMAGE_DETERMINANT:                  |J_L(P)|^q",
    "SINGLE_ORBIT_ALWAYS_SMITH_NORMALIZED:                FALSE",
    "ACTIVE_SHORT_EXACT_ORDER_SEED:                       OPEN",
    "SCHANUEL_PROVED:                                     FALSE",
]
for token in required:
    assert token in text

print("origin-jet cyclic derivative splitting audit: PASS")
