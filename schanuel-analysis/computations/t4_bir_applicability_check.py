from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "T4-BIR-APPLICABILITY-AUDIT.md").read_text(encoding="utf-8")

required = [
    "BIR_CONDITIONAL_THEOREM=PROVED",
    "BIR_PROTOTYPE_COVERAGE=PARTIAL",
    "BIR_ARBITRARY_FIXED_PRIME_APPLICABILITY=OPEN",
    "T4_ARBITRARY_FIXED_PRIME_FINITE_PLACE=OPEN",
    "d_N C_N=P_N X'_N+Y'_N R_N",
    "d_N | D_fin",
    "log cond(U_N)=O_p(A log(A+B+2))=o(N^u)",
]

missing = [token for token in required if token not in TEXT]
rows = [line for line in TEXT.splitlines() if line.startswith("| BIR-")]

assert not missing, f"missing audit tokens: {missing}"
assert len(rows) == 7, f"expected 7 BIR rows, found {len(rows)}"
assert sum("| OPEN |" in row for row in rows) == 4
assert sum("| PARTIAL |" in row for row in rows) == 3

print("T4/BIR applicability audit: PASS")
print("BIR rows: 7 (3 PARTIAL, 4 OPEN)")
print("arbitrary fixed-prime finite-place closure: OPEN")
