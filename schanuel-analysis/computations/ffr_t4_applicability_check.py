"""Check provenance anchors for the actual-T4 FFR applicability matrix.

This is a documentation/status regression check, not a mathematical proof.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "lower": ROOT / "T4-LOWER-ORDER-SPENCER-LIFT.md",
    "rees": ROOT / "T4-RELATION-REES-DEFECT.md",
    "master": ROOT / "T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md",
    "audit": ROOT / "T4-FFR-APPLICABILITY-AUDIT.md",
    "evaluation": ROOT / "T4-EVALUATED-ENDPOINT-DESCENT.md",
}

ANCHORS = {
    "lower": [
        "h_infty=h_0(1+delta h_0)^(-1)",
        "d h_infty+h_infty d=1-pi_infty",
        "Q_T=I_T P_T",
        "d_T h_T+h_T d_T",
        "F_mult^-",
        "F_mult^+",
        "F_jet^-",
        "F_jet^+",
        "twice with opposite",
        "constant certificate grade",
    ],
    "rees": [
        "finite graded free `S_p`-resolution",
        "beta_p+ell*(a-1)+1",
        "common bulk complex is integrally contractible",
        "prime-power exponent of a nonsplit",
    ],
    "master": [
        "A=[B;c]",
        "D_T4=g_a * b! * D_fixed * D_p^L_p",
        "the four truncation faces",
        "the supports of their forward differentials",
        "canonically the same original",
        "none of its denominators enters (2c)",
        "covol(Q)=Delta(A)/Delta(B)",
        "pullback Gram bounds remain open",
    ],
    "audit": [
        "FFR-1alt support-to-integral replacement",
        "FFR-4 evaluation augmentation",
        "Evaluated endpoint descent lemma",
        "Metrized endpoint identification lemma",
        "localized `h_infty` is not relabeled integral",
    ],
    "evaluation": [
        "p_Q subset ker(ev_z:Q tensor S_Z -> C)",
        "epsilon_0 d_1=0",
        "epsilon_0 epsilon_T=0",
        "epsilon_0 pi_infty=epsilon_0",
        "ker(Phi_T) subset ker(lambda_z)",
        "multiplier-weighted orbit jets",
        "B_eval(N) <= B_raw(N)+H_change(N)",
    ],
}


def main():
    texts = {name: path.read_text(encoding="utf-8") for name, path in FILES.items()}
    missing = [
        (name, anchor)
        for name, anchors in ANCHORS.items()
        for anchor in anchors
        if anchor not in texts[name]
    ]
    assert not missing, f"missing FFR provenance anchors: {missing}"

    print(
        {
            "documents_checked": len(FILES),
            "provenance_anchors_checked": sum(map(len, ANCHORS.values())),
            "status": {
                "FFR_1_integral_h": "open_not_required_for_finite_place",
                "FFR_1alt_integral_endpoint": "proved",
                "FFR_2_rectangle": "proved",
                "FFR_3_signed_four_faces": "proved",
                "FFR_4_constant_internal": "proved",
                "FFR_4_evaluation": "projector_and_raw_cost_proved_change_U_N_open",
                "FFR_5_relation_totalization": "proved_finite_place",
                "FFR_6_single_smith_charge": "proved",
                "FFR_7_intrinsic_identity": "proved",
                "FFR_7_same_object_metric": "open",
            },
            "prototype_used_as_supplier": False,
            "applicability_matrix_consistent": True,
        }
    )


if __name__ == "__main__":
    main()
