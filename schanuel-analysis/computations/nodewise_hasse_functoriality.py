"""Exact regression certificate for nodewise Hasse functoriality."""

from __future__ import annotations

import json
from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "NODEWISE-HASSE-FUNCTORIALITY-THEOREM.md"
DATA = ROOT / "computations" / "nodewise_hasse_functoriality.json"

x, y = sp.symbols("x y")


def matrix_deriv(matrix: sp.MatrixBase, deriv, order: int) -> sp.Matrix:
    result = sp.Matrix(matrix)
    for _ in range(order):
        result = result.applyfunc(deriv)
    return result.applyfunc(sp.expand)


def prolong(matrix: sp.MatrixBase, deriv, order: int) -> sp.Matrix:
    rows, cols = matrix.shape
    result = sp.zeros((order + 1) * rows, (order + 1) * cols)
    for r in range(order + 1):
        for b in range(r + 1):
            block = sp.binomial(r, b) * matrix_deriv(matrix, deriv, r - b)
            result[r * rows:(r + 1) * rows, b * cols:(b + 1) * cols] = block
    return result


def eval_matrix(matrix: sp.MatrixBase, point: dict[sp.Symbol, int]) -> sp.Matrix:
    return matrix.applyfunc(lambda entry: sp.expand(entry).subs(point))


def block_diag(*matrices: sp.MatrixBase) -> sp.Matrix:
    return sp.diag(*matrices)


def projector(block_sizes: list[int], chosen: int) -> sp.Matrix:
    total = sum(block_sizes)
    result = sp.zeros(total, total)
    offset = sum(block_sizes[:chosen])
    for index in range(block_sizes[chosen]):
        result[offset + index, offset + index] = 1
    return result


