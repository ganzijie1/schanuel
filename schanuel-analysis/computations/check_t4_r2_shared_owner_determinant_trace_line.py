from fractions import Fraction
from itertools import combinations
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-SHARED-OWNER-DETERMINANT-TRACE-LINE-AUDIT.md"


def check_determinant_homogeneity_and_normalization():
    s = sp.symbols("s")
    matrix = sp.Matrix([[1, 2, 0], [0, 1, 3], [2, 0, 1]])
    assert (s * matrix).det() == s**3 * matrix.det()

    # The single integer owner det(X)=1 is recovered from the small analytic
    # determinant only by the reciprocal normalization q.
    q = sp.Integer(32)
    x = sp.eye(3)
    a = sp.diag(sp.Rational(1, q), 1, 1)
    y = a * x
    assert x.det() == 1
    assert y.det() == sp.Rational(1, q)
    assert y.det() / a.det() == x.det()
    assert 1 / abs(a.det()) == q


def check_cauchy_binet_has_multiple_owners():
    a = sp.Matrix([[1, 2, 3], [0, 1, 4]])
    x = sp.Matrix([[1, 0], [2, 1], [1, 3]])
    lhs = (a * x).det()
    rhs = 0
    nonzero_terms = 0
    for indices in combinations(range(3), 2):
        a_minor = a[:, indices].det()
        x_minor = x[list(indices), :].det()
        term = a_minor * x_minor
        rhs += term
        nonzero_terms += int(term != 0)
    assert lhs == rhs
    assert nonzero_terms > 1


def check_rank_codimension_sharpness():
    # E is identity of rank R=5.  A codimension-C=2 short span can have image
    # dimension exactly R-C=3.  One adaptive 3-minor survives, while a fixed
    # coordinate involving the last two directions vanishes.
    r, c = 5, 2
    evaluation = sp.eye(r)
    short_basis = sp.Matrix.hstack(*[sp.eye(r)[:, i] for i in range(r - c)])
    image = evaluation * short_basis
    assert image.rank() == r - c
    assert image[: r - c, :].det() == 1
    assert image[r - c :, :] == sp.zeros(c, r - c)


def check_active_exponent_ledger():
    rank = Fraction(37, 15)
    codimension = Fraction(36, 15)
    b3_rank = Fraction(16, 15)
    roy_gain = Fraction(17, 15)
    coefficient_height = Fraction(15, 15)
    conjugate_degree = codimension - b3_rank

    determinant_halo = rank + roy_gain
    determinant_height = rank + coefficient_height
    standard_conjugate_loss = conjugate_degree + coefficient_height

    assert rank > codimension
    assert b3_rank < codimension
    assert determinant_halo == Fraction(54, 15)
    assert determinant_height == Fraction(52, 15)
    assert determinant_halo - determinant_height == Fraction(2, 15)
    assert conjugate_degree == Fraction(20, 15)
    assert standard_conjugate_loss == Fraction(35, 15)
    assert standard_conjugate_loss > roy_gain


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "FORMAL_DETERMINANT_HALO_EXPONENT                     54/15",
        "FORMAL_DETERMINANT_COEFFICIENT_HEIGHT_EXPONENT       52/15",
        "FORMAL_SHARED_OWNER_MARGIN_EXPONENT                   2/15",
        "DETERMINANT_HOMOGENEITY_ALONE_IS_A_NOGO              FALSE",
        "INTERPOLATION_NORMALIZATION_COST_EXPONENT            AT_LEAST_54/15",
        "GROWING_TRACE_STANDARD_CONJUGATE_BOUND_PRESERVES_HALO FALSE",
        "The normalization conservation lemma",
        "SharedOwnerDeterminantFrame(N,p):",
        "RANK_EMBEDDING_MISMATCH_REMOVED                        FALSE",
        "SHARED_OWNER_DETERMINANT_FRAME                         OPEN",
        "SCHANUEL_PROVED                                        FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_determinant_homogeneity_and_normalization()
    check_cauchy_binet_has_multiple_owners()
    check_rank_codimension_sharpness()
    check_active_exponent_ledger()
    report_contract()
    print("T4-R2 shared-owner determinant/trace-line audit: PASS")
    print("FORMAL_DETERMINANT_MARGIN=2/15")
    print("INTERPOLATION_NORMALIZATION_COST=54/15")
    print("DESCENDED_B3_RANK=16/15_LT_36/15")
    print("GROWING_TRACE_CONJUGATE_LOSS=35/15_GT_17/15")
    print("SHARED_OWNER_DETERMINANT_FRAME=OPEN")
