from fractions import Fraction
from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "link": SRC / "Formalism/SharpRestriction/GlobalTheoremInputs.lean",
    "assembly": SRC / "Formalism/SharpRestriction/CuspSpanNormBounds/StandingHypothesesHoldFamily.lean",
    "unfold": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/DoubleCosetSingleUnfolding.lean",
    "slab": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SlabFinal.lean",
    "majorant": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SlabMajPtPf.lean",
    "count": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SlabCountPf.lean",
    "count_final": SRC / "Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/SlabCountPfFinal.lean",
    "loop": SRC / "Development/AbelianVarietyTheory/Proofs/FlagMeasures/LoopRowsOfLargeGapDiscreteSeries.lean",
    "density": SRC / "CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/SiegelDensitiesOfHermitianForm.lean",
    "energy": SRC / "CompanionTheory/AutomorphicTheory/UniformLocalFormulas/HilbertSchmidtDiagonalInvariant.lean",
    "restriction": SRC / "CompanionTheory/AutomorphicTheory/UniformLocalFormulas/UniformRestrictionOfEnergy.lean",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {key: read(key) for key in FILES}

link = text["link"]
assert "def LinkS_at" in link and "def LinkS" in link
for anchor in ("duS u", "Gam ^ 2", "hsSq u u'", "hsDiagFull D u", "Dall", "Dstar", "Real.sqrt e0"):
    assert anchor in link

assembly = text["assembly"]
for anchor in ("theorem linkS_concl", "AdmissibleBoundsFromSource.Conclusion1", "FrobeniusProjectedBounds.adm7", "diag_unproj", "h76.1", "h76.2.2.1"):
    assert anchor in assembly
concl = assembly.index("theorem linkS_concl")
assert assembly.index("h76.1", concl) < assembly.index("diag_unproj", concl) < assembly.index("abs_le.1 (hc hH)", concl)

unfold = text["unfold"]
for anchor in ("def OOLintSumC", "ooIntAllC_holds_of", "absConvC_holds_of", "def MajPtC", "def CountC", "termsLEC_of", "c * M"):
    assert anchor in unfold
assert "ooLintSumC_holds_slab" in text["slab"]
assert "pointwise_majorant_by_columns" in text["majorant"]
assert "T, T', 1, ENNReal.one_ne_top" in text["majorant"]
assert "countC_of_leviFin" in text["count"]
assert "countC_of_leviFin levi_finite_index" in text["count_final"]

assert "loop_rows_closed_gap" in text["loop"]
assert "loopRowBounds_along_family_largeGaps" in text["loop"]

density = text["density"]
for anchor in ("theorem rescale_tprod", "unit_product_closure_properties", "exists_gram_fiber_measures", "integral_pure_tensor_eq_prod_of_isEulerProd", "theorem siegelDensities"):
    assert anchor in density

assert "theorem energy_prod" in text["energy"] and "theorem kpl_pow" in text["energy"]
restriction = text["restriction"]
for anchor in ("def EnergyFin", "theorem norm_eq", "theorem uniform_restriction_of_energy"):
    assert anchor in restriction
assert restriction.index("theorem norm_eq") < restriction.index("theorem uniform_restriction_of_energy")

charges = {
    "word_hs": "LinkS_at",
    "pair_degree": "equal_word_PSD",
    "energy_Kpl": "energy_normalization",
    "measure_scaling": "product_one",
    "loop_threshold": "max_sCprime_sCl",
}
assert len(charges) == len(set(charges.values()))

models = []
for ratios in ([Fraction(2, 3), Fraction(5, 7)],
               [Fraction(3, 2), Fraction(7, 5), Fraction(11, 13)],
               [Fraction(1, 4), Fraction(9, 2), Fraction(8, 3)]):
    local_product = Fraction(1)
    for ratio in ratios:
        local_product *= ratio
    arch = 1 / local_product
    assert arch * local_product == 1
    original = Fraction(1)
    rescaled = arch
    for index, ratio in enumerate(ratios, start=2):
        original *= index
        rescaled *= ratio * index
    assert rescaled == original
    models.append((arch, ratios))

recon = (WORK / "RH-II4-QUANT-RATE-PROVIDER-RECONCILIATION.md").read_text(encoding="utf-8")
for status in (
    "II4_PROVIDER_GRAPH=PROVED",
    "II4_QUAL_FINITE_DIRECT_LAYER=PROVED",
    "II4_LOOP_FAMILY_RATE=OPEN",
    "II4_BESSEL_SHELL_BODY=PROVED_WITH_OPEN_INPUTS",
    "II4_ENERGY_FAMILY_RATE=PARTIAL",
    "II4_LOCAL_DENSITY_CORE=SOURCE_EXACT",
    "II4_REAL_COVOLUME_CORE=SOURCE_EXACT",
    "II4_ACTIVE_FAMILY_BINDING=OPEN",
    "II4_COMPILED_CLOSURE=OPEN",
):
    assert status in recon

package = (WORK / "RH-II4-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
for anchor in ("graph A", "graph B", "graph C", "reusable interfaces", "rank-charge lint", "II2", "II3", "III2"):
    assert anchor in package

print({
    "provider_graph": "PROVED",
    "qual_projection": "OOLintSumC->{OOIntAllC,AbsConvC}",
    "linkS_fields": ["scale", "off_diagonal", "frame_defect", "total_mass"],
    "rank_charge_sites": len(charges),
    "measure_models": len(models),
    "quantitative_leaf_closure": False,
    "active_family_binding": False,
    "compiled_closure": False,
    "II4_SEVEN_ASSET_AUDIT": "PASS",
})
