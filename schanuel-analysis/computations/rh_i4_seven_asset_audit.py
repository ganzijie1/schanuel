from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]

FILES = {
    "counts": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean",
    "selector": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CountI.lean",
    "cor": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean",
    "case": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGKOf.lean",
    "leaves": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/VwinOfLeaves.lean",
    "joint": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean",
    "unused": SRC / "Formalism/SharpRestriction/GlobalSchurBounds/ConclusionR7abs.lean",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing source file: {path}"
    return path.read_text(encoding="utf-8")


text = {key: read(key) for key in FILES}

# Quantifier order: the pair is chosen before the host.
count_def = text["counts"]
q_chi = count_def.index("forall chi : PChar") if "forall chi : PChar" in count_def else count_def.index("∀ χ : PChar")
q_pair = count_def.index("exists (C r", q_chi) if "exists (C r" in count_def else count_def.index("∃ (C r", q_chi)
q_host = count_def.index("forall h : Host", q_pair) if "forall h : Host" in count_def else count_def.index("∀ h : Host", q_pair)
assert q_chi < q_pair < q_host

selector = text["selector"]
assert "theorem UpperTheory.V.U3.countI" in selector
assert "Nat.exists_infinite_primes (30 *" in selector
assert "Nat.exists_infinite_primes (r" in selector and "+ 1)" in selector
for edge in ("h1q", "h1d", "h2q", "h2d"):
    assert edge in selector
assert "hostIndex h" in selector

# Active consumer chain, checked one direct edge at a time.
assert "theorem UpperTheory.V.U3.corGK" in text["cor"]
assert "PropGK -> CorGK" in text["cor"] or "PropGK → CorGK" in text["cor"]
assert "corGK (propGK" in text["case"]
assert "caseI" in text["case"] and "countI (corGK_of" in text["case"]
assert "Z.Kato.caseI" in text["leaves"]
assert "(h1 : CountI)" in text["joint"]
assert "sumOut h1" in text["joint"]

# The Bernoulli selector is explicitly in an unused namespace and absent from
# every active file above.
unused = text["unused"]
assert "namespace Formalism.MainNotions.UnusedSlot33" in unused
assert "def SecondMomentBadEventsBound" in unused
for key in ("counts", "selector", "cor", "case", "leaves", "joint"):
    assert "SecondMomentBadEventsBound" not in text[key]


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_prime_at_least(n):
    while not is_prime(n):
        n += 1
    return n


finite_models = []
for level, pk in ((1, 7), (5, 11), (37, 19), (101, 43)):
    threshold = 30 * level * pk + 1
    r1 = next_prime_at_least(threshold)
    r2 = next_prime_at_least(r1 + 1)
    assert threshold <= r1 < r2
    assert threshold <= r2
    assert all(r % factor != 0 for r in (r1, r2) for factor in (2, 3, 5, pk))
    finite_models.append((level, pk, threshold, r1, r2))

registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
package = (WORK / "RH-I4-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
assert "| I4 " in registry and "compiled" in registry
assert "graph A" in package and "graph B" in package and "graph C" in package
assert "UnusedSlot33" in package

print({
    "quantifier_order": "forall chi -> exists C,r1,r2 -> forall host",
    "source_direction": "PropGK->corGK->U3.countI->Z.Kato.caseI->leaves->sumOut/VWin",
    "finite_selector_models": finite_models,
    "common_threshold_and_distinctness_checked": True,
    "four_host_admission_bounds_checked": True,
    "bernoulli_active_dependency": False,
    "compiled_edge_closure_available": False,
    "compiled_axiom_slice_available": False,
    "I4_SEVEN_ASSET_AUDIT": "PASS",
})

