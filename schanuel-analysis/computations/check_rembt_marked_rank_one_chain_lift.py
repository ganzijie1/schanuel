"""Check the finite instance of the marked rank-one lift criterion."""

from __future__ import annotations

from math import gcd, lcm
from pathlib import Path

from flint import fmpq_mat

from check_t4_varying_qt_rational_edge_correspondence import build_pair


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-MARKED-RANK-ONE-CHAIN-LIFT-CRITERION.md"


def main() -> None:
    pair = build_pair()
    X_t, X_s = pair[6], pair[7]
    a = fmpq_mat([[1 if row == 9 else 0] for row in range(X_t.nrows())])
    b_t = fmpq_mat([[1 if column == 11 else 0 for column in range(X_s.nrows())]])
    u = fmpq_mat(X_t).inv() * a
    v = b_t * fmpq_mat(X_s)

    denominator = 1
    for row in range(u.nrows()):
        denominator = lcm(denominator, int(u[row, 0].q))
    primitive = [int(u[row, 0] * denominator) for row in range(u.nrows())]
    primitive_content = 0
    for value in primitive:
        primitive_content = gcd(primitive_content, abs(value))
    relation_content = 0
    for column in range(v.ncols()):
        relation_content = gcd(relation_content, abs(int(v[0, column])))

    assert denominator == 2
    assert primitive_content == 1
    assert relation_content == 2
    assert relation_content % denominator == 0
    C = u * v
    assert all(C[row, column].q == 1 for row in range(C.nrows()) for column in range(C.ncols()))
    assert sum(bool(C[row, column]) for row in range(C.nrows()) for column in range(C.ncols())) == 10

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "RANK_ONE_CHAIN_LIFT_FORMULA: PROVED",
        "RELATION_CONTENT_ABSORPTION_IFF: PROVED",
        "FINITE_PAIR_TARGET_DENOMINATOR: 2",
        "FINITE_PAIR_SOURCE_RELATION_CONTENT: 2",
        "UNIFORM_RELATION_CONTENT_TOWER: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text

    print("REMBT_MARKED_RANK_ONE_CHAIN_LIFT=PASS")
    print("TARGET_DENOMINATOR=2")
    print("SOURCE_RELATION_CONTENT=2")
    print("UNIFORM_RELATION_CONTENT_TOWER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
