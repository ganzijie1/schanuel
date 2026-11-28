#!/usr/bin/env python3
"""Exact small scans for the unsplit confluent-Krylov mapping cone.

The script compares three coefficient lattices for G=V^2-U-1:
  ambient  : U^e V^v (D_ZW^k P)(mU+V, 3*2^m),
  quotient : the same columns reduced modulo G,
  cone     : ambient columns plus monomial multiples of G.

Here D_ZW=d/dZ+W*d/dW is always applied before specialization.  All ranks,
determinantal divisors and squared primitive Pluecker quotients
are computed exactly over ZZ/QQ.  Floating-point numbers are used only to
print logarithms of exact positive rationals.
"""

from __future__ import annotations

import math
from fractions import Fraction
from itertools import combinations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


U, V, Z, W = sp.symbols("U V Z W")
G = V**2 - U - 1


def derivation_zw(poly: sp.Expr) -> sp.Expr:
    """The source derivation D=d/dZ+W*d/dW, before specialization."""
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def q_grid(P: sp.Expr, M: int, K: int) -> list[sp.Expr]:
    out = []
    for m in range(M + 1):
        current = P
        for _ in range(K):
            out.append(sp.expand(current.subs({Z: m * U + V, W: 3 * 2**m})))
            current = derivation_zw(current)
    return out


def multiplier_grid(E: int) -> list[sp.Expr]:
    return [U**e * V**v for e in range(E + 1) for v in range(2)]


def reduce_curve(poly: sp.Expr) -> sp.Expr:
    return sp.rem(sp.Poly(poly, V, domain=sp.QQ.frac_field(U)),
                  sp.Poly(G, V, domain=sp.QQ.frac_field(U))).as_expr().cancel().expand()


def monomial(poly: sp.Expr) -> dict[tuple[int, int], int]:
    return {mon: int(coeff) for mon, coeff in sp.Poly(poly, U, V).terms()}


def coefficient_matrix(polys: list[sp.Expr]) -> tuple[sp.Matrix, list[tuple[int, int]]]:
    supports = [monomial(p) for p in polys]
    mons = sorted(set().union(*(d.keys() for d in supports)), key=lambda t: (sum(t), t))
    return sp.Matrix([[d.get(mon, 0) for d in supports] for mon in mons]), mons


def independent_rows(matrix: sp.Matrix) -> sp.Matrix:
    if not matrix.rows:
        return matrix
    inds = list(matrix.T.rref()[1])
    return matrix[inds, :]


def det_divisor(matrix: sp.Matrix) -> int:
    rank = matrix.rank()
    if rank == 0:
        return 1
    S = smith_normal_form(matrix, domain=ZZ)
    diagonal = [abs(int(S[i, i])) for i in range(min(S.rows, S.cols)) if S[i, i]]
    ans = 1
    for x in diagonal[:rank]:
        ans *= x
    return ans


def exact_log(q: Fraction) -> float:
    return math.log(q.numerator) - math.log(q.denominator)


def lattice_data(polys: list[sp.Expr]) -> dict[str, object] | None:
    matrix, mons = coefficient_matrix(polys)
    if (0, 0) not in mons:
        return None
    constant = mons.index((0, 0))
    nonconstant = matrix[[i for i in range(matrix.rows) if i != constant], :]
    B = independent_rows(nonconstant)
    A = independent_rows(B.col_join(matrix[constant, :]))
    if A.rank() != B.rank() + 1:
        return None
    delta_B = det_divisor(B)
    delta_A = det_divisor(A)
    gram_B = int((B * B.T).det()) if B.rows else 1
    gram_A = int((A * A.T).det())
    primitive_B_sq = Fraction(gram_B, delta_B**2)
    primitive_A_sq = Fraction(gram_A, delta_A**2)
    covol_sq = primitive_B_sq / primitive_A_sq
    return {
        "ranks": (B.rank(), A.rank()),
        "index": Fraction(delta_A, delta_B),
        "covol_sq": covol_sq,
        "log_covol": 0.5 * exact_log(covol_sq),
    }


