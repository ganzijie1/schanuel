from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-ARITHMETIC-TANGENTIAL-ROY-FRAME-TRACE-HEIGHT-AUDIT.md"


def check_relative_trace_norm_target():
    T, a, b = sp.symbols("T a b")
    # In F=Q(T)(w), w^2=T+1, conjugation sends w to -w.
    trace = sp.expand((a + b * sp.sqrt(T + 1)) + (a - b * sp.sqrt(T + 1)))
    norm = sp.expand((a + b * sp.sqrt(T + 1)) * (a - b * sp.sqrt(T + 1)))
    assert trace == 2 * a
    assert norm == a**2 - b**2 * T - b**2

    trace_of_w = trace.subs({a: 0, b: 1})
    norm_of_w = norm.subs({a: 0, b: 1})
    trace_of_T = trace.subs({a: T, b: 0})
    assert trace_of_w == 0
    assert norm_of_w == -(T + 1)
    assert trace_of_T == 2 * T
    assert T in norm_of_w.free_symbols
    assert T in trace_of_T.free_symbols


def check_multipoint_kernel():
    T = sp.symbols("T")
    points = [sp.Rational(0), sp.Rational(1), sp.Rational(3, 2), sp.Rational(-2)]
    kernel = sp.prod(T - point for point in points)
    assert sp.degree(kernel, T) == len(points)
    assert kernel != 0
    for point in points:
        assert sp.expand(kernel.subs(T, point)) == 0


def check_active_exponents():
    b3_rows = Fraction(16, 15)
    codimension = Fraction(36, 15)
    roy_gain = Fraction(17, 15)
    fixed_degree = Fraction(0, 1)
    missing = codimension - b3_rows
    conjugate_degree_to_amplify_b3 = codimension - b3_rows
    full_scalar_row_charge = b3_rows + conjugate_degree_to_amplify_b3

    assert missing == Fraction(20, 15)
    assert b3_rows + fixed_degree < codimension
    assert conjugate_degree_to_amplify_b3 > roy_gain
    assert conjugate_degree_to_amplify_b3 - roy_gain == Fraction(3, 15)
    assert full_scalar_row_charge == codimension


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "Fixed relative-trace lemma",
        "FIXED_NOETHER_RELATIVE_DEGREE_EXPONENT                0",
        "FIXED_RELATIVE_TRACE_TARGET                          Q(T_1,...,T_d)",
        "FIXED_RELATIVE_TRACE_IS_Q_VALUED                     FALSE",
        "CONJUGATE_DEGREE_TO_AMPLIFY_B3_PAST_C                >20/15",
        "CONJUGATE_DEGREE_WITHOUT_B3_SEED                     >36/15",
        "SHARED_PER_CONJUGATE_COST_EXPONENT                   >20/15",
        "FULL_SCALAR_ROW_CHARGE_EXPONENT                      >36/15",
        "PER_CONJUGATE_COST_BELOW_ROY_GAIN                    FALSE",
        "STANDARD_FG_FIELD_HEIGHT_CONTROLS_CHOSEN_EMBEDDING    FALSE",
        "ARITHMETIC_TANGENTIAL_ROY_FRAME_CONSTRUCTED           FALSE",
        "ArithmeticTangentialRoyFrame(N,p):",
        "FixedNoetherRelativeTrace(p):",
        "SCHANUEL_PROVED                                       FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_relative_trace_norm_target()
    check_multipoint_kernel()
    check_active_exponents()
    report_contract()
    print("T4-R2 arithmetic tangential Roy frame trace-height audit: PASS")
    print("FIXED_RELATIVE_TRACE_TARGET=Q(T),NOT_Q")
    print("FIXED_TRACE_RANK_EXPONENT=0")
    print("B3_ROW_EXPONENT=16/15_LT_36/15")
    print("CONJUGATE_DEGREE_TO_AMPLIFY_B3=20/15_GT_17/15")
    print("FULL_SCALAR_ROW_CHARGE=36/15")
    print("ARITHMETIC_TANGENTIAL_ROY_FRAME=NOT_CONSTRUCTED")
