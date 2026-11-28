"""Exact height of the original-basis contraction for (2X-t).

This isolates the archimedean size of the same relation/four-face
totalization whose endpoint cokernel is Z/2^T Z.  It is a principal-family
certificate, not an arbitrary relation-prime bound.
"""

from __future__ import annotations

import sympy as sp

from crc_four_face_nontrivial_primary_totalization import relation_presentation
from crc_wmtt_four_face_totalization import four_face_completion


def norm1(matrix: sp.Matrix) -> int:
    return max(
        (
            sum(abs(int(matrix[row, column])) for row in range(matrix.rows))
            for column in range(matrix.cols)
        ),
        default=0,
    )


def verify(degree: int) -> dict[str, object]:
    assert degree >= 1
    d_k1, d_k2, pi_k, h_k0, h_k1, _, _ = four_face_completion()
    drel, _, _, pi_rel, hrel = relation_presentation(degree)

    p, ell = degree + 1, degree
    k0, k1, k2 = d_k1.rows, d_k1.cols, d_k2.cols

    d1 = sp.kronecker_product(d_k1, sp.eye(p)).row_join(
        sp.kronecker_product(sp.eye(k0), drel)
    )
    d2 = sp.Matrix.vstack(
        sp.Matrix.hstack(
            sp.kronecker_product(d_k2, sp.eye(p)),
            -sp.kronecker_product(sp.eye(k1), drel),
        ),
        sp.Matrix.hstack(
            sp.zeros(k0 * ell, k2 * p),
            sp.kronecker_product(d_k1, sp.eye(ell)),
        ),
    )
    d3 = sp.Matrix.vstack(
        sp.kronecker_product(sp.eye(k2), drel),
        sp.kronecker_product(d_k2, sp.eye(ell)),
    )

    h0 = sp.Matrix.vstack(
        sp.kronecker_product(h_k0, sp.eye(p)),
        sp.kronecker_product(pi_k, hrel),
    )
    h1 = sp.diag(
        sp.kronecker_product(h_k1, sp.eye(p)),
        sp.kronecker_product(h_k0, sp.eye(ell)),
    )
    h2 = sp.Matrix.hstack(
        sp.zeros(k2 * ell, k2 * p),
        sp.kronecker_product(h_k1, sp.eye(ell)),
    )
    projection = sp.kronecker_product(pi_k, pi_rel)

    assert d1 * h0 + projection == sp.eye(d1.rows)
    assert h0 * d1 + d2 * h1 == sp.eye(d1.cols)
    assert h1 * d2 + d3 * h2 == sp.eye(d2.cols)
    assert h2 * d3 == sp.eye(d3.cols)

    # In the monomial bases hrel[i,j]=-2^(i-j) for j<=i<T.
    for row in range(degree):
        for column in range(degree + 1):
            expected = -(2 ** (row - column)) if column <= row else 0
            assert hrel[row, column] == expected

    relation_norm = norm1(hrel)
    total_norms = (norm1(h0), norm1(h1), norm1(h2))
    assert relation_norm == 2**degree - 1
    assert total_norms == (2**degree - 1, 1, 1)

    return {
        "degree": degree,
        "primary_modulus": 2**degree,
        "relation_contraction_norm_1": relation_norm,
        "total_contraction_norms_1": total_norms,
        "exact_log_scale": "log ||h_tot||_1 = log(2^T-1) < T log 2",
        "hilbert_rank_multiplier": False,
        "same_original_bases": True,
        "arbitrary_prime_claimed": False,
        "gate_i_closed": False,
    }


def main() -> None:
    # Full total-complex matrix products grow cubically; four degrees are
    # enough to regress the closed formulas without wasting memory or time.
    for degree in range(1, 5):
        print(verify(degree))
    print("PRINCIPAL_TOTALIZED_CONTRACTION_HEIGHT=PASS")


if __name__ == "__main__":
    main()