def cone_relations(polys: list[sp.Expr]) -> list[sp.Expr]:
    supports = [monomial(p) for p in polys]
    # One monic pivot relation for every high-V monomial which actually occurs.
    # Reduction by G never creates a new V-degree >= 2 monomial, so this is the
    # smallest literal mapping-cone block presenting normal-form reduction.
    high = sorted({(a, b) for d in supports for a, b in d if b >= 2})
    return [sp.expand(U**a * V ** (b - 2) * G) for a, b in high]


def three_models(P: sp.Expr, M: int, K: int, E: int):
    raw = [sp.expand(h * q) for h in multiplier_grid(E) for q in q_grid(P, M, K)]
    reduced = [reduce_curve(p) for p in raw]
    cone = raw + cone_relations(raw)
    return lattice_data(raw), lattice_data(reduced), lattice_data(cone)


def dense_polynomial(A: int, B: int, height: int | None = None) -> sp.Expr:
    terms = []
    for i in range(A + 1):
        for j in range(B + 1):
            coeff = 1 + i + 2 * j
            if height is not None and (i, j) == (A, B):
                coeff = height
            terms.append(coeff * Z**i * W**j)
    return sp.expand(sum(terms))


def fmt_index(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else str(x)


def scan() -> None:
    print("A B M K E | idx(a/q/c) | logcovol(a/q/c) | q-gain | cone-penalty")
    samples = [
        (1, 1, 1, 2, 0),
        (1, 1, 1, 3, 0),
        (1, 1, 2, 3, 0),
        (2, 1, 1, 2, 0),
        (2, 1, 1, 3, 0),
        (2, 1, 2, 3, 0),
        (2, 2, 1, 3, 0),
        (3, 1, 1, 3, 0),
    ]
    for A, B, M, K, E in samples:
        data = three_models(dense_polynomial(A, B), M, K, E)
        if any(d is None for d in data):
            print(A, B, M, K, E, "degenerate")
            continue
        ambient, quotient, cone = data
        assert ambient and quotient and cone
        print(
            A, B, M, K, E, "|",
            "/".join(fmt_index(d["index"]) for d in data), "|",
            "/".join(f'{d["log_covol"]:.8f}' for d in data), "|",
            f'{ambient["log_covol"] - quotient["log_covol"]:.8f}', "|",
            f'{cone["log_covol"] - quotient["log_covol"]:.8f}',
        )

    print("\nheight slopes for the top Z^A W^B coefficient")
    print("A B M K E | ambient quotient cone")
    for params in [(1, 1, 1, 3, 0), (2, 1, 1, 3, 0), (2, 2, 1, 3, 0)]:
        A, B, M, K, E = params
        rows = [three_models(dense_polynomial(A, B, H), M, K, E)
                for H in (10**2, 10**4, 10**6)]
        if any(any(d is None for d in row) for row in rows):
            print(*params, "degenerate")
            continue
        slopes = []
        for model in range(3):
            ys = [row[model]["log_covol"] for row in rows]  # type: ignore[index]
            slopes.append((ys[-1] - ys[-2]) / math.log(100))
        print(*params, "|", " ".join(f"{x:.6f}" for x in slopes))


def self_check() -> None:
    # Regression guard: D_ZW must act before specialization.  For P=ZW,
    # D_ZW(P)=W+ZW, whereas post-specialization U*d_U+d_V gives a different
    # polynomial and is not admissible here.
    regression = q_grid(Z * W, M=1, K=2)
    assert sp.expand(regression[3] - (6 + 6 * (U + V))) == 0

    # The mapping cone presents the same quotient module at finite places.
    for params in [(1, 1, 1, 2, 0), (1, 1, 2, 3, 0), (2, 1, 1, 3, 0)]:
        A, B, M, K, E = params
        ambient, quotient, cone = three_models(dense_polynomial(A, B), M, K, E)
        assert ambient and quotient and cone
        assert quotient["index"] == cone["index"]

    # The contraction is not an isometry for the inherited coefficient norm.
    _, quotient, cone = three_models(dense_polynomial(1, 1), 1, 2, 0)
    assert quotient and cone
    assert quotient["covol_sq"] != cone["covol_sq"]


if __name__ == "__main__":
    self_check()
    scan()
