"""Low-memory checks for the literal T4 Arakelov/metric bridge audit."""

from __future__ import annotations

from math import gcd, log
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SAME-OBJECT-ARAK-SATURATION-ACTUAL-METRIC-BRIDGE-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def valuation(value: int, prime: int) -> int:
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def conormal_content(point: int) -> int:
    row = (
        point * point - 2 * point,
        -point * point,
        0,
        0,
        -(point * point - 2 * point),
        point * point,
    )
    content = 0
    for entry in row:
        content = gcd(content, abs(entry))
    assert content == abs(point) * gcd(abs(point), 2)
    return content


def literal_scalar_saturation() -> None:
    # Full actual Phi_q is enough here: it is the maximal fixed packet X.
    # The q=0,1 windows keep this regression low-memory.
    for q in (0, 1):
        phi = production_matrix(
            target_labels(q, ordinary_order=1, colours=1),
            source_labels(q, modes=2, orders=3),
        )
        rank = phi.rank()
        assert rank == 4 * q + 6
        base = smith_factors(phi)
        assert base == (1,) * (rank - 1) + (2,)

        for point, prime in ((3, 3), (9, 3), (4, 2)):
            g = conormal_content(point)
            scaled = smith_factors(g * phi)

            # Scalar multiplication does not change the rational image.
            assert phi.row_join(g * phi).rank() == rank
            assert (g * phi).rank() == rank

            # Every nonzero Smith exponent shifts by v_p(g), exactly the
            # local SameObjectArakelovSaturationIdentity.
            shift = sum(valuation(d, prime) for d in scaled) - sum(
                valuation(d, prime) for d in base
            )
            assert shift == rank * valuation(g, prime)


def four_face_typed_split() -> None:
    # Primitive signed four-face model: eight unit pairs and one quotient.
    d_k = sp.zeros(9, 12)
    for index in range(8):
        d_k[index + 1, index] = 1
    assert smith_factors(d_k) == (1,) * 8

    # One conormal row at x=3 has content 3 and admits a primitive Bezout
    # reduction.  SymPy's gcdex supplies an explicit two-coordinate witness.
    x = 3
    a, b = x * x - 2 * x, -(x * x)
    s, t, h = sp.gcdex(a, b)
    assert int(h) == conormal_content(x)
    assert int(s * a + t * b) == int(h)


def metric_nonidentifiability() -> None:
    # Same rank-one lattice, endpoint, row label, saturation and based map.
    p = sp.Matrix([[1]])
    s = sp.Matrix([[1]])
    g_roy = sp.Matrix([[1]])
    g_t2 = sp.Matrix([[4]])
    assert p == p * s
    assert s.T * g_t2 * s != g_roy

    z = sp.Matrix([[1]])
    det_roy = int((z.T * g_roy * z).det())
    det_t2 = int(((s * z).T * g_t2 * (s * z)).det())
    delta = 0.5 * log(det_roy) - 0.5 * log(det_t2)
    assert abs(delta + log(2)) < 1e-12

    # A rational after-the-fact isometry carries an unowned denominator.
    s_half = sp.Matrix([[sp.Rational(1, 2)]])
    assert s_half.T * g_t2 * s_half == g_roy
    assert s_half[0, 0].q == 2


def schur_metric_is_mandatory() -> None:
    # A unimodular split preserves the complete determinant, but deleting
    # its unit coordinate requires the quotient (Schur) metric.  The visible
    # coordinate block can be arbitrarily different.
    for shear in (1, 3, 8):
        u = sp.Matrix([[1, shear], [0, 1]])
        gram = u.T * u
        g00 = gram[:1, :1]
        g0r = gram[:1, 1:]
        gr0 = gram[1:, :1]
        grr = gram[1:, 1:]
        schur = grr - gr0 * g00.inv() * g0r
        assert schur == sp.Matrix([[1]])
        assert grr == sp.Matrix([[shear * shear + 1]])
        assert gram.det() == g00.det() * schur.det() == 1


def exact_pullback_formula() -> None:
    # Nontrivial rank-two regression of equation (3.5).
    z = sp.Matrix([[1, 1], [0, 1]])
    s = sp.Matrix([[1, 2], [0, 1]])
    g_roy = sp.diag(2, 3)
    g_t2 = sp.diag(5, 7)
    left = (z.T * g_roy * z).det()
    right = ((s * z).T * g_t2 * (s * z)).det()
    assert left > 0 and right > 0
    assert sp.simplify(right - s.det() ** 2 * z.det() ** 2 * g_t2.det()) == 0
    correction = sp.Rational(1, 2) * sp.log(left / right)
    expected = sp.log(sp.sqrt(left / right))
    assert abs(float(sp.N(correction - expected))) < 1e-12


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "LITERAL_T4_SCALAR_SATURATION_IDENTITY:              PROVED",
        "SAME_LITERAL_RATIONAL_IMAGE_AND_SATURATION:          PROVED",
        "ROY_TO_ACTUAL_WEIGHTED_T2_BASED_MAP:                 NOT CONSTRUCTED",
        "ACTUAL_GLOBAL_WEIGHTED_T2_GRAM:                      NOT CONSTRUCTED",
        "ROY_T2_EXACT_METRIC_COMPARISON:                      OPEN",
        "G_Roy,I=S_I^T G_T2 S_I",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    four_face_typed_split()
    literal_scalar_saturation()
    metric_nonidentifiability()
    schur_metric_is_mandatory()
    exact_pullback_formula()
    report_contract()
    print("T4_SAME_OBJECT_ARAK_SATURATION_ACTUAL_METRIC_BRIDGE=PASS")


if __name__ == "__main__":
    main()
