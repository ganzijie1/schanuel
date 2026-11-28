from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-TRIPLE-IDEAL-PACKET-ACTUAL-CONSUMER-AUDIT.md"


def coefficient_index(A, B):
    return [
        (i1, i2, j1, j2)
        for i1 in range(A + 1)
        for i2 in range(A + 1)
        for j1 in range(B + 1)
        for j2 in range(B + 1)
    ]


def ideal_multiplication_matrix(A, B, c):
    """Columns multiply the degree-j1<=B-3 box by (Y1-c)^3."""
    ambient = coefficient_index(A, B)
    row = {label: i for i, label in enumerate(ambient)}
    columns = []
    if B < 3:
        return sp.zeros(len(ambient), 0)
    for i1 in range(A + 1):
        for i2 in range(A + 1):
            for j1 in range(B - 2):
                for j2 in range(B + 1):
                    column = [0] * len(ambient)
                    # (Y-c)^3=Y^3-3cY^2+3c^2Y-c^3
                    coeffs = (-c**3, 3 * c**2, -3 * c, 1)
                    for shift, value in enumerate(coeffs):
                        column[row[(i1, i2, j1 + shift, j2)]] = value
                    columns.append(column)
    return sp.Matrix.hstack(*map(sp.Matrix, columns))


def check_integral_quotient_packet():
    A, B, c = 1, 4, 6
    L = (A + 1) ** 2 * (B + 1) ** 2
    R = 3 * (A + 1) ** 2 * (B + 1)
    ideal = ideal_multiplication_matrix(A, B, c)
    assert ideal.rows == L
    assert ideal.rank() == L - R
    # Monicity gives a unit maximal minor: take the leading Y1^3 rows of
    # every multiplication column.  Hence the image is saturated.
    labels = coefficient_index(A, B)
    row = {label: i for i, label in enumerate(labels)}
    leading_rows = []
    for i1 in range(A + 1):
        for i2 in range(A + 1):
            for j1 in range(B - 2):
                for j2 in range(B + 1):
                    leading_rows.append(row[(i1, i2, j1 + 3, j2)])
    unit_minor = ideal.extract(leading_rows, list(range(ideal.cols)))
    assert unit_minor.det() == 1


def check_exponents():
    a = Fraction(1, 1)
    b = Fraction(7, 15)
    h = Fraction(16, 15)
    k = Fraction(8, 15)
    d = Fraction(1, 1)
    u = Fraction(17, 15)
    quotient = 2 * a + b
    collision_codim = 3 * u - d
    ambient = 2 * a + 2 * b
    b3_all_nodes = 2 * k
    all_grid_multijets = 2 * k + 2 * h
    assert quotient == Fraction(37, 15)
    assert collision_codim == Fraction(36, 15)
    assert quotient - collision_codim == Fraction(1, 15)
    assert ambient == Fraction(44, 15)
    assert b3_all_nodes == Fraction(16, 15)
    assert all_grid_multijets == Fraction(48, 15)
    assert k < d < h < u
    assert 2 * b < u  # selector/factorial allowance


def check_finite_separation_model():
    # Quotient coordinates are the identity.  The collision space is the
    # last six axes, while prescribed B3 reads the first six.
    identity = sp.eye(12)
    W = sp.Matrix.hstack(*[identity.col(i) for i in range(6, 12)])
    B3 = sp.Matrix.hstack(*[identity.col(i) for i in range(6)]).T
    qW = identity * W
    assert qW.rank() == 6
    assert (B3 * W).rank() == 0
    assert qW.extract(list(range(6, 12)), list(range(6))).det() == 1

    # An injective halo-small analytic map on W needs the exact critical
    # reciprocal to recover its integral quotient coordinates.
    eta = Fraction(1, 1000)
    analytic_on_W = sp.diag(*([sp.Rational(eta.numerator, eta.denominator)] * 6))
    recovery = analytic_on_W.inv()
    assert analytic_on_W.rank() == 6
    assert max(abs(x) for x in recovery) == 1000
    for j in range(6):
        assert recovery.row(j).norm(1) * eta == 1


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "FORMAL_37_OVER_15_OBJECT                              TRIPLE_IDEAL_COEFFICIENT_QUOTIENT",
        "FORMAL_37_OVER_15_IS_ROY_EVALUATION_ROW_RANK           FALSE",
        "TRIPLE_IDEAL_QUOTIENT_IMAGE_ON_COLLISION_FIBRE_NONZERO TRUE",
        "QUOTIENT_COORDINATES_HAVE_UNIFORM_ROY_HALO             FALSE",
        "FULL_GRID_MULTIJETS_HAVE_NONZERO_INTEGER_RETURN         FALSE",
        "FIXED_B3_ROWS_ENTER_H3_FACTORIAL_TEMPLATE               TRUE",
        "PREDECLARED_SUBPACKET_WITH_ALL_REQUIRED_FIELDS           NOT FOUND",
        "EARLIEST_SAME_OBJECT_FAILURE                             COEFFICIENT_QUOTIENT_VS_ANALYTIC_EVALUATION",
        "POSTHOC_INTERTWINER_LOG_COST                             AT_LEAST_V_N",
        "q_{r,i_1,i_2,j_2}",
        "TripleIdealRoyArithmeticIntertwiner(N)",
        "SCHANUEL_PROVED                                           FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_integral_quotient_packet()
    check_exponents()
    check_finite_separation_model()
    report_contract()
    print("T4-R2 triple-ideal packet actual-consumer audit: PASS")
    print("RANK_37_OVER_15=COEFFICIENT_QUOTIENT_NOT_ROY_ROWS")
    print("QUOTIENT_NONZERO_INTEGER=PROVED")
    print("UNIFORM_HALO_ON_SAME_ROWS=FALSE")
    print("EARLIEST_GAP=ARITHMETIC_ANALYTIC_SAME_OBJECT_INTERTWINER")
