#!/usr/bin/env python3
"""Low-memory audit for the RH iterated-theta transfer report.

This is not a proof of RH or Schanuel.  It checks source anchors and exact
finite-rank countermodels used to delimit what can be transferred.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path


def det2(a: tuple[tuple[int, int], tuple[int, int]]) -> int:
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def smith2(a: tuple[tuple[int, int], tuple[int, int]]) -> tuple[int, int]:
    d1 = math.gcd(*(abs(x) for row in a for x in row))
    d2 = abs(det2(a)) // d1 if d1 else 0
    return d1, d2


def read_has(path: Path, tokens: tuple[str, ...]) -> None:
    text = path.read_text(encoding="utf-8")
    missing = [token for token in tokens if token not in text]
    assert not missing, f"{path}: missing {missing}"


def locate_roots(here: Path, source_root: Path | None) -> tuple[Path, Path]:
    analysis = here.parents[1]
    workspace = analysis.parent
    short = source_root or (
        workspace / "sources" / "grh-lean-short" / "grh-lean-main" / "grh" / "src"
    )
    original = workspace / "anthropic-rh-grh" / "lean-source" / "src"
    return short.resolve(), original.resolve()


def check_source_anchors(short: Path, original: Path) -> None:
    short_specs = {
        "New/Reduction/ShortAndEnough.lean": (
            "def gainExponent", "def invGainFactor", "lemma log_invGainFactor_le"
        ),
        "New/UpperBound/Divisibility/LocalDivisibility.lean": (
            "theorem exists_colengthDvd_gaugeLe_compositeLift",
            "theorem exists_err_gaugeLe_compositeLift",
            "ColengthDvd",
        ),
        "New/Determinant/Chain/NormOfChain.lean": (
            "def liftDeterminant", "def chainDeterminant",
            "exists_chainDeterminant_eq_pow_mul_prod_liftDeterminant",
            "exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq",
        ),
        "New/UpperBound/Seesaw/SeesawIdentity.lean": (
            "theorem seesaw_identity", "lowerChain", "compositeLift"
        ),
        "New/OneLift/TestedForms.lean": ("New.Selmer.DenominatorLe",),
        "New/Determinant/Twist/FitTwists.lean": (
            "denominatorBudget", "def ClearsProjection", "structure IsDenominatorBound"
        ),
    }
    for rel, tokens in short_specs.items():
        read_has(short / rel, tokens)

    prefix = Path(
        "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts"
    )
    original_specs = {
        prefix / "ThirdPlaceSeries/ValuationMultiplicityOfConsecutiveRun.lean": (
            "valuation_multiplicity_run_estimate_alt",
        ),
        prefix / "ThirdPlaceSeries/ReferenceLiftInjective.lean": (
            "thetaT_mu0_injective_on_isot",
        ),
        prefix / "ThirdPlaceSeries/ThetaLiftOfReference.lean": (
            "exists_theta_at_of_third_layer",
        ),
        prefix / "LocalTypeDictionary/MultiplicityOneGivesLiftData.lean": (
            "lift_data_of_multiplicity_one", "LiftRows.UpInj"
        ),
    }
    for rel, tokens in original_specs.items():
        read_has(original / rel, tokens)


def check_exact_models() -> None:
    # Repeated divisibility on one scalar takes max, not sum.
    p, a, b = 3, 4, 7
    x = p ** max(a, b)
    assert x % (p**a) == 0 and x % (p**b) == 0
    assert x % (p ** (a + b)) != 0

    # Distinct quotient directions do accumulate in determinant valuation.
    independent = ((p**a, 0), (0, p**b))
    assert smith2(independent) == (p**a, p**b)
    assert abs(det2(independent)) == p ** (a + b)

    # Saturating the image changes the visible matrix to identity; the old
    # determinant must survive as a once-paid index or all gain is forgotten.
    saturated = ((1, 0), (0, 1))
    old_index = abs(det2(independent))
    assert smith2(saturated) == (1, 1)
    assert old_index == p ** (a + b)

    # An exact full-rank return may preserve a rank-two exterior determinant.
    stage1 = ((2, 0), (0, 1))
    stage2 = ((1, 0), (0, 3))
    composite_det = det2(stage1) * det2(stage2)
    return_map = ((3, 0), (0, 2))
    assert det2(return_map) * composite_det == 36

    # Any rank-one terminal map has determinant (hence wedge^2 action) zero.
    rank_one_return = ((1, 2), (2, 4))
    assert det2(rank_one_return) == 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--short-source-root", type=Path)
    args = parser.parse_args()
    short, original = locate_roots(Path(__file__).resolve(), args.short_source_root)
    check_source_anchors(short, original)
    check_exact_models()
    print("RH_SOURCE_ANCHORS: PASS")
    print("REPEATED_SCALAR_ADDITIVITY: FALSE")
    print("INDEPENDENT_SMITH_BLOCK_ADDITIVITY: PASS")
    print("SATURATION_REQUIRES_ONCE_PAID_INDEX: PASS")
    print("RANK_ONE_WEDGE2_RETURN: ZERO")
    print("SCHANUEL_POST_SMITH_NET_GAIN: NOT_SUPPLIED")
    print("SCHANUEL_INTEGRAL_PREFIX_RETURN: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
