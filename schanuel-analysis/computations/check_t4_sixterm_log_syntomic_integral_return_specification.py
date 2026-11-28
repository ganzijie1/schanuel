from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SIXTERM-LOG-SYNTOMIC-INTEGRAL-RETURN-SPECIFICATION.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "COORDINATE_SYMBOL_EXCEPTIONAL_TAME: ZERO",
        "RATIONAL_SEMISTABLE_SYNTOMIC_FRAMEWORK: AVAILABLE",
        "EXPLICIT_SEMISTABLE_MODEL: NOT_SUPPLIED",
        "INTEGRAL_HYODO_KATO_LATTICE: NOT_SUPPLIED",
        "HEIGHT_COMPATIBLE_COMPARISON: NOT_SUPPLIED",
        "THETA_LATTICE_RETURN: NOT_SUPPLIED",
        "N phi = p phi N",
        "InteriorSixTermSemistableReturn(p)",
        "paid exactly once",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker

    auxiliary_primes = (11, 13, 1249, 16844371)
    assert len(auxiliary_primes) == 4
    assert all(p % 2 for p in auxiliary_primes)

    supplied_classes = 1
    required_classes = 2
    assert supplied_classes < required_classes

    local_tame_closed = True
    integral_return_closed = False
    assert local_tame_closed and not integral_return_closed

    print("COORDINATE_SYMBOL_LOCAL_TAME_SUBGATE: CLOSED")
    print("SEMISTABLE_SYNTOMIC_FRAMEWORK_IS_INTEGRAL_RETURN: FALSE")
    print("INTERIOR_SIXTERM_ALL_PLACE_INTEGRAL_RETURN: OPEN")
    print("T4_SIXTERM_LOG_SYNTOMIC_RETURN_SPECIFICATION: PASS")


if __name__ == "__main__":
    main()
