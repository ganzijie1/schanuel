"""Exact checks for mesoscopic short-packet rational spanning."""

from __future__ import annotations

from itertools import combinations_with_replacement
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MESOSCOPIC-LOCAL-PACKET-RATIONAL-SPAN-AUDIT.md"


def jet_matrix(m: int, blocks: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if h < i else factorial(h) // factorial(h - i) * j ** (h - i)
                for j in range(blocks)
                for i in range(m)
            ]
            for h in range(t)
        ]
    )


def shifted(vector: sp.Matrix, m: int, local_blocks: int, global_blocks: int, s: int) -> sp.Matrix:
    result = sp.zeros(m * global_blocks, 1)
    for j in range(local_blocks):
        for i in range(m):
            result[(s + j) * m + i] = vector[j * m + i]
    return result


def shift_matrix(
    vectors: list[sp.Matrix], m: int, local_blocks: int, global_blocks: int
) -> sp.Matrix:
    columns = []
    for s in range(global_blocks - local_blocks + 1):
        columns.extend(
            shifted(vector, m, local_blocks, global_blocks, s) for vector in vectors
        )
    return sp.Matrix.hstack(*columns)


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "LOCAL_SHORT_SUBSPACE_CODIMENSION_BOUND:             PROVED",
        "M_INDEPENDENT_TARGET_SCALE_LOCAL_VECTORS:           PROVED",
        "FULL_LOCAL_KERNEL_NEEDED_FOR_GLOBAL_SPAN:           FALSE",
        "FULL_LOCAL_WINDOW_TRANSLATES_SPAN_GLOBAL_KERNEL:    PROVED",
        "SHORT_PACKET_GLOBAL_SPAN_EQUIVALENT_TO_TOEPLITZ_RANK: PROVED",
        "BV_PRODUCT_IMPLIES_SHORT_PACKET_TOEPLITZ_RANK:      FALSE",
        "SHORT_SPACE_IS_WINDOW_REFLECTION_INVARIANT:         PROVED",
        "ZK_F_T_MINUS_K_PROPER_STABLE_CHANNEL:               PROVED",
        "Z_W_A_REFLECTION_CLOSURES_FORCE_FULL_CHANNEL_RANK:  FALSE",
        "FILTRATION_BREAKING_B_OPERATOR_PRESERVES_F_T:       PROVED",
        "B_ITERATION_BUDGET_CLOSES_CURRENT_MISSING_CHANNELS: FALSE",
        "M_X_DELTA_R_SUBLINEAR_SPECTRAL_BREAKER:             IMPOSSIBLE",
        "ACTIVE_SHORT_PACKET_TOEPLITZ_CONTROLLABILITY:       OPEN",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_full_local_window_generation() -> None:
    # The condition (W-1)m >= T is the block-elimination hypothesis.
    for m, w, t, global_blocks in ((1, 3, 2, 6), (2, 4, 4, 7), (2, 5, 6, 8), (3, 4, 7, 7)):
        assert (w - 1) * m >= t
        local_j = jet_matrix(m, w, t)
        global_j = jet_matrix(m, global_blocks, t)
        local_kernel = local_j.nullspace()
        toeplitz = shift_matrix(local_kernel, m, w, global_blocks)
        assert global_j * toeplitz == sp.zeros(t, toeplitz.cols)
        assert toeplitz.rank() == global_j.cols - global_j.rank()


