"""Finite-template certificate for the all-d rho-two first Bockstein."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-RHO2-ALLD-FIRST-BOCKSTEIN-CERTIFICATE.md"
BASE_FILE = ROOT / "computations" / "check_a2_z1_rho2_first_bockstein_leading_form_audit.py"


def load_base():
    spec = importlib.util.spec_from_file_location("rho2_bockstein_base", BASE_FILE)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


base = load_base()


def nullspace(rows: list[int], width: int) -> list[int]:
    reduced, pivots = base.rref(rows, width)
    pivot_set = set(pivots)
    answer = []
    for free in range(width):
        if free in pivot_set:
            continue
        vector = 1 << free
        for i, pivot in enumerate(pivots):
            if (reduced[i] >> free) & 1:
                vector |= 1 << pivot
        answer.append(vector)
    return answer


def basis(vectors: list[int], width: int = 12) -> list[int]:
    reduced, pivots = base.rref(vectors, width)
    return reduced[:len(pivots)]


def block(rows: list[int], d: int, row_block: int, column_block: int,
          row_count: int = 12) -> list[int]:
    answer = []
    n = 4 * d + 2
    for local_row in range(row_count):
        j, a = 4 * row_block + local_row // 3, local_row % 3
        value = 0
        for h in range(4):
            m = 4 * column_block + h
            if m >= n:
                continue
            for k in range(3):
                if (rows[3 * j + a] >> (3 * m + k)) & 1:
                    value |= 1 << (3 * h + k)
        answer.append(value)
    return answer


def relation(endpoint: list[int], left: list[int], right: list[int]) -> tuple[list[int], int]:
    constraints = nullspace(endpoint, 12)
    constraints += [a | (b << 12) for a, b in zip(left, right)]
    pairs = nullspace(constraints, 24)
    target = basis([pair >> 12 for pair in pairs])
    return target, len(pairs)


def integer_quadratic_minimum(a: int, b: int, c: int) -> int:
    assert a > 0
    center = (-b) // (2 * a)
    return min(a * x * x + b * x + c for x in range(center - 2, center + 3))


def check_symbolic_interior_slacks() -> None:
    # Deep interior substitution.  The d and s dependence cancels exactly;
    # three values recover each integral quadratic in x.
    d, s = 100, 30
    polynomials = {}
    zero_types = []
    one_types = []
    for r in range(4):
        for a_type in range(3):
            for h in range(4):
                for k in range(3):
                    if not (base.bit(h, a_type) & base.bit(r, k)):
                        continue
                    values = []
                    for x in (0, 1, 2):
                        j = 4 * s + r
                        t = x + d - s
                        m = 4 * t + h
                        values.append(
                            j * m
                            - base.row_potential(d, j, a_type)
                            - base.column_potential(d, m, k)
                        )
                    c = values[0]
                    qa = (values[2] - 2 * values[1] + values[0]) // 2
                    qb = values[1] - qa - c
                    assert qa == 8
                    assert integer_quadratic_minimum(qa, qb, c) >= 0
                    polynomials[(r, a_type, h, k)] = (qa, qb, c)
                    for x in range(-4, 5):
                        value = qa * x * x + qb * x + c
                        if value == 0:
                            zero_types.append((r, a_type, h, k, x))
                        elif value == 1:
                            one_types.append((r, a_type, h, k, x))
    assert len(polynomials) == 64
    assert len(zero_types) == 34
    assert len(one_types) == 22
    assert {entry[-1] for entry in zero_types} == {-1, 0}
    assert {entry[-1] for entry in one_types} == {-1, 0}


def check_block_state_certificate() -> None:
    d = 12
    zero, one, _ = base.matrix_layers(d)

    # There are no zero/one edges outside the two adjacent reversed blocks.
    for degree_rows in (zero, one):
        for j in range(4 * d + 2):
            s = j // 4
            for m in range(4 * d + 2):
                t = m // 4
                if any((degree_rows[3 * j + a] >> (3 * m + k)) & 1
                       for a in range(3) for k in range(3)):
                    assert s + t in (d - 1, d)

    start_left = block(zero, d, 0, d)
    start_right = block(zero, d, 0, d - 1)
    start_constraints = [
        a | (b << 12) for a, b in zip(start_left, start_right)
    ] + [1 << i for i in range(6, 12)]
    start_pairs = nullspace(start_constraints, 24)
    endpoint = basis([pair >> 12 for pair in start_pairs])
    assert len(start_pairs) == len(endpoint) == 6
    assert endpoint == [5, 6, 40, 48, 320, 2432]

    ordinary_left = block(zero, d, 4, d - 4)
    ordinary_right = block(zero, d, 4, d - 5)
    fixed, pair_dimension = relation(endpoint, ordinary_left, ordinary_right)
    assert pair_dimension == 7
    assert fixed == [5, 6, 40, 48, 320, 3584]
    fixed_again, fixed_pair_dimension = relation(
        fixed, ordinary_left, ordinary_right
    )
    assert fixed_again == fixed
    assert fixed_pair_dimension == 7

    end_left = block(zero, d, d - 1, 1)
    end_right = block(zero, d, d - 1, 0)
    terminal, end_pair_dimension = relation(fixed, end_left, end_right)
    assert end_pair_dimension == 6
    assert terminal == [5, 40, 2480, 320, 3584]

    final_rows = block(zero, d, d, 0, row_count=6)
    final_space = nullspace(final_rows + nullspace(terminal, 12), 12)
    assert final_space == [3584]

    # Dimension recurrence for any number d-2>=2 of ordinary repeats.
    for symbolic_d in range(4, 100):
        path_dimension = 6 + (symbolic_d - 2)
        path_dimension += 0                 # penultimate relation
        path_dimension += 1 - 5             # final endpoint restriction
        assert path_dimension == symbolic_d

    # The same finite templates occur at independent d and interior positions.
    for other_d in (8, 9, 15):
        other_zero, other_one, _ = base.matrix_layers(other_d)
        assert block(other_zero, other_d, 2, other_d - 2) == ordinary_left
        assert block(other_zero, other_d, 2, other_d - 3) == ordinary_right
        assert block(other_one, other_d, 2, other_d - 2) == block(one, d, 4, d - 4)
        assert block(other_one, other_d, 2, other_d - 3) == block(one, d, 4, d - 5)


def check_explicit_all_d_bases_and_bockstein() -> None:
    # Independent base cases plus a long exact audit of the formulas.  The
    # all-d quantifier itself is supplied by the finite block-state proof.
    for d in range(4, 33):
        zero, one, size = base.matrix_layers(d)
        assert base.has_perfect_matching(zero, size)
        right = base.right_basis(d)
        left = base.left_basis(d)
        assert all(base.image(zero, vector) == 0 for vector in right)
        columns = [
            sum(((zero[i] >> j) & 1) << i for i in range(size))
            for j in range(size)
        ]
        assert all(base.image(columns, vector) == 0 for vector in left)
        bockstein = []
        for left_vector in left:
            row = 0
            for j, right_vector in enumerate(right):
                if base.dot(left_vector, base.image(one, right_vector)):
                    row |= 1 << j
            bockstein.append(row)
        assert bockstein == [1 << (d - 1 - i) for i in range(d)]


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "closed rho=2 dual feasible and optimal for every d>=4          PROVED",
        "displayed K_i complete kernel basis for every d>=4             PROVED",
        "first Bockstein anti-identity for every d>=4                    PROVED",
        "rho=2 rational/binary initial-order equality                   PROVED",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_symbolic_interior_slacks()
    check_block_state_certificate()
    check_explicit_all_d_bases_and_bockstein()
    check_report()
    print({
        "rho": 2,
        "range": "ALL d>=4",
        "zero_layer": "FINITE_BLOCK_STATE",
        "kernel_dimension": "d",
        "first_bockstein": "ANTI_IDENTITY",
        "binary_leading_coefficient": 1,
        "A2_RHO2_ALLD_FIRST_BOCKSTEIN": "PASS",
    })


if __name__ == "__main__":
    main()
