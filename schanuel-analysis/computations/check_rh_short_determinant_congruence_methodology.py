from pathlib import Path


HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parent
DOC = ANALYSIS / "RH-SHORT-DETERMINANT-CONGRUENCE-METHODOLOGY.md"
SOURCE = ANALYSIS.parent / "sources" / "grh-lean-short" / "grh-lean-main" / "grh"
ROOTS = (
    "src/New/Determinant",
    "src/New/OneLift",
    "src/New/Congruences",
)


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    files = sorted(
        path.relative_to(SOURCE).as_posix()
        for root in ROOTS
        for path in (SOURCE / root).rglob("*.lean")
    )

    assert len(files) == 110, f"expected 110 source files, found {len(files)}"
    missing = [path for path in files if f"`{path}`" not in text]
    assert not missing, "coverage manifest is missing:\n" + "\n".join(missing)

    required_claims = (
        "singleLift_injective",
        "exists_adjoint_singleLift_comp_eq",
        "lowerChainAtLevel_injective",
        "exists_chainDeterminant_*",
        "heightLe_liftDeterminant_ratio",
        "denominatorLe_clearingBound",
        "exists_mFoldTwist_hasDivisibleSelmerLengthLe",
        "exists_isRegularFamily",
        "integral_forms_long",
        "mainAmount = m * k * directionAmount",
        "not a proof of Schanuel's conjecture",
    )
    absent = [claim for claim in required_claims if claim not in text]
    assert not absent, "required methodology claims missing: " + ", ".join(absent)

    source_anchors = {
        "src/New/Determinant/Norms/AdjointThetaLift.lean": (
            "theorem singleLift_injective",
            "theorem exists_adjoint_singleLift_comp_eq",
        ),
        "src/New/Determinant/Chain/ChainNorms.lean": (
            "theorem exists_isTriangle",
            "lemma lowerChainAtLevel_injective",
        ),
        "src/New/Determinant/Chain/NormOfChain.lean": (
            "theorem exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq",
        ),
        "src/New/OneLift/LiftVolumeHeight.lean": (
            "lemma heightLe_liftDeterminant_ratio",
        ),
        "src/New/Congruences/FirstOrder/DenominatorBound.lean": (
            "theorem denominatorLe_clearingBound",
        ),
        "src/New/Congruences/Selmer/TwistingTheorem.lean": (
            "theorem exists_mFoldTwist_hasDivisibleSelmerLengthLe",
        ),
        "src/New/Congruences/FitTwistsExist.lean": (
            "lemma New.exists_isRegularFamily",
        ),
        "src/New/Determinant/Twist/LongForms.lean": (
            "theorem integral_forms_long",
        ),
    }
    for relative, anchors in source_anchors.items():
        source_text = (SOURCE / relative).read_text(encoding="utf-8")
        missing_anchors = [anchor for anchor in anchors if anchor not in source_text]
        assert not missing_anchors, f"{relative} missing anchors: {missing_anchors}"

    counts = {
        root: sum(1 for path in files if path.startswith(root + "/"))
        for root in ROOTS
    }
    assert counts == {
        "src/New/Determinant": 33,
        "src/New/OneLift": 24,
        "src/New/Congruences": 53,
    }, counts

    line_counts = {
        root: sum(
            len(path.read_text(encoding="utf-8").splitlines())
            for path in (SOURCE / root).rglob("*.lean")
        )
        for root in ROOTS
    }
    assert line_counts == {
        "src/New/Determinant": 21707,
        "src/New/OneLift": 17323,
        "src/New/Congruences": 34811,
    }, line_counts

    print(
        f"PASS: {len(files)} files and {sum(line_counts.values())} lines covered; "
        f"counts={counts}"
    )


if __name__ == "__main__":
    main()
