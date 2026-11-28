"""Structural audit of the specialized RH-to-Schanuel migration ledger."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-TO-SCHANUEL-SPECIALIZED-METHODOLOGY-MIGRATION-LEDGER.md"
DATA = ROOT / "computations" / "rh_schanuel_specialized_migration_ledger.json"


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "RH_SCHANUEL_SPECIALIZED_METHODOLOGY_MIGRATION_LEDGER"
    assert data["status_vocabulary"] == [
        "VERIFIED", "ADAPT_REQUIRED", "NOT_TRANSFERABLE"
    ]

    required_categories = {
        "LOCAL_GLOBAL",
        "COMPLETION_SATURATION",
        "HASSE_JETS",
        "SAME_OBJECT",
        "WEIGHTED_GRAM",
        "CERTIFICATE_AUDIT",
    }
    assert set(data["categories"]) == required_categories

    entries = [
        entry
        for category in data["categories"].values()
        for entry in category
    ]
    ids = [entry["id"] for entry in entries]
    assert len(ids) == len(set(ids)) == 20
    assert Counter(entry["status"] for entry in entries) == Counter({
        "VERIFIED": 8,
        "ADAPT_REQUIRED": 7,
        "NOT_TRANSFERABLE": 5,
    })
    assert data["counts"] == {
        "VERIFIED": 8,
        "ADAPT_REQUIRED": 7,
        "NOT_TRANSFERABLE": 5,
        "TOTAL": 20,
    }

    # A seven-layer case study records how an independent Schanuel-side
    # advance passes through the RH methodology.  It is deliberately outside
    # the 20-entry transfer classification and may not change gate statuses.
    lci = data["generic_lci_seven_layer_case"]
    assert lci["case_id"] == "GENERIC_LCI_CONORMAL_HASSE"
    assert lci["counted_as_new_migration_entry"] is False
    assert set(lci["layers"]) == {
        "INPUT_SEMANTICS",
        "OBJECT",
        "LOCAL_MECHANISM",
        "LOCAL_GLOBAL_JOIN",
        "QUANTITATIVE_LEDGER",
        "ACTIVE_CONSUMER",
        "FAILURE_FEEDBACK",
    }
    assert lci["layers"]["LOCAL_MECHANISM"]["result"] == "LOCAL_SUCCESS"
    assert lci["layers"]["OBJECT"]["result"] == "OBJECT_DRIFT_EXPOSED"
    assert lci["layers"]["LOCAL_GLOBAL_JOIN"]["result"] == "MISSING_TYPED_COMPILER"
    assert lci["layers"]["ACTIVE_CONSUMER"]["result"] == "ABSENT"
    assert "s-primary torsion" in lci["layers"]["FAILURE_FEEDBACK"]["failure"]
    assert "forward-closed Roy windows" in lci["layers"]["FAILURE_FEEDBACK"]["failure"]
    assert lci["layers"]["FAILURE_FEEDBACK"]["result"] == (
        "ROUTE_B_LOCAL_REPAIR_PROVED_ATTACHMENT_OPEN"
    )
    assert lci["layers"]["FAILURE_FEEDBACK"]["next_minimal_theorem"] == (
        "Production-labelled global-resolution attachment"
    )
    assert "s_power" in lci["layers"]["QUANTITATIVE_LEDGER"]["unowned"]
    window_failure = lci["layers"]["QUANTITATIVE_LEDGER"]["window_failure"]
    assert "s^(-(kappa+h))" in window_failure
    assert "O(h*deg(s))" in window_failure
    assert "32/25 > 6/5" in window_failure
    route_b = lci["route_b_repair_feedback"]
    assert set(route_b) == {
        "route_id",
        "INPUT_SEMANTICS",
        "OBJECT",
        "LOCAL_MECHANISM",
        "LOCAL_GLOBAL_JOIN",
        "QUANTITATIVE_LEDGER",
        "ACTIVE_CONSUMER",
        "FAILURE_FEEDBACK",
    }
    assert route_b["route_id"] == "GLOBAL_SATURATED_RESOLUTION"
    assert route_b["LOCAL_MECHANISM"]["result"] == "NO_S_POWER_HALO"
    assert route_b["OBJECT"]["result"] == "CHOSEN_CLEARED_LATTICE_DRIFT"
    assert route_b["LOCAL_GLOBAL_JOIN"]["result"] == (
        "FUNCTORIAL_PRODUCTION_ATTACHMENT_SUCCESS_FINAL_ENDPOINT_OPEN"
    )
    assert route_b["QUANTITATIVE_LEDGER"]["result"] == (
        "D_POWER_ISOGENY_ON_CHOSEN_LATTICE"
    )
    assert "L(T)=O_p(T)" in route_b["QUANTITATIVE_LEDGER"]["clearing"]
    assert "not an integral splitting" in route_b["QUANTITATIVE_LEDGER"]["boundary"]
    assert route_b["ACTIVE_CONSUMER"]["result"] == (
        "TYPED_RELATION_AUGMENTATION_ONLY"
    )
    assert route_b["FAILURE_FEEDBACK"]["next_minimal_theorem"] == (
        "surviving-homology-separated evaluation-compatible augmented nullhomotopy"
    )
    attachment = lci["attachment_nullhomotopy_feedback"]
    assert set(attachment) == {
        "INPUT_SEMANTICS",
        "OBJECT",
        "LOCAL_MECHANISM",
        "LOCAL_GLOBAL_JOIN",
        "QUANTITATIVE_LEDGER",
        "ACTIVE_CONSUMER",
        "FAILURE_FEEDBACK",
        "actual_coupling_interface_failure",
    }
    assert attachment["LOCAL_MECHANISM"]["result"] == "FUNCTORIAL_SUCCESS"
    assert set(attachment["LOCAL_MECHANISM"]["proved"]) == {
        "square_zero",
        "literal_adjacent_common_bulk",
        "fibrewise_Spencer_return",
        "typed_constant_augmentation",
    }
    assert attachment["LOCAL_GLOBAL_JOIN"]["result"] == (
        "CLOSED_COCYCLE_NOT_NULLHOMOTOPY"
    )
    assert attachment["QUANTITATIVE_LEDGER"]["result"] == (
        "HEIGHT_AFTER_RATIONAL_VANISHING_ONLY"
    )
    assert attachment["ACTIVE_CONSUMER"]["result"] == (
        "TYPED_AUGMENTATION_ACTIVE_SCALAR_CONSUMER_ABSENT"
    )
    assert attachment["FAILURE_FEEDBACK"]["result"] == (
        "SURVIVING_HOMOLOGY_FIRST"
    )
    assert "even over Q" in attachment["FAILURE_FEEDBACK"]["counterexample"]
    assert "contract only the acyclic pairs" in (
        attachment["FAILURE_FEEDBACK"]["repair_rule"]
    )
    coupling = attachment["actual_coupling_interface_failure"]
    assert set(coupling) == {
        "OBJECT",
        "HOMOLOGY_CRITERION",
        "ACTIVE_CONSUMER",
        "NEXT_INTERFACE_CONTRACT",
    }
    assert coupling["OBJECT"]["result"] == "ACTUAL_COUPLING_UNDERDETERMINED"
    assert "C=0" in coupling["OBJECT"]["fact"]
    assert "infinite-order" in coupling["OBJECT"]["fact"]
    assert coupling["HOMOLOGY_CRITERION"]["formula"] == "L_P C K_R=0"
    assert coupling["HOMOLOGY_CRITERION"]["result"] == (
        "EXACT_RATIONAL_TEST_AVAILABLE_NOT_YET_APPLIED"
    )
    assert "actual typed C" in coupling["HOMOLOGY_CRITERION"]["ordering"]
    assert coupling["ACTIVE_CONSUMER"]["result"] == (
        "BLOCKED_BEFORE_POST_COMMON_BULK_OBJECT"
    )
    assert coupling["ACTIVE_CONSUMER"]["earliest_missing"] == (
        "typed literal-to-actual based chain comparison J1/J0"
    )
    assert set(coupling["ACTIVE_CONSUMER"]["identities"]) == {
        "d_actual J1 = J0 d_literal",
        "lambda_actual J0 = lambda_literal",
        "J0/J1 commute with q_left -> q_right window inclusion",
    }
    sequence = coupling["NEXT_INTERFACE_CONTRACT"]["sequence"]
    assert sequence.index("test L_P C K_R=0 over Q") > sequence.index(
        "form P=p_raw d i_raw, C=p_raw d i_E, R=p_E d i_E without choice"
    )
    assert sequence[-1] == (
        "only then seek an integral evaluation-compatible bounded nullhomotopy"
    )
    assert lci["status_changes"] == []
    assert lci["crc1_subfields_newly_closed"] == []
    for relative in lci["evidence"]:
        assert (ROOT / relative).is_file(), (lci["case_id"], relative)

    # Every methodological assertion must point to an existing evidence file.
    for entry in entries:
        assert entry["evidence"], entry["id"]
        for relative in entry["evidence"]:
            assert (ROOT / relative).is_file(), (entry["id"], relative)

    jet = data["persistent_jet_saturation_feedback"]
    assert jet["QUANTITATIVE_LEDGER"] == (
        "exact order 8 for all q>=1, owned once by B_sat/B"
    )
    assert jet["STATUS_CHANGE"] is False
    assert jet["OPEN"] == ["actual_coordinate_saturated_H0_identification"]
    t2 = data["t2_seven_layer_lattice_bundle_feedback"]
    assert "45-dimensional" in t2["OBJECT"]
    assert "rank [T_B;K_B]=10" in t2["COMPRESSION"]
    assert "all-B total defect rank 28" in t2["PROVED_SCOPE"]
    assert "p01*p23*p24*p47" in t2["PLUCKER_REDUCTION"]
    assert "without finite samples" in t2["PLUCKER_THEOREM"]
    assert t2["OPEN"] == ["changing_mode_attachment", "cap_to_bottom_energy"]
    assert t2["STATUS_CHANGE"] is False
    rho = data["actual_rho_feedback"]
    assert "all Smith factors 1" in rho["SUBCLASS_RESULT"]
    assert "24 nonzero entries" in rho["FULL_CONORMAL_BARRIER"]
    assert "minimal primitive target Z--3-->Z" in rho["EVALUATED_TARGET_RESULT"]
    assert "H0=Z/3" in rho["EVALUATED_TARGET_BOUNDARY"]
    assert rho["STATUS_CHANGE"] is False
    weighted = data["actual_weighted_interface_feedback"]
    assert weighted["EVALUATION_CONTENTS"] == "actual=3, raw_T2=1"
    assert "Cone(3)->Cone(1)" in weighted["MINIMAL_TARGET_MAP"]
    assert weighted["TORSION_FREE_RHO_REPLACED"] is False
    assert "G_F=A^T G_W A+K" in weighted["ADJACENT_ASSEMBLY_RESULT"]
    assert weighted["ACTUAL_STABILIZED_SOURCE_IDENTIFIED"] is False
    assert "rho_1 I_0=0" in weighted["ADJACENT_EXTERNAL_OBSTRUCTION"]
    assert weighted["STATUS_CHANGE"] is False
    stable = data["stable_coordinate_and_rees_feedback"]
    assert "primitive J=I2" in stable["RECENTERED_TRANSITION"]
    assert "residual extension class is zero" in stable["LEFT_COLLAR_NO_TAIL"]
    assert "local index 3^4" in stable["COLLAR_OWNER"]
    assert stable["STATUS_CHANGE"] is False
    exterior = data["t2_actual_exterior_method_feedback"]
    assert "Pluecker exterior state" in exterior["TYPE_CORRECTION"]
    assert "|Delta_B|^2/q_top" in exterior["EXACT_TELESCOPE"]
    assert "Loewner positivity is impossible" in exterior["NO_GO"]
    assert exterior["STATUS_CHANGE"] is False
    central = data["t2_central_transversality_feedback"]
    assert "rank(K_B U_B)=2" in central["EXACT_REDUCTION"]
    assert "do not imply" in central["NO_GO"]
    assert central["STATUS_CHANGE"] is False
    collar_owner = data["actual_collar_owner_feedback"]
    assert "(Z/3)[t]^4" in collar_owner["ACTUAL_REES_COKERNEL"]
    assert "Theta(q)" in collar_owner["ENDPOINT_POTENTIAL"]
    assert collar_owner["STATUS_CHANGE"] is False
    bottom = data["t2_bottom_closure_height_feedback"]
    assert "exp(-O(B log(B+1)))" in bottom["HEIGHT_RESULT"]
    assert bottom["TYPE_OF_REMAINING_GATE"] == "nonvanishing, not reciprocal height"
    assert bottom["STATUS_CHANGE"] is False
    for refinement in (jet, t2, rho, weighted, stable, exterior, central, collar_owner, bottom):
        for relative in refinement["evidence"]:
            assert (ROOT / relative).is_file(), relative
    a15 = data["rh_a15_weighted_assembly_method_refinement"]
    assert a15["POSITIVE_DEFINITE_IFF"] == "ker A intersect ker C=0"
    assert "DET-COCYCLE" in a15["ONCE_PAID_OWNER"]
    assert a15["CURRENT_SCOPE"] == "TOY_CONTRACT_ONLY_NOT_T2_T4_RH_OR_SCHANUEL"
    for relative in a15["evidence"]:
        assert (ROOT / relative).is_file(), relative

    # Provenance separation: Hasse-Schmidt tools are useful but not RH assets.
    by_id = {entry["id"]: entry for entry in entries}
    assert by_id["HJ-1"]["status"] == "NOT_TRANSFERABLE"
    assert by_id["HJ-2"]["status"] == "NOT_TRANSFERABLE"
    assert "not an RH asset" in by_id["HJ-1"]["mechanism"]
    assert "Schanuel-side" in by_id["HJ-2"]["mechanism"]

    # The RH completion and the Schanuel gates must remain explicitly open.
    assert data["rh_methodology_packages_complete"] == 0
    assert data["rh_methodology_packages_total"] == 18
    assert data["crc1"] == data["gate_i"] == "OPEN"
    assert data["schanuel_proved"] is False
    assert data["completion_claim"] is False

    body = DOC.read_text(encoding="utf-8")
    for anchor in (
        "已验证=8",
        "需适配=7",
        "不可迁移=5",
        "L05_GLOBAL 为首个系统性 OPEN",
        "Hasse norm` 是数域范数的局部到整体定理",
        "有限处 index 和无限处 Gram",
        "fully joined=0",
        "CRC-1 / Gate I / Schanuel          OPEN",
        "generic-LCI/conormal--Hasse 七层迁移案例",
        "Koszul LCI、monic Rees/Schreyer 和 actual `Phi_N` 三个对象尚无 based comparison",
        "active edge 缺失",
        "路线 B：失败回灌后的全局饱和分辨",
        "NO_S_POWER_HALO",
        "chosen cleared `Z` lattices",
        "Production-labelled global-resolution attachment",
        "functorial attachment 成功与 rational nonsplitting 回灌",
        "construct a closed extension cocycle",
        "split over Q into surviving homology + contractible pairs",
        "contract only the acyclic pairs",
        "从全锥反例到同调匹配商、Ext 运输和分型费用",
        "homology-matched quotient",
        "find beta in Ext^1(A_core,K) with F^* beta=alpha",
        "先做 variance audit",
        "residual determinant invisibility",
        "charge only after same-object ownership and kernel invisibility",
        "相对消去、消费者先分裂与积分格交",
        "消费者优先范式",
        "候选成本为 9",
        "higher-face incidence 因而是实际结构条件",
        "Z^3 direct-sum Z/2",
        "transition-persistent mod-two class",
        "不是“更多乘积面”",
        "literal Mayer--Vietoris assembly",
        "单个 augmented RHS 的 rank jump 至多为一",
        "绝不等于存在 natural nullhomotopy",
        "quotient only inside the evaluation kernel",
        "assign every saturation/denominator factor to its own object key",
        "饱和优先、链模型后置",
        "精确阶 `8`",
        "派生模 3",
        "固定维有理框架的原始格化与外部定理边界",
        "O(log(j+1))",
        "shared-label once-paid-owner test",
        "不得作为输入",
        "不替代",
        "45 维七层积分格束",
        "(4/3)^117",
        "rank [T_B;K_B]=10",
        "固定 45 图表偶分支覆盖",
        "diag(1,2,...,2^T)",
        "两个不同 owner",
        "终端 `Z/8` 进入下一窗后",
        "rho_0 d_1=delta_G rho_1",
        "Z --3--> Z",
        "rho1=(lambda d1)/3",
        "Psi_B=p01*p23*p24*p47 != 0",
        "Integral monic Gröbner--Schreyer theory",
        "Artin--Rees",
        "Postnikov",
        "关闭全参数非消失",
        "Cone(3)->Cone(1)",
        "weighted assembly `A_N`",
        "metric-defect telescope",
        "rho_1 I_0=0",
        "ker A intersect ker C=0",
    ):
        assert anchor in body, anchor

    # Check a small set of actual Lean source anchors named by the ledger.
    lean_root = ROOT.parent / "anthropic-rh-grh" / "lean-source" / "src"
    source_anchors = [
        lean_root / "Development" / "AutomorphicArithmetic" / "CharacterBoxes" / "MainConclusion.lean",
        lean_root / "Formalism" / "DivisorInequality" / "DivisorInequalityProofs" / "BaseLevelBoundsWithCovolumeHolds.lean",
        lean_root / "Development" / "AutomorphicArithmetic" / "DedekindLFunctions" / "LandauTheorems" / "ZeroFreeOfRpowWindow.lean",
        lean_root / "Development" / "AutomorphicArithmetic" / "DedekindLFunctions" / "LandauTheorems" / "ChBalance.lean",
    ]
    assert all(path.is_file() for path in source_anchors)

    print({
        "categories": len(required_categories),
        "entries": len(entries),
        "status_counts": dict(Counter(entry["status"] for entry in entries)),
        "evidence_paths_checked": sum(len(entry["evidence"]) for entry in entries),
        "lean_source_anchors_checked": len(source_anchors),
        "generic_lci_layers_checked": len(lci["layers"]),
        "route_b_repair_layers_checked": len(route_b) - 1,
        "attachment_nullhomotopy_layers_checked": len(attachment) - 1,
        "actual_coupling_interface_fields_checked": len(coupling),
        "generic_lci_status_changes": len(lci["status_changes"]),
        "rh_packages_complete": data["rh_methodology_packages_complete"],
        "crc1": data["crc1"],
        "gate_i": data["gate_i"],
        "completion_claim": data["completion_claim"],
        "RH_SCHANUEL_SPECIALIZED_MIGRATION_LEDGER": "PASS",
    })


if __name__ == "__main__":
    main()
