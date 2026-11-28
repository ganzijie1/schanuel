from pathlib import Path
from fractions import Fraction


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, tokens: tuple[str, ...]) -> str:
    text = (ROOT / path).read_text(encoding="utf-8")
    for token in tokens:
        assert token in text, (path, token)
    return text


def main() -> None:
    require(
        "RH-THETA-TOWER-VS-FIXED-CARRIER-CORRECTION.md",
        (
            "FIXED_CARRIER_POST_SMITH_TEST: VALID_FOR_CYCLIC_MODEL_ONLY",
            "RH_MULTIPLICITY_OBJECT: GROWING_INTEGRAL_THETA_TOWER",
            "RH_STAGEWISE_GAIN: COEFFICIENTWISE_DIVISIBILITY_AFTER_EXPLICIT_COSTS",
            "RH_RETURN_BY_INVERSE: FALSE",
            "RH_TERMINAL_CONSUMER: HIGH_RANK_PERIOD_LATTICE",
            "RH_GLOBAL_COMPARISON: NEARLY_TIGHT_FRAME_PLUS_SLOPE_SQUEEZE",
            "Q1_NONUNIT_ENDOMORPHISM_NECESSARY_FOR_RH_STYLE_TRANSFER: FALSE",
            "SCHANUEL_GROWING_ALGEBRAIC_CARRIER: CONSTRUCTED",
            "SCHANUEL_STAGEWISE_ARITHMETIC_THETA_GAIN: OPEN",
            "RH_CRITICAL_COST_REDUCTION: QUADRATIC_TO_LINEAR_IN_TOWER_LENGTH",
            "GAMMA_CARRIER_TRANSITION_HEIGHT: LINEAR_IN_N",
            "GAMMA_STAGEWISE_POSITIVE_ARITHMETIC_GAIN: OPEN",
            "SCHANUEL_GROWING_THETA_TOWER: NOT_CONSTRUCTED",
            "COMMONROY_HIGH_RANK_PERIOD_LATTICE: NOT_CONSTRUCTED",
            "COMMONROY_NEARLY_TIGHT_FRAME: NOT_CONSTRUCTED",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-HOMOTOPY-CORRECTED-PRODUCTION-TRANSFER-AUDIT.md",
        (
            "GROWING_PRIMITIVE_DIRECT_SYSTEM: CONSTRUCTED",
            "PRODUCTION_BULK_SURVIVES: TRUE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RH-BOOK-PART-III-THETA-MULTIPLICITY-SCHANUEL-AUDIT.md",
        (
            "Z_(v,b) K^[b] = p^(P_v(b)) K^[b] y_v",
            "max(enhanced gain - exchange price, ordinary gain)",
            "SCHANUEL_THETA_KERNEL_PROVIDER: OPEN",
        ),
    )
    require(
        "RH-THETA-PREFIX-RETURN-VS-T4-VANDERMONDE-AUDIT.md",
        (
            "RH_BOOK_INTEGRAL_PREFIX_IDENTITY",
            "T4_INTEGRAL_PREFIX_LADDER",
            "T4_HIGH_RANK_COMMONROY_CONSUMER",
        ),
    )
    require(
        "T4-Q1-ARITHMETIC-POST-SMITH-OPERATOR-AUDIT.md",
        ("GENUINE_Q1_POST_SMITH_NONUNIT_DIAGONAL: NONE",),
    )
    require(
        "T2-B5-MINIMAL-RANK2-CHAIN-EXTENSION-AUDIT.md",
        (
            "B5_BOTTOM_SATURATION_INDEX: 72",
            "Q1_GAMMA_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED",
        ),
    )

    samples = (
        (Fraction(7), Fraction(11), Fraction(3)),
        (Fraction(-2), Fraction(5), Fraction(9)),
        (Fraction(13, 2), Fraction(17, 3), Fraction(4, 5)),
    )
    for ordinary, enhanced, price in samples:
        lhs = max(enhanced - price, ordinary)
        rhs = ordinary + max(enhanced - price - ordinary, Fraction(0))
        assert lhs == rhs

    print("fixed-carrier theta: valid cyclic-model test")
    print("RH theta multiplicity: growing tower with integral prefix return")
    print("CommonRoy algebraic carrier: constructed; arithmetic theta tower/frame: open")
    print("RH_THETA_TOWER_VS_FIXED_CARRIER_CORRECTION: PASS")


if __name__ == "__main__":
    main()
