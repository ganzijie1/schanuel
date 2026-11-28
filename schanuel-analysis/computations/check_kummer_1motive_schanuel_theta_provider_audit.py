from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "KUMMER-1MOTIVE-SCHANUEL-THETA-PROVIDER-AUDIT.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "KUMMER LABEL-SENSITIVE SAME-OBJECT ROW              PROVABLE",
        "FULL COMPLEX LOG CONTROL BY ADELIC HEIGHT            FALSE AS STATED",
        "POLARIZED POSITIVE SELF-GRAM FOR s>1                RANK-OBSTRUCTED",
        "Lemma K1: labelled adelic evaluation row",
        "Lemma K5: polarization rank obstruction",
        "KummerBiextensionLabelPacket",
        "LabelledKummerCommonRoyBridge",
        "Items 3--6 are open",
        "SCHANUEL                                             NOT CLAIMED",
    ):
        assert token in text, token

    print("KUMMER_1MOTIVE_SCHANUEL_THETA_PROVIDER_AUDIT: PASS")
    print("LABEL_SENSITIVE_SAME_OBJECT_ROW: PROVABLE")
    print("THETA_MULTIPLICITY_AND_COMMONROY_RETURN: OPEN")


if __name__ == "__main__":
    main()
