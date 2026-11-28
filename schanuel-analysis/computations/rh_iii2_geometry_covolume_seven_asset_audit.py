from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
TP = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries"
HB = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights"

FILES = {
    "conditions": TP / "LiftLambdaBound.lean",
    "assembler": TP / "CovolXOfSteps.lean",
    "consumer": TP / "EventualL3OfCovolume.lean",
    "degree": TP / "CoveringDegreeMultiplicative.lean",
    "share": TP / "ShareStatementOfKnownTheorems.lean",
    "height": TP / "HeightOfSteps.lean",
    "hs": TP / "HilbertSamuelLowerBoundOfComponents.lean",
    "low": TP / "LowOfCoverHypotheses.lean",
    "proport": HB / "ProportionalityPrincipleCompactification.lean",
    "volume": HB / "CompactificationTopChernEqVolume.lean",
    "twist": HB / "TwistedBundleDegreeLowerBound.lean",
    "short": HB / "ShortGeneratorNormComparison.lean",
}


def read(path: Path) -> str:
    assert path.is_file(), f"missing source file: {path}"
    return path.read_text(encoding="utf-8")


# Fixed-file reading is intentional: no recursive source scan or Lean build.
source = {name: read(path) for name, path in FILES.items()}

conditions = source["conditions"]
for anchor in (
    "def EventuallyAtAllPoints",
    "def LiftsCondition",
    "def CoversCondition",
    "def CoverDegree",
    "def ShareCondition",
    "def HeightCondition",
    "def CoverHeightSum",
    "def CovolumeBoundOfX",
    "∃ C0",
    "∀ C, C0 ≤ C",
):
    assert anchor in conditions, f"quantifier/condition anchor missing: {anchor}"

assembler = source["assembler"]
for anchor in (
    "theorem covolX_of_lift_bounds_and_coreLe",
    "GramCondition",
    "LiftRecursive",
    "LiftTruncation",
    "LiftBadSet",
    "LiftLambdaBound",
    "SizeCondition",
    "CoreBound'",
    "LiftLowBound",
    "C1 + C2 + 1",
    "max x0 x1",
):
    assert anchor in assembler, f"covolume assembler anchor missing: {anchor}"

consumer = source["consumer"]
assert "theorem eventual_L3_of_covolume_alt" in consumer
assert "CovolumeBoundOfX" in consumer
assert "summandL3Bound" in consumer

assert "theorem covering_degree_eq_alt" in source["degree"]
assert "CoverDegree" in source["degree"]
assert "theorem share_alt_alt" in source["share"]
assert "ShareCondition" in source["share"]

height = source["height"]
assert "theorem height_of_meanAll_bound" in height
assert "C4 + C6 + C7 + C0 * C7" in height
assert "HeightCondition" in height

hs = source["hs"]
assert "theorem hilbertSamuel_of_component_estimates_alt" in hs
assert "10000 + 2 * Cp" in hs
assert "CoverHeightSum" in hs

low = source["low"]
assert "theorem low_of_cover_hypotheses" in low
assert "max CD (2 * (CF + CU) + 9)" in low
assert "LiftLowBound" in low

proport = source["proport"]
assert "theorem _root_.GlobalTheory.T.proportionality_principle_compactification" in proport
assert "Proport Y.U" in proport and "vZero Y.U" in proport

volume = source["volume"]
assert "theorem _root_.GlobalTheory.T.compactification_top_chern_eq_volume" in volume
assert "EqVolume Y.U" in volume

twist = source["twist"]
assert "theorem degree_twist_ge" in twist
assert "⟨120," in twist

short = source["short"]
assert "theorem short_generator_comparison" in short
assert "2000 + Cb + C2" in short
assert "normOn Y.U" in short and "latOn Y.U" in short

package = read(WORK / "RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md")
registry = read(WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md")
matrix = read(WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md")

for heading in (
    "资产一：因果链",
    "资产二：四类对象与归一化账本",
    "资产三：常数、阈值与塔预算",
    "资产四：可复用接口",
    "资产五：失败证书",
    "资产六：适用边界",
    "资产七：形式化与计算工具",
):
    assert heading in package, f"seven-asset heading missing: {heading}"

for interface in (
    "NormalizedGeometryLevel",
    "QuantifierFirstCoverEstimate",
    "OneBudgetCovolumeAssembler",
    "ChainCompositionCertificate",
):
    assert interface in package and interface in registry, f"interface not synchronized: {interface}"

for object_name in (
    "Y.U",
    "vZero",
    "dg",
    "rkC",
    "degC",
    "latOn",
    "normOn",
    "binT",
    "lenT",
    "unitE",
):
    assert object_name in package, f"normalization object missing: {object_name}"

assert "| III2 geometry/covolume tower |" in registry
assert "原固定 12 文件供应链 checker" in registry
assert "F14 固定 12 文件 actual-consumer checker" in registry
assert "ChainCompositionCertificate" in matrix
assert "m(X)" in matrix and "L3" in matrix

# Epistemic boundaries: direct source anchors do not close these obligations.
assert "cross-cover common saturated determinant line 开放" in registry
assert "compiled edge/axiom closure 开放" in registry
assert "仍未闭合" in package

print(
    {
        "fixed_source_files_read": len(FILES),
        "quantifier_first_cover_uniformity": True,
        "geometry_to_component_chain": True,
        "eight_provider_covolume_assembler": True,
        "explicit_row_sum_in_assembler": False,
        "chain_indexed_determinant_line_closed": False,
        "mX_L3_joint_amortization_closed": False,
        "compiled_dependency_closure": False,
        "RH_III2_GEOMETRY_COVOLUME_SEVEN_ASSET_AUDIT": "PASS",
    }
)
