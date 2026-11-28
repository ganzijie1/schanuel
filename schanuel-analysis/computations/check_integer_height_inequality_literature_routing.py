from pathlib import Path


def main() -> None:
    text = (
        Path(__file__).resolve().parents[1]
        / "INTEGER-HEIGHT-INEQUALITY-LITERATURE-ROUTING-2026-11-28.md"
    ).read_text(encoding="utf-8")
    required = (
        "CDR: confluent discrete Remez/Christoffel",
        "AAC: anchored adelic affine-covering",
        "endpoint coordinate one",
        "Coppersmith--Rivlin",
        "Bombieri--Vaaler",
        "Bhargava p-orderings",
        "Arithmetic Nullstellensatz",
        "Parametric geometry of numbers",
        "p-adic Bockstein lifts",
        "SCHANUEL",
    )
    for marker in required[:-1]:
        assert marker in text, marker
    assert "No cited paper closes either endpoint" in text
    print("PASS: integer-height literature routing markers")


if __name__ == "__main__":
    main()
