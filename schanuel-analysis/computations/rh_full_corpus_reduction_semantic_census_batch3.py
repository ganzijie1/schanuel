from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh")
MANIFEST = WORK / "RH-SHORT-MODULE-MANIFEST.json"
DOC = WORK / "RH-FULL-CORPUS-REDUCTION-SEMANTIC-CENSUS-BATCH3.md"

FILES = {
    "fields": "src/New/Reduction/Data/FieldsAndPlaces.lean",
    "sizes": "src/New/Reduction/Data/Sizes.lean",
    "short": "src/New/Reduction/ShortAndEnough.lean",
    "prime_sums": "src/New/Reduction/PrimeSums.lean",
    "prime_error": "src/New/Reduction/Zeros/PrimeError.lean",
    "pnt": "src/New/Reduction/Zeros/PrimeNumberTheorem.lean",
    "twisted": "src/New/Reduction/Lattices/TwistedLattice.lean",
    "colength": "src/New/Reduction/Lattices/Colength.lean",
    "heights": "src/New/Reduction/Lattices/Heights.lean",
    "target": "src/New/Reduction/IntegralTargetForms.lean",
}


def read(relative: str) -> str:
    path = REPO / relative
    assert path.is_file(), path
    return path.read_text(encoding="utf-8")


assert REPO.is_dir() and MANIFEST.is_file() and DOC.is_file()
header = MANIFEST.read_text(encoding="utf-8")[:1000]
assert '"module_count": 803' in header
assert '"main_closure_count": 803' in header
assert '"line_count": 477124' in header

source = {key: read(path) for key, path in FILES.items()}
assert len(source) == 10
assert sum(text.count("\n") + (not text.endswith("\n")) for text in source.values()) == 3341

# Finite-sum / analytic-transform dual semantics for the same remainder object.
for anchor in (
    "def lambdaKResidueClass",
    "def logDerivMean",
    "def primeRemainder",
    "lemma isPolar_primeRemainder",
):
    assert anchor in source["prime_error"], anchor
for anchor in (
    "noncomputable def countError",
    "theorem eventually_abs_primeRemainder_le",
    "theorem tendsto_primeRemainder",
    "eventually_abs_le_inv_pow_of_transform",
):
    assert anchor in source["pnt"], anchor
for anchor in (
    "def mainAmount",
    "def totalRemainder",
    "lemma totalRemainder_eq",
):
    assert anchor in source["prime_sums"], anchor

# Local defects, a common rational compensator, and its two kinds of norm control.
for anchor in (
    "def divisibilityError",
    "lemma sum_divisibilityError_mul_log_le",
    "lemma exists_colengthDvd_gaugeLe_divisibilityError",
    "def gainExponent",
    "def invGainFactor",
    "lemma log_invGainFactor_le",
    "lemma norm_invGainFactor",
    "def normalizedPoincare",
    "theorem span_short_integralRamified_eq_top",
    "theorem indexLe_normalizedPoincare",
    "theorem enough_forms",
):
    assert anchor in source["short"], anchor

# The three non-interchangeable lattice interfaces and their merger.
for anchor in (
    "def HeightLe",
    "lemma log_product_formula",
    "lemma of_mul_le",
):
    assert anchor in source["heights"], anchor
for anchor in (
    "def ColengthDvd",
    "def IsOntoUpToColength",
    "lemma ColengthDvd.relLength_le",
):
    assert anchor in source["colength"], anchor
for anchor in (
    "structure TwistedLattice",
    "def integralVectors",
    "def IndexLe",
    "lemma indexLe_of_colengthDvd",
    "def CovolumeLe",
    "lemma heightLe_pow_mul_det_gram",
    "theorem covolume_add_index_nonneg",
):
    assert anchor in source["twisted"], anchor
for anchor in (
    "def targetLattice",
    "lemma mem_integralVectors_targetLattice",
    "lemma normSqAt_targetLattice",
    "lemma volume_targetLattice",
    "lemma injective_lift_targetLattice",
):
    assert anchor in source["target"], anchor

# Check actual downstream consumers, not imports or comments alone.
one_sided = read("src/New/Reduction/OneSidedBound.lean")
main_ineq = read("src/New/Reduction/MainInequality.lean")
long_forms = read("src/New/Determinant/Twist/LongForms.lean")
assert "rw [D.totalRemainder_eq]" in one_sided
assert one_sided.count("eventually_abs_primeRemainder_le") >= 2
assert "D.enough_forms" in main_ineq
assert "D.span_short_integralRamified_eq_top" in main_ineq
assert "D.indexLe_normalizedPoincare t hy_int" in main_ineq
assert "integral_forms_long h_indep h_many h_index h_cov" in main_ineq
assert "TwistedLattice.covolume_add_index_nonneg" in long_forms
assert "simp only [volume_targetLattice]" in long_forms

doc = DOC.read_text(encoding="utf-8")
for anchor in (
    "23/803",
    "7225/477124",
    "full_census=false",
    "mathematical_completion_claim=NONE",
    "双语义误差对象",
    "局部亏损汇总约束",
    "IndexLe + CovolumeLe + HeightLe",
    "780/803",
    "469899",
):
    assert anchor in doc, anchor

print({
    "authoritative_modules": 803,
    "authoritative_lines": 477124,
    "batch_modules": 10,
    "batch_lines": 3341,
    "cumulative_audited_modules": 23,
    "cumulative_audited_lines": 7225,
    "methods": [
        "dual-semantics-remainder",
        "local-defect-log-budget",
        "index-covolume-height-merger",
    ],
    "full_census": False,
    "mathematical_completion_claim": "NONE",
    "RH_FULL_CORPUS_REDUCTION_SEMANTIC_CENSUS_BATCH3": "PASS",
})
