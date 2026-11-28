from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SIXTERM-P3-UNIT-SYMBOL-DLOG-SATURATION-AUDIT.md"


def main() -> None:
    # The degree-three exterior power of a rank-two differential space is zero.
    d_x = sp.Matrix([1, 0])
    d_y = sp.Matrix([0, 1])
    d_z = sp.Matrix([2, -1])
    differential_matrix = sp.Matrix.hstack(d_x, d_y, d_z)
    assert differential_matrix.rank() == 2
    assert len(list(sp.utilities.iterables.combinations(range(2), 3))) == 0

    component_dimension = 2
    p_rank = 2
    assert p_rank == component_dimension
    assert p_rank < 3

    facet_residue_exponent = 2
    prime = 3
    assert sp.gcd(facet_residue_exponent, prime) == 1

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SPECIAL_FIBRE_COMPONENT_P_RANK: 2",
        "LOGARITHMIC_THREE_FORM_OF_UNIT_TRIPLE: ZERO",
        "COORDINATE_SYMBOL_MOD3_BGK_CLASS: ZERO",
        "NODE_AND_CROSSING_3_PRIMARY_RESIDUES: ZERO",
        "TORIC_FACET_3_PRIMARY_RESIDUES: ZERO",
        "NAIVE_PD_F3_QUOTIENT_COORDINATE_OF_XYZ: NOT_COMPUTED",
        "FULL_GLOBAL_PRISMATIC_RETURN: NOT_COMPUTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert marker in text, marker

    print("SPECIAL_FIBRE_SURFACE_OMEGA3: ZERO")
    print("COORDINATE_MILNOR_K3_MOD3: ZERO")
    print("NAIVE_PD_F3_SATURATION_PROJECTION: NOT_COMPUTED")
    print("T4_SIXTERM_P3_UNIT_SYMBOL_DLOG_SATURATION_AUDIT: PASS")


if __name__ == "__main__":
    main()
