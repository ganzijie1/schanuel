from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "SCHANUEL-ONE-MOTIVE-THETA-BRIDGE-AUDIT.md"


def require(text: str, needle: str) -> None:
    if needle not in text:
        raise AssertionError(f"missing required bridge guard: {needle}")


def main() -> None:
    text = DOC.read_text(encoding="utf-8")

    required = [
        "M_t = [u: Z -> G_m^s]",
        "point-to-model mismatch",
        "OM-1 Exact period target",
        "OM-2 Arithmetic spread",
        "OM-3 Point-to-model transfer",
        "OM-4 Degenerating theta chain",
        "OM-5 Return and local-to-global comparison",
        "OM-6 Strict net inequality",
        "F1",
        "F7",
        "Schanuel has been obtained",
        "Huber--Wuestholz",
        "Ax's differential Schanuel",
        "finite-cokernel injection",
        "Riemann/Mumford theta section is not an",
        "automorphic theta lift",
        "SCHANUEL-OM4-DEGENERATING-THETA-CHAIN-AUDIT.md",
    ]
    for needle in required:
        require(text, needle)

    if text.count("OM-") < 12:
        raise AssertionError("bridge obligations are not both defined and audited")
    if "[Z^s -> G_m^s]" not in text or "different object" not in text:
        raise AssertionError("the one-motive typing correction is absent")
    if "product formula by itself cannot" not in text:
        raise AssertionError("product-formula non-circularity guard is absent")

    print("PASS: exact toric one-motive target, OM-1..OM-6 bridge, and F1..F7 guards verified")


if __name__ == "__main__":
    main()