def check_finite_boundary_counterexample() -> None:
    m, t, w, global_blocks = 1, 1, 3, 6  # B=5.
    u0 = sp.Matrix([-1, 1, 0])
    u1 = sp.Matrix([0, -1, 1])
    local_j = jet_matrix(m, w, t)
    global_j = jet_matrix(m, global_blocks, t)
    assert local_j * u0 == sp.zeros(t, 1)
    assert local_j * u1 == sp.zeros(t, 1)
    assert (u0.T * u0)[0] == 2 == (u1.T * u1)[0]

    one_generator = shift_matrix([u0], m, w, global_blocks)
    full_packet = shift_matrix([u0, u1], m, w, global_blocks)
    assert one_generator.rank() == 4
    assert full_packet.rank() == 5 == global_j.cols - global_j.rank()
    assert global_j * full_packet == sp.zeros(t, full_packet.cols)

    # A reflection-invariant short packet can still omit a polynomial
    # channel: X^2-1 has the unwanted extra factor X+1.
    bad = sp.Matrix([-1, 0, 1])
    reflected_bad = sp.Matrix(list(reversed(list(bad))))
    assert reflected_bad == -bad
    assert local_j * bad == sp.zeros(t, 1)
    assert (bad.T * bad)[0] == 2
    bad_toeplitz = shift_matrix([bad], m, w, global_blocks)
    assert bad_toeplitz.rank() == 4 < global_j.cols - global_j.rank()

    # u0=X-1 generates the full infinite ideal, yet the finite width-three
    # shift range omits the terminal adjacent difference.
    x = sp.symbols("x")
    assert sp.Poly(x - 1, x).degree() == 1
    assert sp.gcd(sp.Poly(x - 1, x), sp.Poly(x * (x - 1), x)) == sp.Poly(x - 1, x)


def check_window_reflection() -> None:
    for m, w, t in ((2, 4, 5), (2, 5, 6), (3, 4, 7)):
        jets = jet_matrix(m, w, t)
        for vector in jets.nullspace():
            reflected = sp.zeros(m * w, 1)
            for j in range(w):
                for i in range(m):
                    reflected[j * m + i] = (-1) ** i * vector[(w - 1 - j) * m + i]
            assert jets * reflected == sp.zeros(t, 1)
            assert (reflected.T * reflected)[0] == (vector.T * vector)[0]


def additive_shift_embedding(source_m: int, target_m: int, w: int, k: int) -> sp.Matrix:
    embedding = sp.zeros(target_m * w, source_m * w)
    for j in range(w):
        for i in range(source_m):
            embedding[j * target_m + i + k, j * source_m + i] = 1
    return embedding


def a_operator(m: int, w: int, t: int) -> sp.Matrix:
    # A_T=Z(partial_Z+W partial_W)-T maps additive width m to m+1.
    operator = sp.zeros((m + 1) * w, m * w)
    for j in range(w):
        for i in range(m):
            operator[j * (m + 1) + i, j * m + i] += i - t
            operator[j * (m + 1) + i + 1, j * m + i] += j
    return operator


def b_operator(m: int, w: int) -> sp.Matrix:
    # B=(X-1)(partial_Z+X partial_X), from spectral width w to w+1.
    delta = sp.zeros(m * w, m * w)
    for j in range(w):
        for i in range(m):
            if i > 0:
                delta[j * m + i - 1, j * m + i] += i
            delta[j * m + i, j * m + i] += j
    multiply_x_minus_one = sp.zeros(m * (w + 1), m * w)
    for j in range(w):
        for i in range(m):
            multiply_x_minus_one[(j + 1) * m + i, j * m + i] += 1
            multiply_x_minus_one[j * m + i, j * m + i] -= 1
    return multiply_x_minus_one * delta


