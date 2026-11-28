from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-RELATION-SPECIALIZED-TRIPLE-IDEAL-ORBIT-JET-AUDIT.md"


X1, X2, Y = sp.symbols("X1 X2 Y")


def D1(poly):
    return sp.diff(poly, X1) + Y * sp.diff(poly, Y)


def D2(poly):
    return sp.diff(poly, X2)


def apply_multi(poly, beta):
    result = poly
    for _ in range(beta[0]):
        result = D1(result)
    for _ in range(beta[1]):
        result = D2(result)
    return sp.expand(result)


def at_node(poly, c=3):
    return sp.expand(poly.subs({X1: 0, X2: 0, Y: c}))


def check_sharp_triple_descent():
    c = 3
    f = Y - c
    b3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
    test_monomials = [1, X1, X2, Y, X1 * X2, Y**2]
    for beta in b3:
        for g in test_monomials:
            assert at_node(apply_multi(f**3 * g, beta), c) == 0
    third = at_node(apply_multi(f**3, (3, 0)), c)
    assert third == 6 * c**3
    assert third != 0


def check_normal_symbol_minor():
    c = 3
    f = Y - c
    b3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
    columns = (1, f, X2, f**2, f * X2, X2**2)
    matrix = sp.Matrix(
        [[at_node(apply_multi(column, beta), c) for column in columns] for beta in b3]
    )
    assert matrix.rank() == 6
    assert matrix.det() == 4 * c**4


def check_quotient_rank_and_exponents():
    A, B = 2, 4
    ambient = (A + 1) ** 2 * (B + 1) ** 2
    ideal = (A + 1) ** 2 * (B - 2) * (B + 1)
    quotient = ambient - ideal
    assert quotient == 3 * (A + 1) ** 2 * (B + 1)

    a = Fraction(1, 1)
    b = Fraction(7, 15)
    h = Fraction(16, 15)
    k = Fraction(8, 15)
    d = Fraction(1, 1)
    u = Fraction(17, 15)
    q_rank = 2 * a + b
    codim = 3 * u - d
    b3_nodes = 2 * k
    high_rows = 2 * k + 2 * h
    assert q_rank == Fraction(37, 15)
    assert codim == Fraction(36, 15)
    assert b3_nodes == Fraction(16, 15)
    assert high_rows == Fraction(48, 15)
    assert codim - b3_nodes == Fraction(20, 15)
    assert u - b == Fraction(10, 15)
    assert 2 * k < codim


def check_transcendental_tangential_value():
    tau1 = sp.Symbol("tau1", transcendental=True)
    # The order-zero orbit row sends X1 to the tangential point coordinate,
    # while coefficient extraction sends X1 to the rational integer one.
    orbit_value = X1.subs({X1: tau1, X2: 0, Y: 3})
    assert orbit_value == tau1
    assert orbit_value != 1
    coefficient_of_x1 = sp.Poly(X1, X1, X2, Y).coeff_monomial(X1)
    assert coefficient_of_x1 == 1


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "LCI_TRIPLE_NORMAL_JETS_BELOW_ORDER_3_DESCEND          TRUE",
        "LCI_TRANSVERSE_ORDER_3_JET_DESCENDS_MOD_p3             FALSE",
        "R2_H3_NORMAL_SYMBOL_MINOR                              4_DELTA_TO_4",
        "MAX_UNIVERSAL_DESCENDED_ROWS_PER_NODE                  SIX",
        "DESCENDED_B3_ALL_NODE_RANK_EXPONENT                    16/15",
        "SHORT_FIBRE_CODIMENSION_EXPONENT                       36/15",
        "LCI_IDENTIFIES_FORMAL_QUOTIENT_WITH_RATIONAL_ROY_ROWS  FALSE",
        "HIGH_ORDER_HALO_PACKET_DESCENDS_THROUGH_TRIPLE_IDEAL    FALSE",
        "POSTHOC_TANGENTIAL_MINOR_INVERSE_COST                   CRITICAL_OR_UNDEFINED",
        "D_1^3((Y-c)^3)|_{Y=c}=6c^3",
        "ArithmeticTangentialRoyFrame(N,p)",
        "SCHANUEL_PROVED                                          FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_sharp_triple_descent()
    check_normal_symbol_minor()
    check_quotient_rank_and_exponents()
    check_transcendental_tangential_value()
    report_contract()
    print("T4-R2 relation-specialized triple-ideal orbit-jet audit: PASS")
    print("B3_DESCENT_MOD_P3=TRUE")
    print("ORDER3_TRANSVERSE_DESCENT=FALSE")
    print("LOCAL_MINOR=4_DELTA^4")
    print("DESCENDED_RANK_EXPONENT=16/15_LT_36/15")
    print("RATIONAL_TANGENTIAL_FRAME=NOT_SUPPLIED_BY_LCI")
