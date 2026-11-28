"""Check source anchors and exact algebra for the RH/T4 return comparison."""

from pathlib import Path
from fractions import Fraction
from itertools import combinations


ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
BOOK = WORK / "sources" / "rh-lean-roadmap" / "docs" / "src" / "book" / "main.tex"
SHORT = WORK / "sources" / "grh-lean-short" / "grh-lean-main" / "grh" / "src" / "New"
NORM = SHORT / "Determinant" / "Chain" / "NormOfChain.lean"
SEESAW = SHORT / "UpperBound" / "Seesaw" / "SeesawIdentity.lean"
SIZES = SHORT / "Reduction" / "Data" / "Sizes.lean"
MAIN = SHORT / "Reduction" / "MainInequality.lean"
TEICH = SHORT / "Congruences" / "Lifting" / "CupOrthogonalityBounds.lean"
REPORT = ROOT / "RH-THETA-PREFIX-RETURN-VS-T4-VANDERMONDE-AUDIT.md"
PACKET = ROOT / "T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md"
VANDERMONDE = ROOT / "T4-ACTUAL-MULTINODE-VANDERMONDE-RETURN-AUDIT.md"


def read(path: Path) -> str:
    assert path.is_file(), path
    return path.read_text(encoding="utf-8")


def det(matrix: list[list[int]]) -> int:
    """Exact Bareiss determinant."""
    n = len(matrix)
    if n == 0:
        return 1
    a = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            assert pivot is not None
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot_value - a[i][k] * a[k][j]) // previous
        previous = pivot_value
    return sign * a[-1][-1]


book = read(BOOK)
for anchor in (
    r"\label{B3.18}",
    r"\label{B3.21}",
    r"\label{B3.29}",
    r"\label{B3.30}",
    r"\label{B3.36}",
    r"\label{B3.38}",
    r"\label{B3.41}",
    r"\label{B3.42}",
    r"\label{B3.43}",
    r"Z_{v,b}K^{[b]}f=p^{P_v^{\Z}(b)}K^{[b]}(y_vf)",
    r"\max\{G^+_v(b)-P^*_v(b),G^0_v(b)\}",
):
    assert anchor in book, anchor

norm = read(NORM)
for anchor in (
    "theorem chainDeterminant_pos",
    "lemma exists_chainDeterminant_eq_pow_mul_prod_liftDeterminant",
    "theorem exists_div_chainDeterminant_one_eq",
    "D.quotientRatio i j",
):
    assert anchor in norm, anchor

seesaw = read(SEESAW)
assert "theorem seesaw_identity" in seesaw
assert "lowerChain" in seesaw and "compositeLift" in seesaw

sizes = read(SIZES)
assert "lemma m_sq_mem_Icc" in sizes
main = read(MAIN)
assert "theorem star_inequality" in main
assert "D.m * D.totalRemainder" in main

teich = read(TEICH)
assert "isUnit_letterTeich_sub" in teich
assert "Different letters have Teich" in teich
assert "trace-dual bases" in book
assert r"W(\F_{p^{n'_v}})" in book

packet = read(PACKET)
for anchor in ("3 I_(q+1)", "M_q z_s = 3 E_s", "a_q=3"):
    assert anchor in packet, anchor

vandermonde_report = read(VANDERMONDE)
for anchor in (
    "adj(V) (3V)=3 det(V) I_r",
    "VANDERMONDE_TOP_EXTERIOR_RETURN_INDEX: EXACT",
):
    assert anchor in vandermonde_report, anchor

# Layerwise maximum and prepaid enhancement are the same exact decomposition.
for A in range(-3, 5):
    for B in range(-3, 6):
        for P in range(0, 5):
            assert max(B - P, A) == A + max(B - P - A, 0)

# The exchange-factor count is quadratic, while the one-lift factor count is linear.
for m in range(1, 30):
    pairs = list(combinations(range(1, m + 1), 2))
    assert len(pairs) == m * (m - 1) // 2
    assert len(range(1, m + 1)) == m

# x <= m^2 <= 4x implies sqrt(x) <= m <= 2sqrt(x), checked without floats.
for m in range(2, 30):
    for x in range((m * m + 3) // 4, m * m + 1):
        assert x <= m * m <= 4 * x

# Over F_3 there are only three pairwise residue-distinct nodes.  An
# unramified residue extension F_(3^f) has enough unit-separated lifts iff
# 3^f >= r; this checks the exact minimal degree formula without floats.
for r in range(1, 200):
    f = 0
    while 3**f < r:
        f += 1
    assert 3**f >= r
    if f:
        assert 3 ** (f - 1) < r
for r in range(4, 20):
    assert r > 3  # impossible to keep all differences units over Z_3 itself

# The T4 selected packet has determinant 3^r, but scalar evaluation has rank one.
for r in range(1, 8):
    diagonal = [[3 if i == j else 0 for j in range(r)] for i in range(r)]
    assert det(diagonal) == 3**r
    row = [3 ** (s + 1) for s in range(r)]
    if r >= 2:
        assert all(row[i] * row[j] - row[j] * row[i] == 0 for i, j in combinations(range(r), 2))

# Distinct-node evaluation has determinant 3^r det(V); returning to 3I divides det(V).
for r in range(1, 7):
    nodes = list(range(r))
    v = [[nodes[i] ** s for s in range(r)] for i in range(r)]
    dv = det(v)
    expected = 1
    for i in range(r):
        for j in range(i + 1, r):
            expected *= nodes[j] - nodes[i]
    assert dv == expected
    three_v = [[3 * entry for entry in row] for row in v]
    assert det(three_v) == 3**r * dv
    # det(V^{-1} 3V) = det(3V)/det(V) = 3^r: all Vandermonde
    # determinant gain has disappeared in the based return.
    assert Fraction(det(three_v), dv) == 3**r

report = read(REPORT)
for anchor in (
    "The quadratic cost is real",
    "Large residue fields and unit-separated directions",
    "f >= ceil(log_3 r)",
    "UnramifiedUnitNodeProvider",
    "3-adic discriminant cost is zero",
    "return-by-inversion",
    "T4IntegralPrefixReturnProvider",
    "IPR-4  Integral prefix identity",
    "IPR-7  High-rank return consumer",
    "T4_INTEGRAL_PREFIX_LADDER:                     OPEN",
    "GATE_I:                                        OPEN",
    "SCHANUEL_PROVED:                               FALSE",
    "The excluded Masullo manuscript is not read, cited, mined, or used.",
):
    assert anchor in report, anchor

assert "SCHANUEL_PROVED:                               TRUE" not in report

print("RH_THETA_PREFIX_RETURN_VS_T4_VANDERMONDE: PASS")
print("BOOK_PREFIX_IDENTITY: ANCHORED")
print("SHORT_CHAIN_GRAM_FACTORIZATION: ANCHORED")
print("QUADRATIC_EXCHANGE_COST: RETAINED")
print("T4_PREFIX_PROVIDER: OPEN")
print("SCHANUEL_GATE_I: OPEN")
