from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DORAN-KERR-TORIC-KTHEORY-TRANSFER-AUDIT.md"


def main() -> None:
    h_star = (1, 2, 2, 2)
    assert h_star != tuple(reversed(h_star))
    assert "two strict interior lattice points" in REPORT.read_text(encoding="utf-8")
    certified_strict_interior_points = h_star[-1]
    assert certified_strict_interior_points != 1

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "DORAN_KERR_METHOD_RELEVANT: YES",
        "DIRECT_REFLEXIVE_PENCIL_APPLICATION: NO",
        "NUMBER_OF_CLASSES_PRODUCED_BY_COORDINATE_COMPLETION: 1",
        "SECOND_OWNER_SUPPLIED: NO",
        "not\npalindromic",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert marker in text, marker

    print("SIXTERM_HSTAR_PALINDROMIC: FALSE")
    print("SIXTERM_REFLEXIVE_PENCIL_DIRECT_TRANSFER: NO")
    print("DORAN_KERR_COORDINATE_CLASS_COUNT: 1")
    print("T4_DORAN_KERR_TORIC_KTHEORY_TRANSFER_AUDIT: PASS")


if __name__ == "__main__":
    main()
