"""Checks for the branch-aware mixed-Hodge bridge audit.

Only document anchors and elementary exponential-covering facts are checked.
No external theorem or transcendence claim is machine-verified here.
"""

from __future__ import annotations

import cmath
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "BRANCH-AWARE-MIXED-HODGE-SCHANUEL-BRIDGE-AUDIT.md"


def check_anchors(text: str) -> None:
    required = [
        "EXCLUDED_FALSE_PROOF",
        "T_Z(M) = Lie(G) x_G X",
        "branch-framed candidate category",
        "D_A: Lambda_Roy,N -> Lambda_Roy,N",
        "E_(p,N): Lambda_Roy,N",
        "C_N^cert = Phi_N^(-1)(Z*1)/ker(Phi_N)",
        "Phi_N = M_N(p_N) = [B_N(p_N); c_N(p_N)]",
        "C_N^cert = ker(B_N)/ker(Phi_N)",
        "lambda_N(q_N)=(epsilon_x o Phi_N)(q_N)=a_N",
        "E_(I,J)=c_N x_(I,J) != 0",
        "Global earliest missing field",
        "complete principal-Borel target is ruled out",
        "The replacement first arrow to the literal actual image is already proved",
        "Uniform hidden-lowering **vanishing**",
        "controlled actual-image multilevel lowering/source enlargement",
        "lowering-stable integral split-kernel interface (SKI)",
        "subcritical primitive return",
        "SKI/common-bulk + subcritical return",
        "it was not read, cited, or mined for methods",
        "j_N: C_N^cert -> H_N(M(P),s_t)",
        "BranchFramedReturnedCertificate lemma (open)",
        "this audit retracts the old full-Roy-lattice frame inequality",
        "Schanuel's conjecture is not proved",
        "https://www.numdam.org/item/10.1007/BF02685881.pdf",
        "https://arxiv.org/abs/1407.4082",
        "https://annals.math.princeton.edu/1971/93-2/p03",
        "https://arxiv.org/abs/2101.10938",
        "https://arxiv.org/abs/2006.12403",
    ]
    missing = [anchor for anchor in required if anchor not in text]
    assert not missing, f"missing audit anchors: {missing}"

    forbidden_typed_claims = [
        "L_rel,N = Z^r_N",
        "J_N: L_amb,N ->",
        "(Q_N^dp)^* J_N^*",
        "`J_N` is the first absent concrete field",
        "actual Roy-box exterior packing / source-to-principal-Borel chain map",
        "AFREC requires an actual Roy-box exterior packing",
    ]
    present = [claim for claim in forbidden_typed_claims if claim in text]
    assert not present, f"deprecated or false typed claims remain: {present}"


def check_covering_torsor() -> None:
    t = 0.37 - 0.91j
    lifts = [t + 2j * math.pi * k for k in range(-4, 5)]
    p = cmath.exp(t)
    assert all(abs(cmath.exp(lift) - p) < 1e-12 for lift in lifts)
    assert len({(round(v.real, 12), round(v.imag, 12)) for v in lifts}) == len(lifts)


def check_framing_changes_norm() -> None:
    # A Euclidean norm can distinguish framed lifts, but does not descend to P.
    t = 0.25 + 0.5j
    shifted = t + 2j * math.pi
    assert abs(cmath.exp(t) - cmath.exp(shifted)) < 1e-12
    assert not math.isclose(abs(t) ** 2, abs(shifted) ** 2)


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    check_anchors(text)
    check_covering_torsor()
    check_framing_changes_norm()
    print("PASS: anchors, lift torsor, and framing-sensitive norm")


if __name__ == "__main__":
    main()