def phi_entry(row: tuple[int, int, int], col: tuple[int, int, int]) -> int:
    t, j, r = row
    s, m, k = col
    a = t - s
    b = r - t + s
    if a < 0 or a > r or b < 0 or b > k:
        return 0
    falling = 1
    for z in range(b):
        falling *= k - z
    # The convention 0**0=1 is the polynomial convention used in Phi.
    return (2 ** (m * j)) * comb(r, a) * (m ** a) * falling * (j ** (k - r + t - s))


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "NODEWISE_HASSE_FUNCTORIALITY"
    assert data["theorem"]["status"] == "CLOSED"

    # A non-Koszul Hilbert--Burch complex, as in the arbitrary-resolution audit.
    d2 = sp.Matrix([[x, y], [y, x**2 + 1], [x * y, y**2 + x]])
    d1 = sp.Matrix([[
        d2.extract([1, 2], [0, 1]).det(),
        -d2.extract([0, 2], [0, 1]).det(),
        d2.extract([0, 1], [0, 1]).det(),
    ]])
    assert (d1 * d2).applyfunc(sp.expand) == sp.zeros(1, 2)

    derivations = (
        lambda f: sp.expand(sp.diff(f, x) + y * sp.diff(f, y)),
        lambda f: sp.expand(2 * sp.diff(f, x) + (x + y) * sp.diff(f, y)),
    )
    points = ({x: 0, y: 1}, {x: 2, y: -1})
    order = 3
    node_d1 = []
    node_d2 = []
    for deriv, point in zip(derivations, points):
        j1 = eval_matrix(prolong(d1, deriv, order), point)
        j2 = eval_matrix(prolong(d2, deriv, order), point)
        assert j1 * j2 == sp.zeros(j1.rows, j2.cols)
        node_d1.append(j1)
        node_d2.append(j2)

    total_d1 = block_diag(*node_d1)
    total_d2 = block_diag(*node_d2)
    assert total_d1 * total_d2 == sp.zeros(total_d1.rows, total_d2.cols)

    source_sizes = [matrix.cols for matrix in node_d1]
    target_sizes = [matrix.rows for matrix in node_d1]
    for node in range(2):
        e_source = projector(source_sizes, node)
        e_target = projector(target_sizes, node)
        assert total_d1 * e_source == e_target * total_d1
        other = 1 - node
        e_other_target = projector(target_sizes, other)
        assert e_other_target * total_d1 * e_source == sp.zeros(
            total_d1.rows, total_d1.cols
        )

    # A two-term fiberwise signed totalization.  P has d_P=[1], and the
    # relation differential A_x is node dependent.  Each totalized block
    # has D1=[-A_x, I]^T and D2=[I, A_x], so D2*D1=0.
    totalized_d1 = []
    totalized_d2 = []
    for scalar in (sp.Integer(2), sp.Integer(5)):
        a = sp.Matrix([[scalar]])
        td1 = sp.Matrix.vstack(-a, sp.eye(1))
        td2 = sp.Matrix.hstack(sp.eye(1), a)
        assert td2 * td1 == sp.zeros(1, 1)
        totalized_d1.append(td1)
        totalized_d2.append(td2)
    td1_all = block_diag(*totalized_d1)
    td2_all = block_diag(*totalized_d2)
    assert td2_all * td1_all == sp.zeros(td2_all.rows, td1_all.cols)
    for node in range(2):
        assert td1_all * projector([1, 1], node) == projector([2, 2], node) * td1_all

    # Exact actual-production fold witness: one shared row sees both nodes.
    witness = data["actual_supplier"]["minimal_shared_row_witness"]
    row = tuple(witness["row"])
    columns = [tuple(col) for col in witness["columns"]]
    entries = [phi_entry(row, col) for col in columns]
    assert entries == witness["entries"] == [1, 1]
    folded = sp.Matrix([[1, 1]])
    source_e0 = sp.diag(1, 0)
    source_e1 = sp.diag(0, 1)
    # A rank-one target has only idempotents 0 and 1.  Neither choice can
    # intertwine both nonzero source-node projectors.
    for target_e0 in (sp.zeros(1), sp.eye(1)):
        target_e1 = sp.eye(1) - target_e0
        assert not (
            folded * source_e0 == target_e0 * folded
            and folded * source_e1 == target_e1 * folded
        )

    assert data["actual_supplier"]["literal_phi_is_node_graded"] is False
    assert data["scope_boundary"]["crc1_roy_halo"] == "OPEN"
    assert data["scope_boundary"]["schanuel_proved"] is False
    assert data["scope_boundary"]["completion_claim"] is False

    body = DOC.read_text(encoding="utf-8")
    for anchor in (
        "NodewiseHasseFunctoriality",
        "d_H e_x=e_x d_H",
        "e_y a e_x=0 for every x!=y",
        "Phi[(0,0,0),(0,1,0)]=1",
        "literal shared-target Phi is node graded                       FALSE",
        "CRC-1 / Gate I / Schanuel conjecture                            OPEN",
    ):
        assert anchor in body, anchor

    arbitrary = (ROOT / "T4-ARBITRARY-RESOLUTION-HASSE-PROLONGATION-THEOREM.md").read_text(encoding="utf-8")
    assert "J_k(A) J_k(B)=J_k(AB)" in arbitrary
    adjacency = (ROOT / "T4-FFR-HASSE-ADJACENCY-AUDIT.md").read_text(encoding="utf-8")
    assert "do not display the complete signed integer differential" in adjacency

    print({
        "checked_nodes": 2,
        "checked_jet_order": order,
        "arbitrary_resolution_type": "non-Koszul Hilbert-Burch",
        "node_projector_intertwining": True,
        "fiberwise_signed_totalization": True,
        "actual_phi_shared_row_entries": entries,
        "literal_actual_phi_node_graded": False,
        "crc1_roy_halo": data["scope_boundary"]["crc1_roy_halo"],
        "completion_claim": data["scope_boundary"]["completion_claim"],
        "NODEWISE_HASSE_FUNCTORIALITY": "PASS",
    })


if __name__ == "__main__":
    main()
