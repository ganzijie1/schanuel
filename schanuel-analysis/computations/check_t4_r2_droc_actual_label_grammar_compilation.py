"""Exact finite checks for the DROC actual-label grammar audit."""

from __future__ import annotations

import math
import sys
from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-DROC-ACTUAL-LABEL-GRAMMAR-COMPILATION-AUDIT.md"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_t4_r2_h3_normalized_evaluation_compatible_ski import prolongation  # noqa: E402
from crc_wmtt_four_face_totalization import four_face_completion  # noqa: E402
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex  # noqa: E402
from t4_production_conormal_window_embedding import target_labels  # noqa: E402


def jet_labels(height: int) -> tuple[tuple[int, int], ...]:
    return tuple(
        sorted(
            (alpha for alpha in product(range(height), repeat=2) if sum(alpha) < height),
            key=lambda alpha: (sum(alpha), -alpha[0], -alpha[1]),
        )
    )


def prefix_prolongation(
    labels: tuple[tuple[int, int], ...], values: dict[tuple[int, int], int]
) -> sp.Matrix:
    def entry(alpha: tuple[int, int], beta: tuple[int, int]) -> int:
        if any(b > a for a, b in zip(alpha, beta)):
            return 0
        gamma = tuple(a - b for a, b in zip(alpha, beta))
        coefficient = math.comb(alpha[0], beta[0]) * math.comb(alpha[1], beta[1])
        return coefficient * values.get(gamma, 0)

    return sp.Matrix([[entry(alpha, beta) for beta in labels] for alpha in labels])


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def h3_data() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix]:
    j1 = prolongation({(0, 0): 0, (1, 0): 3, (2, 0): 7})
    j2 = prolongation({(0, 0): 0, (0, 1): 3, (0, 2): 7})
    j = j1.row_join(j2)
    h = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    delta = h * j
    d = math.gcd(*(abs(int(value)) for value in delta if value))
    assert d == 1
    b = delta.applyfunc(lambda value: int(value) // d)
    a = sp.zeros(j.cols, 1)
    a[0, 0] = -1
    a[6, 0] = 1
    assert b * a == sp.Matrix([[-1]])
    e = sp.zeros(j.rows, 1)
    e[0, 0] = 1
    return j, h, b, a, e


def check_current_actual_grammar_obstruction() -> None:
    rows = target_labels(2, ordinary_order=1, colours=1)
    labels, _, (a1, _, _) = production_conormal_complex(2, rows)
    d_k1, _, *_ = four_face_completion()

    # T0=K0*A0; T1=(K0*A1)+(K1*A0).
    assert (d_k1.rows, d_k1.cols, len(rows), len(labels)) == (9, 12, 16, 18)
    assert 9 * len(rows) == 144
    assert 9 * (6 * len(labels)) + 12 * len(rows) == 1164

    constant = rows.index((0, 0, 0))
    assert all(int(value) % 3 == 0 for value in a1[constant, :])
    assert d_k1[0, :] == sp.zeros(1, d_k1.cols)
    nonzero = [abs(int(value)) for value in a1[constant, :] if value]
    assert math.gcd(*nonzero) == 3

    j, _, _, a, e = h3_data()
    x = e + j * a
    assert x == sp.Matrix([1, -3, 3, -7, 0, 7])
    assert int(x[0, 0]) == 1
    assert int(x[0, 0]) % 3 != 0


def check_minimal_compiler() -> None:
    j, h, b, a, e = h3_data()
    x = e + j * a
    extended = j.row_join(x).col_join((-b).row_join(sp.zeros(1, 1)))
    epsilon = h.row_join(sp.ones(1, 1))
    assert epsilon * extended == sp.zeros(1, extended.cols)

    e_extended = e.col_join(sp.zeros(1, 1))
    assert epsilon * e_extended == sp.Matrix([[1]])
    inclusion = sp.zeros(7, 6)
    inclusion[:6, :] = sp.eye(6)
    assert epsilon * inclusion == h
    assert sum(abs(int(value)) for value in h) == 10
    assert sum(abs(int(value)) for value in epsilon) == 11

    original = smith_factors(j)
    compiled = smith_factors(extended)
    assert original == (1, 1, 3, 18, 18)
    assert compiled == (1, 1, 1, 3, 18, 18)
    assert compiled[1:] == original

    # No target-only extension can work: h is not a cocycle on J.
    assert h * j != sp.zeros(1, j.cols)
    # The new target alone changes Euler characteristic; the new source
    # restores it, so one of each is the rank-one minimum.
    assert (extended.rows - j.rows, extended.cols - j.cols) == (1, 1)


def check_owner_split_is_not_automatic() -> None:
    j = sp.Matrix([1, 2])
    e = sp.Matrix([1, 0])
    h = sp.Matrix([[1, 0]])
    b = sp.Matrix([[1]])
    a = sp.Matrix([[-1]])
    x = e + j * a[0, 0]
    extended = j.row_join(x).col_join((-b).row_join(sp.zeros(1, 1)))
    stabilized = j.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 1).row_join(sp.ones(1, 1))
    )
    assert h * e == sp.ones(1, 1)
    assert h * j == b and b * a == -sp.ones(1, 1)
    assert smith_factors(extended) == (1, 2)
    assert smith_factors(stabilized) == (1, 1)


