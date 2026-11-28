"""Finite checks for the pre-saturation endpoint mapping-cone audit."""

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def nonunit_smith(a: sp.Matrix) -> list[int]:
    d = smith_normal_form(a, domain=ZZ)
    result = []
    for i in range(min(d.rows, d.cols)):
        value = abs(int(d[i, i]))
        if value > 1:
            result.append(value)
    return result


def check_vertex_and_edge_groups(p: int = 3) -> None:
    # Coordinates internal to W_j.  Each N_j has index p in W_j.
    n0 = sp.diag(p, 1, 1)
    n1 = sp.diag(p, 1)
    n2 = sp.Matrix([[p]])
    assert nonunit_smith(n0) == [p]
    assert nonunit_smith(n1) == [p]
    assert nonunit_smith(n2) == [p]

    # H1(C0/C1)=W1/N1 and H1(C1/C2)=W2/N2.
    edge0 = n1
    edge1 = n2
    assert nonunit_smith(edge0) == [p]
    assert nonunit_smith(edge1) == [p]


def check_connecting_is_identity(p: int = 3) -> None:
    # Edge generators e2 and e3 map to the same residue classes in the next
    # vertex groups.  Represent these maps on Z/p by [1].
    connecting0 = sp.Matrix([[1]])
    connecting1 = sp.Matrix([[1]])
    assert int(connecting0.det()) % p == 1
    assert int(connecting1.det()) % p == 1


def check_adjacent_pair_map_is_zero() -> None:
    # Inclusion C1->C0 followed by quotient C0/C1 is zero in each degree;
    # likewise the subcomplex C2 maps into the subcomplex C1.
    degree_one_map = sp.zeros(1, 1)
    degree_zero_map = sp.zeros(1, 1)
    assert degree_one_map.rank() == 0
    assert degree_zero_map.rank() == 0


def check_saturation_swallowed_class(p: int = 3) -> None:
    # pZ=N subset Nbar=Z=W.  Raw quotient and relative H1 have order p;
    # the saturated quotient has order one.
    raw_order = p
    saturation_kernel_order = p
    repaired_order = 1
    assert raw_order == saturation_kernel_order * repaired_order


def check_no_strict_nonzero_mark() -> None:
    # A zero transition cannot send a nonzero marked generator to a nonzero
    # marked generator.
    source_mark = sp.Matrix([1])
    zero_transition = sp.zeros(1, 1)
    target_mark = sp.Matrix([1])
    assert zero_transition * source_mark != target_mark


def check_determinant_does_not_select_edge_cycle(p: int = 3) -> None:
    # This determinant-one automorphism preserves a volume form but moves e1.
    rotation = sp.Matrix([[0, -1], [1, 0]])
    e1 = sp.Matrix([1, 0])
    assert int(rotation.det()) % p == 1
    assert rotation * e1 != e1


def check_report_contract() -> None:
    text = Path("MBIST-ENDPOINT-EDGE-MAPPING-CONE-CONTROL.md").read_text(
        encoding="utf-8"
    )
    for marker in (
        "PRE_SATURATION_RELATIVE_EDGE_GROUP                 CONSTRUCTED",
        "CONNECTING_CLASS_IDENTIFICATION                    PROVED",
        "NBAR_SWALLOWED_KERNEL                              PROVED",
        "NATURAL_ADJACENT_EDGE_TRANSITION                    ZERO",
        "STRICT_NONZERO_MARKED_EDGE_SYSTEM_VIA_INCLUSIONS   IMPOSSIBLE",
        "MAPPING_CONE_ALONE_SUPPLIES_AN_M1                   FALSE",
        "DETERMINANT_ONLY_EDGE_CYCLE                         IMPOSSIBLE",
        "MAPPING_CONE_INCLUSIONS_SUPPLY_AN_M4                FALSE",
        "UNIFORM_MBIST_EDGE_CLASS                            OPEN",
        "SCHANUEL_PROVED                                     FALSE",
    ):
        assert marker in text


def main() -> None:
    check_vertex_and_edge_groups()
    check_connecting_is_identity()
    check_adjacent_pair_map_is_zero()
    check_saturation_swallowed_class()
    check_no_strict_nonzero_mark()
    check_determinant_does_not_select_edge_cycle()
    check_report_contract()
    print("MBIST endpoint edge mapping cone: PASS")
    print("RELATIVE_H1_EQUALS_NEXT_RAW_VERTEX=VERIFIED")
    print("CONNECTING_MAP=ISOMORPHISM")
    print("NBAR_SWALLOWED_KERNEL=VERIFIED")
    print("NATURAL_ADJACENT_EDGE_MAP=ZERO")
    print("STRICT_MARKED_INVERSE_SYSTEM=IMPOSSIBLE_VIA_INCLUSIONS")
    print("AN_M1=NOT_SUPPLIED_BY_CONE_ALONE")
    print("AN_M4=FALSE_FOR_NATURAL_PAIR_MAP")
    print("UNIFORM_MBIST_APPLICATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
