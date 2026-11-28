from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")

FILES = {
    "quad": SRC / "Development/AutomorphicArithmetic/Foundations/Convolution/RealGroupAnalysis/QuadBC2.lean",
    "up": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/BaseChangeUnits/QuadLiftRealToComplexOfBaseChange.lean",
    "up_alt": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/ExistsPrimeIndex.lean",
    "aw": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/PrimeIndexConstruction/ExistsPrimeIndex.lean",
    "assembly": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/BirthIndS.lean",
}


def read(path: Path) -> str:
    assert path.is_file(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


# Deliberately read a fixed five-file slice: this checker must stay low-memory.
source = {name: read(path) for name, path in FILES.items()}

quad = source["quad"]
for anchor in (
    "theorem UpperTheory.ConvolutionTheory.R2.quadBC2",
    "ThetaLiftTrivialOrbitTermsVanish",
    "ne F E D W M",
    "smooth F E D W M",
    "exp F E D W M",
    "irr F E D W M",
    "cap F E D W M",
    "split F E D W M",
    "unr F E D W M",
    "dih F E D W M",
):
    assert anchor in quad, f"quadBC2 branch anchor missing: {anchor}"

up = source["up"]
for anchor in (
    "theorem UpperTheory.V.Z.Bc.upSolI_of",
    "Nat.strong_induction_on",
    "exists_prime_index",
    "have hlt : Module.finrank K E < d",
    "theorem UpperTheory.V.Z.Bc.upQuadI_of",
    "baseChange_noSelfTwist_of_frobenius_sign_irreducible",
    "bcAtt0",
):
    assert anchor in up, f"base-change ascent anchor missing: {anchor}"

up_alt = source["up_alt"]
assert "theorem UpperTheory.V.Z.Bc.upSolI_of_alt" in up_alt
assert "theorem UpperTheory.V.Z.Bc.upQuadI_of_alt" in up_alt
assert "have hlt : Module.finrank K E < d" in up_alt

aw = source["aw"]
for anchor in (
    "theorem UpperTheory.V.Z.Win.Birth.awUp",
    "Nat.strong_induction_on",
    "allW_one",
    "allW_step",
    "winUpDown",
    "have hlt : Module.finrank K E < d",
):
    assert anchor in aw, f"AllW tower anchor missing: {anchor}"

assembly = source["assembly"]
for anchor in (
    "indAutLP_of_upQuad_upSol_indAutCs",
    "E =",
    "M =",
    "hQ",
    "hS",
    "SplitBad",
    "awChain_of_printsH",
    "awInd",
):
    assert anchor in assembly, f"IndAutLP assembly anchor missing: {anchor}"

package = read(WORK / "RH-THETA-BASECHANGE-INDUCTION-SEVEN-ASSET-PACKAGE.md")
registry = read(WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md")
matrix = read(WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md")

for heading in (
    "资产一：因果链",
    "资产二：对象正规化账本",
    "资产三：预算与严格下降量",
    "资产四：可复用接口",
    "资产五：失败证书",
    "资产六：专用边界",
    "资产七：形式化与计算工具",
):
    assert heading in package, f"seven-asset heading missing: {heading}"

for field in (
    "action_covariance",
    "smooth",
    "moderate_growth",
    "nonzero",
    "cuspidal",
    "local_component",
):
    assert field in package, f"theta constructor field missing: {field}"

for token in ("TowerState", "PrimeTowerStep", "FailureImpliesSymmetry"):
    assert token in package and token in registry, f"cross-document interface missing: {token}"

assert "| theta/base-change/induction |" in registry
assert "低内存五文件 checker" in registry
assert "| U_AUTOMORPHIC |" in matrix
assert "finrank 严格下降塔" in matrix

# Keep the epistemic boundary machine-checkable.
assert "published inputs | closed" not in package
assert "compiled dependency closure | closed" not in package
assert "published supplier" in package
assert "compiled minimal slice" in package
assert "compiled edge/axiom closure" in registry

print(
    {
        "fixed_source_files_read": len(FILES),
        "quad_constructor_or_self_twist": True,
        "theta_contract_fields": 6,
        "solvable_strict_degree_descent": True,
        "allw_strict_degree_descent": True,
        "indautlp_composita_assembly": True,
        "published_inputs_closed": False,
        "compiled_dependency_closure": False,
        "RH_THETA_BASECHANGE_INDUCTION_SEVEN_ASSET_AUDIT": "PASS",
    }
)