def check_prefix_compatibility() -> None:
    previous_delta: sp.Matrix | None = None
    previous_x: sp.Matrix | None = None
    for height in range(3, 10):
        labels = jet_labels(height)
        index = {label: i for i, label in enumerate(labels)}
        values1 = {
            alpha: (0 if alpha == (0, 0) else 3 if alpha == (1, 0) else 7 if alpha == (2, 0) else 9)
            for alpha in labels
            if alpha[1] == 0
        }
        values2 = {
            alpha: (0 if alpha == (0, 0) else 3 if alpha == (0, 1) else 7 if alpha == (0, 2) else 9)
            for alpha in labels
            if alpha[0] == 0
        }
        j = prefix_prolongation(labels, values1).row_join(prefix_prolongation(labels, values2))
        h = sp.zeros(1, len(labels))
        for label, coefficient in {
            (0, 0): 1,
            (1, 0): 2,
            (0, 1): -3,
            (2, 0): 0,
            (1, 1): -2,
            (0, 2): 2,
        }.items():
            h[0, index[label]] = coefficient
        delta = h * j
        a = sp.zeros(2 * len(labels), 1)
        a[index[(0, 0)], 0] = -1
        a[len(labels) + index[(0, 0)], 0] = 1
        assert delta * a == sp.Matrix([[-1]])
        e = sp.zeros(len(labels), 1)
        e[index[(0, 0)], 0] = 1
        x = e + j * a

        if previous_delta is not None and previous_x is not None:
            old_rank = previous_x.rows
            new_rank = len(labels)
            old_coordinates = list(range(old_rank)) + list(
                range(new_rank, new_rank + old_rank)
            )
            new_coordinates = list(range(old_rank, new_rank)) + list(
                range(new_rank + old_rank, 2 * new_rank)
            )
            assert delta[:, old_coordinates] == previous_delta
            assert all(value == 0 for value in delta[:, new_coordinates])
            assert x[:old_rank, :] == previous_x
        previous_delta, previous_x = delta, x


def check_halo_bound() -> None:
    # If each old ambient row is eta-small, epsilon on the literal inclusion
    # costs exactly the l1 norm of h; tau contributes zero there.
    h = (1, 2, -3, 0, -2, 2)
    for signs in product((-1, 1), repeat=6):
        value = sum(coefficient * sign for coefficient, sign in zip(h, signs))
        assert abs(value) <= sum(abs(coefficient) for coefficient in h)
    assert sum(abs(coefficient) for coefficient in h) == 10


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "CURRENT_ACTUAL_GRAMMAR_EMITS_REQUIRED_PAIR             FALSE",
        "REQUIRED_SOURCE_COLUMN_IN_EXISTING_INTEGER_SPAN         FALSE",
        "RANK_ONE_PAIR_MINIMAL                                  PROVED",
        "PREFIX_COMPATIBLE_ROW_ADAPTED_COMPILER                 PROVED_ABSTRACTLY",
        "EPSILON_D_EQUALS_ZERO                                  PROVED",
        "SAME_FINITE_OWNER_AND_UNIT_EXTRA_SMITH_FACTOR          PROVED_FOR_CHECKED_PACKET",
        "UNCONDITIONAL_ABSTRACT_OWNER_PRESERVATION              FALSE",
        "ACTUAL_GRAMMAR_EXTENSION_RULE                         REQUIRED",
        "SCHANUEL_PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_current_actual_grammar_obstruction()
    check_minimal_compiler()
    check_owner_split_is_not_automatic()
    check_prefix_compatibility()
    check_halo_bound()
    check_report_contract()
    print("T4-R2 DROC actual-label grammar compilation: PASS")
    print("CURRENT_GRAMMAR_COMPILATION=False")
    print("MINIMAL_NEW_LABELS=one_target_tau+one_source_sigma")
    print("ACTUAL_CONSTANT_IMAGE_IDEAL=3Z")
    print("REQUIRED_COLUMN_CONSTANT_COORDINATE=1")
    print("HALO_L1_COST=10")
    print("EXTRA_SMITH_FACTOR=1")
    print("UNCONDITIONAL_ABSTRACT_OWNER_PRESERVATION=False")
    print("PREFIX_HEIGHTS_CHECKED=3..9")


if __name__ == "__main__":
    main()