def check_proper_stable_channels() -> None:
    for m, w, t, k in ((3, 4, 6, 1), (4, 4, 7, 2), (4, 5, 9, 1)):
        source_m = m - k
        source_t = t - k
        source_j = jet_matrix(source_m, w, source_t)
        target_j = jet_matrix(m, w, t)
        embedding = additive_shift_embedding(source_m, m, w, k)
        channel_basis = embedding * sp.Matrix.hstack(*source_j.nullspace())
        assert target_j * channel_basis == sp.zeros(t, channel_basis.cols)
        expected_dim = source_m * w - source_t
        ambient_dim = m * w - t
        assert channel_basis.rank() == expected_dim
        assert ambient_dim - expected_dim == k * (w - 1)

        # A_T Z^k = Z^k A_(T-k), with both codomains enlarged by one
        # additive layer.  This also checks that no top layer was truncated.
        left = a_operator(m, w, t) * embedding
        output_embedding = additive_shift_embedding(source_m + 1, m + 1, w, k)
        right = output_embedding * a_operator(source_m, w, source_t)
        assert left == right

        # A_T raises the origin order by one on every literal kernel vector.
        for vector in target_j.nullspace():
            image = a_operator(m, w, t) * vector
            assert jet_matrix(m + 1, w, t + 1) * image == sp.zeros(t + 1, 1)

            b_image = b_operator(m, w) * vector
            assert jet_matrix(m, w + 1, t) * b_image == sp.zeros(t, 1)

    # B actually leaves the Z-divisibility filtration: for P=Z(X-1), the
    # partial_Z term produces (X-1)^2 with nonzero Z^0 component.
    m, w = 2, 2
    p = sp.Matrix([0, -1, 0, 1])  # blocks: (i=0,i=1), P=Z(X-1)
    bp = b_operator(m, w) * p
    assert any(bp[j * m] != 0 for j in range(w + 1))


def check_product_tail_lemma() -> None:
    # Exhaustive rational-free integer samples of monotone minima.  The test
    # checks both lambda_q^(d-q+1) <= product and the H-tail dimension bound.
    for d in range(2, 8):
        for minima in combinations_with_replacement(range(1, 6), d):
            product = sp.prod(minima)
            for q in range(1, d + 1):
                assert minima[q - 1] ** (d - q + 1) <= product
            for h in range(2, 6):
                short_rank = sum(value <= h for value in minima)
                if short_rank < d:
                    assert sp.Rational(d - short_rank) < sp.log(product) / sp.log(h)


def check_active_exponents() -> None:
    m = sp.Rational(6, 5)
    t = sp.Rational(27, 20)
    w = sp.Rational(11, 20)
    b = sp.Rational(3, 5)
    local_d = m + w
    log_covol = sp.Rational(27, 10)
    average = log_covol - local_d
    defect = sp.Integer(1)  # N/log N has power one.
    short_codim = log_covol - defect
    missing_channels = max(t - w, short_codim - w)
    naive_global_unresolved = missing_channels + b
    assert local_d == sp.Rational(7, 4)
    assert average == sp.Rational(19, 20) < 1
    assert short_codim == sp.Rational(17, 10) < local_d
    assert missing_channels == sp.Rational(23, 20) < m
    assert naive_global_unresolved == sp.Rational(7, 4) == local_d


def check_high_order_breaker_degree_barrier() -> None:
    x, z = sp.symbols("x z")
    for r in range(1, 8):
        canonical = (x - 1) ** r
        series = sp.series(canonical.subs(x, sp.exp(z)), z, 0, r + 2).removeO()
        assert sp.expand(series).coeff(z, r) == 1
        assert all(sp.expand(series).coeff(z, j) == 0 for j in range(r))

        # A nonzero polynomial of degree < r cannot have root multiplicity r
        # at X=1.  Exact derivative conditions make this a square system.
        coefficients = sp.symbols(f"a0:{r}")
        polynomial = sum(coefficients[j] * x**j for j in range(r))
        equations = [sp.diff(polynomial, x, j).subs(x, 1) for j in range(r)]
        solution = sp.solve(equations, coefficients, dict=True)
        assert solution == [{coefficient: 0 for coefficient in coefficients}]


def main() -> None:
    require_markers()
    check_full_local_window_generation()
    check_finite_boundary_counterexample()
    check_window_reflection()
    check_proper_stable_channels()
    check_product_tail_lemma()
    check_active_exponents()
    check_high_order_breaker_degree_barrier()
    print("PASS: mesoscopic short-subspace bounds and exact Toeplitz span gap")


if __name__ == "__main__":
    main()
