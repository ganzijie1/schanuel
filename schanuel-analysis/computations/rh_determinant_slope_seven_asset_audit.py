#!/usr/bin/env python3
"""Low-memory consistency audit for the determinant/slope methodology."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md"
SOURCES = (
    ROOT / "RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md",
    ROOT / "RH-III2-METHODOLOGY-STATUS.md",
    ROOT / "RH-III2-DEEP-SUPPLIER-AUDIT.md",
    ROOT / "RH-THETA-COVOLUME-METHODOLOGY-AUDIT.md",
)


def require(text: str, needles: tuple[str, ...], label: str) -> None:
    missing = [needle for needle in needles if needle not in text]
    if missing:
        raise SystemExit(f"{label}: missing {missing}")


def main() -> None:
    package = PACKAGE.read_text(encoding="utf-8")
    require(
        package,
        tuple(f"Asset {i}:" for i in range(1, 8)),
        "seven-assets",
    )
    require(
        package,
        (
            "one rational subspace",
            "one saturated",
            "c_K = log 2",
            "roughly `sqrt(X)`",
            "once-paid budget",
            "compiled dependency",
            "completion claim",
        ),
        "cross-layer-contract",
    )

    source_text = "\n".join(path.read_text(encoding="utf-8") for path in SOURCES)
    require(
        source_text,
        (
            "slope_bounds",
            "CovolumeBoundOfX",
            "Common determinant line",
            "chain-indexed determinant-line",
            "joint descent",
        ),
        "source-evidence",
    )
    print("assets=7/7")
    print("source_documents=4/4")
    print("tower_uniform_closure=False")
    print("compiled_axiom_closure=False")
    print("mathematical_completion_claim=NONE")
    print("DETERMINANT_SLOPE_SEVEN_ASSET_AUDIT=PASS")


if __name__ == "__main__":
    main()
