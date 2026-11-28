from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "T4-PAIRED-DEFECT-CRC1-INTEGRATION-DRAFT.md"
SOURCE = ROOT / "T4-TRANSLATED-DEFECT-FOUR-FACE-AUDIT.md"
KERNEL_SOURCE = ROOT / "T4-PAIRED-DEFECT-ONCE-PAID-SMITH-THEOREM.md"
COORDINATE_SOURCE = ROOT / "T4-PAIRED-DEFECT-COORDINATE-ROW-LATTICE.md"
EXTENSION = ROOT / "T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md"


def require(text: str, anchors: list[str], label: str) -> None:
    missing = [anchor for anchor in anchors if anchor not in text]
    assert not missing, f"{label}: missing anchors {missing}"


draft = DRAFT.read_text(encoding="utf-8")
source = SOURCE.read_text(encoding="utf-8")
kernel_source = KERNEL_SOURCE.read_text(encoding="utf-8")
coordinate_source = COORDINATE_SOURCE.read_text(encoding="utf-8")
extension = EXTENSION.read_text(encoding="utf-8")

require(source, [
    "diag(1^q,2^q)",
    "L_q J_q=2I_(2q)",
    "fixed denominator `96`",
], "paired-defect source")

require(kernel_source, [
    "col_Z(K_q)=ker_Z(A_q)",
    "row_Z(D_pair(q)) = L_q",
    "coefficient-height contribution is `O(1)`",
], "actual-kernel paired-defect source")

require(coordinate_source, [
    "Q(z) J(z) = diag(2,1)",
    "row l1 <= 5998",
    "column l1 <= 3593",
], "coordinate generator source")

require(extension, [
    "D_N=[ P_N  C_N ; 0  R_N ]",
    "D_fin C_N=P_N X'_N+Y'_N R_N",
    "lambda_raw Y'_N+D_fin lambda_ext=0",
], "extension source")

require(draft, [
    "OWNER_PAIRED_TARGET_FACE=(object=J_q, cost=2)",
    "p_E,N R_N i_K,N = J_(q_N)",
    "J_q supplies no entries, vanishing, or height estimate for C_N",
    "global FINITE_OWNER DAG",
    "actual returned-face ADJACENT_BULK",
    "complete augmented H_change=o(N^u)",
    "CRC-1 / CommonRoy / Gate I / Schanuel",
], "integration draft")

assert "CRC-1 / CommonRoy / Gate I / Schanuel                 OPEN" in draft
assert "kernel readout `J_q` | literal missing-face repair `96S_f,q`" in draft

print("PASS: paired-defect CRC-1/CommonRoy integration boundaries are explicit")
