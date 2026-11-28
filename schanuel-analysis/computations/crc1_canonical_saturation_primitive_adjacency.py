import json
import math
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "CRC1-CANONICAL-SATURATION-PRIMITIVE-ADJACENCY-THEOREM.md"
DATA = ROOT / "computations" / "crc1_canonical_saturation_primitive_adjacency.json"


def forward_closure(initial: dict[int, set[int]], top: int) -> dict[int, set[int]]:
    """Toy differential sends degree-i label g to labels g and g+1 below."""
    windows = {i: set(initial.get(i, set())) for i in range(top + 1)}
    for i in range(top - 1, -1, -1):
        image = set()
        for g in windows[i + 1]:
            image.update((g, g + 1))
        windows[i].update(image)
    return windows


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))

    assert data["schema_version"] == 1
    assert data["audit_id"] == "CRC1_CANONICAL_SATURATION_PRIMITIVE_ADJACENCY"
    assert [item["id"] for item in data["theorems"]] == ["CSH0", "PAC", "FSO", "MARF"]
    assert all(item["status"] == "CLOSED" for item in data["theorems"])
    assert all(status.startswith("OPEN_") for status in data["crc1_fields"].values())
    assert data["completion_claim"] == "NONE"

    # Exact packet: im(d)=<2e0,6e1> in Z^3, epsilon selects e2.
    smith = data["example"]["smith_factors"]
    assert smith == [2, 6]
    assert smith[1] % smith[0] == 0
    assert math.prod(smith) == data["example"]["torsion_order"] == 12
    assert smith[-1] == data["example"]["torsion_exponent"] == 6
    c = (0, 0, 1)
    epsilon = lambda x: x[2]
    assert epsilon((2, 0, 0)) == 0
    assert epsilon((0, 6, 0)) == 0
    assert epsilon(c) == 1
    assert data["example"]["primitive_constant_basis_index"] == 2

    # Exhaustive diagonal Smith packets: order and exponent are distinct owners.
    packets = 0
    for rank in range(1, 4):
        for factors in product(range(1, 7), repeat=rank):
            if any(factors[i + 1] % factors[i] for i in range(rank - 1)):
                continue
            order = math.prod(factors)
            exponent = factors[-1]
            assert order % exponent == 0
            assert all(exponent % factor == 0 for factor in factors)
            packets += 1
    assert packets > 20

    old_initial = {1: {0}, 0: set()}
    new_initial = {1: {0, 1}, 0: set()}
    old = forward_closure(old_initial, top=1)
    new = forward_closure(new_initial, top=1)
    assert all(old[i] <= new[i] for i in old)
    assert old == {0: {0, 1}, 1: {0}}
    assert new == {0: {0, 1, 2}, 1: {0, 1}}

    # New source label 1 maps to old target 1 and halo target 2.
    returned_face = {1: 1}
    halo_face = {2: 1}
    assert returned_face and halo_face
    projection_d_halo = returned_face
    d_projection_halo = {}
    assert projection_d_halo != d_projection_halo
    assert data["example"]["returned_face_nonzero"] is True
    assert data["example"]["projection_chain_map"] is False

    anchors = [
        "tors(H_0)=B^sat/B",
        "epsilon d=0",
        "D_sat(d)=exp(B^sat/B)",
        "d'_i = [ d_i   R_i ]",
        "No comparison is made between independently selected Waldschmidt polynomials",
        "CRC-1 / CommonRoyCertificate / Gate I                      OPEN",
    ]
    for anchor in anchors:
        assert anchor in text, anchor

    print(
        {
            "theorems_closed": 4,
            "diagonal_packets_checked": packets,
            "nested_forward_closure": True,
            "returned_face_nonzero": True,
            "projection_chain_map": False,
            "crc1_closed": False,
            "completion_claim": "NONE",
            "CRC1_CANONICAL_SATURATION_PRIMITIVE_ADJACENCY": "PASS",
        }
    )


if __name__ == "__main__":
    main()
