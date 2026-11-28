from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "SCHANUEL-OM4-JACOBI-AUTOMORPHIC-STAGE-AUDIT.md"
UPSTREAM = [
    ROOT / "SCHANUEL-ONE-MOTIVE-THETA-BRIDGE-AUDIT.md",
    ROOT / "SCHANUEL-MULTILEVEL-THETA-MULTIPLICITY-AMPLIFIER.md",
    ROOT / "SCHANUEL-OM4-DEGENERATING-THETA-CHAIN-AUDIT.md",
]


def require(text: str, needle: str) -> None:
    assert needle in text, f"missing required audit anchor: {needle!r}"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    assert len(text.splitlines()) >= 250, "report is unexpectedly short"

    for needle in (
        "YES (ambient stage)",
        "NO (repaired OM-4 stage from the present data)",
        "Riemann/Mumford theta",
        "Jacobi theta",
        "global automorphic theta lift",
        "Fourier-Jacobi coefficient",
        "O(V_B)\\times\\operatorname{Mp}_2",
        "\\mathcal L_{B,\\phi}:\\mathcal A(O(V_B))",
        "Finite-place blindness lemma",
        "TMA-3 fails",
        "TMA-5 fails",
        "\\(c\\)-sensitive arithmetic realization",
        "not a proof of Schanuel's conjecture",
        "missing arrow",
        "Any proposed OM-4 stage whose finite automorphic datum factors through",
    ):
        require(text, needle)

    # The conclusion must preserve the distinction between the ambient lift and
    # the still-open label-sensitive arithmetic bridge.
    require(text, "Ambient genuine theta-lift stage:** `CONSTRUCTED`")
    require(text, "Preservation of the first-column labels in finite automorphic data:** `OPEN`")
    require(text, "Positive finite-divisor jet gain:** `OPEN`")
    require(text, "Repaired OM-4 stage satisfying TMA-3 and TMA-5:** **not constructed**")

    # Primary-source anchors: the report must not rest on theta name matching.
    for url in (
        "arxiv.org/abs/alg-geom/9608014",
        "arxiv.org/abs/0709.0071",
        "math.toronto.edu/~skudla/castle.pdf",
        "arxiv.org/abs/1207.4709",
        "arxiv.org/abs/1409.6824",
        "arxiv.org/abs/2101.04024",
    ):
        require(text, url)

    for path in UPSTREAM:
        assert path.exists(), f"missing upstream audit: {path.name}"

    bridge = UPSTREAM[0].read_text(encoding="utf-8")
    amplifier = UPSTREAM[1].read_text(encoding="utf-8")
    previous = UPSTREAM[2].read_text(encoding="utf-8")
    require(bridge, "OM-4")
    require(amplifier, "TMA-3")
    require(amplifier, "TMA-5")
    require(previous, "first column")

    forbidden_claims = (
        "Schanuel's conjecture is proved",
        "proves Schanuel's conjecture",
        "OM-4 is complete",
        "TMA-5 is proved",
    )
    for claim in forbidden_claims:
        assert claim not in text, f"forbidden overclaim: {claim!r}"

    print("OM-4 Jacobi/automorphic stage audit: PASS")


if __name__ == "__main__":
    main()
