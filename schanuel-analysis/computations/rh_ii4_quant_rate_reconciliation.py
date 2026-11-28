from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "RH-II4-QUANT-RATE-PROVIDER-RECONCILIATION.md").read_text(
    encoding="utf-8"
)

required = [
    "II4_PROVIDER_GRAPH=PROVED",
    "II4_LOOP_FAMILY_RATE=OPEN",
    "II4_BESSEL_SHELL_BODY=PROVED_WITH_OPEN_INPUTS",
    "II4_LOCAL_DENSITY_CORE=SOURCE_EXACT",
    "II4_REAL_COVOLUME_CORE=SOURCE_EXACT",
    "II4_ACTIVE_FAMILY_BINDING=OPEN",
    "II4_COMPILED_CLOSURE=OPEN",
    "2/q^(M-1)",
    "absNorm(v)^-2",
]

missing = [token for token in required if token not in TEXT]
rows = [line for line in TEXT.splitlines() if line.startswith("| ")]
provider_rows = [line for line in rows if "Active consumer" not in line and "---" not in line]

assert not missing, f"missing II4 reconciliation anchors: {missing}"
assert len(provider_rows) == 6, f"expected 6 provider rows, got {len(provider_rows)}"

print("RH II4 QUANT-RATE reconciliation: PASS")
print("providers=6")
print("whole_II4_completion=False")
