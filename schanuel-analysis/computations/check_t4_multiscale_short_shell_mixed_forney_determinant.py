"""Exact checks for the mixed-window Forney determinant certificate."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTISCALE-SHORT-SHELL-MIXED-FORNEY-DETERMINANT-AUDIT.md"


def falling(h: int, i: int) -> int:
    if i > h:
        return 0
    value = 1
    for a in range(i):
        value *= h - a
    return value


def jet_matrix(m: int, width: int, order: int) -> sp.Matrix:
    return sp.Matrix([
        [falling(h, i) * (j ** (h - i) if h >= i else 0)
         for i in range(m) for j in range(width)]
        for h in range(order)
    ])


def coefficient_row(polys: tuple[sp.Expr, ...], width: int,
                    x: sp.Symbol) -> sp.Matrix:
    return sp.Matrix([sp.expand(p).coeff(x, j)
                      for p in polys for j in range(width)])


def shifted(v: sp.Matrix, m: int, local_width: int,
            global_width: int, amount: int) -> sp.Matrix:
    out = sp.zeros(m * global_width, 1)
    for i in range(m):
        for j in range(local_width):
            out[i * global_width + amount + j] = v[i * local_width + j]
    return out


def exhaustive_shell(m: int, width: int, order: int,
                     squared_radius: int) -> set[tuple[int, ...]]:
    J = jet_matrix(m, width, order)
    bound = int(squared_radius**0.5)
    shell: set[tuple[int, ...]] = set()
    for values in product(range(-bound, bound + 1), repeat=m * width):
        if not any(values) or sum(a * a for a in values) > squared_radius:
            continue
        if J * sp.Matrix(values) == sp.zeros(order, 1):
            shell.add(values)
    return shell


def check_mixed_certificate() -> None:
    x = sp.symbols("x")
    u1 = (2 * (x - 1), -(x + 1))
    u2 = (x**2 - 1, -(x**2 + 1))
    U = sp.Matrix([list(u1), list(u2)])
    assert sp.factor(U.det()) == -(x - 1)**3
    assert [max(sp.degree(p, x) for p in row) for row in (u1, u2)] == [1, 2]

    v1 = coefficient_row(u1, 2, x)
    v2 = coefficient_row(u2, 3, x)
    assert tuple(v1) == (-2, 2, -1, -1)
    assert tuple(v2) == (-1, 0, 1, -1, 0, -1)
    assert (v1.T * v1)[0] == 10
    assert (v2.T * v2)[0] == 4
    assert jet_matrix(2, 2, 3) * v1 == sp.zeros(3, 1)
    assert jet_matrix(2, 3, 3) * v2 == sp.zeros(3, 1)

    shell1 = exhaustive_shell(2, 2, 3, 10)
    shell2 = exhaustive_shell(2, 3, 3, 4)
    assert shell1 == {tuple(v1), tuple(-v1)}
    assert shell2 == {tuple(v2), tuple(-v2)}

    global_width = 6
    shifts1 = [shifted(v1, 2, 2, global_width, a)
               for a in range(global_width - 1)]
    shifts2 = [shifted(v2, 2, 3, global_width, a)
               for a in range(global_width - 2)]
    M1 = sp.Matrix.hstack(*shifts1)
    M2 = sp.Matrix.hstack(*shifts2)
    mixed = M1.row_join(M2)
    assert M1.rank() == 5
    assert M2.rank() == 4
    assert mixed.rank() == 9
    assert mixed.cols == 2 * global_width - 3
    assert jet_matrix(2, global_width, 3) * mixed == sp.zeros(3, mixed.cols)


def check_degree_count_symbolically() -> None:
    # The active identity behind the finite boundary count.
    m, T = sp.symbols("m T", integer=True, positive=True)
    W = sp.symbols("W", integer=True, positive=True)
    nus = sp.symbols("nu0:4", integer=True, nonnegative=True)
    assert sp.expand(sum(W - nu for nu in nus) - (4 * W - sum(nus))) == 0
    # In the example, the number is exactly mW-T.
    assert (6 - 1) + (6 - 2) == 2 * 6 - 3


def check_failure_certificates() -> None:
    x = sp.symbols("x")
    u1 = sp.Matrix([[2 * (x - 1), -(x + 1)]])
    u2 = sp.Matrix([[x**2 - 1, -(x**2 + 1)]])
    generic_dual = sp.Matrix([x + 1, 2 * (x - 1)])
    assert sp.expand((u1 * generic_dual)[0]) == 0

    offpoint = ((x + 1) * u1).col_join(u2)
    assert sp.expand(offpoint.det() + (x + 1) * (x - 1)**3) == 0
    assert offpoint.subs(x, -1).rank() < 2

    excess_origin = ((x - 1) * u1).col_join(u2)
    assert sp.expand(excess_origin.det() + (x - 1)**4) == 0


def check_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MIXED_FORNEY_DETERMINANT_IMPLIES_FULL_MODULE:        PROVED",
        "FINITE_LEGAL_SHIFTS_FORM_KERNEL_BASIS:               PROVED",
        "LITERAL_M2_T3_MIXED_DETERMINANT:                     -(x-1)^3",
        "LITERAL_SIX_NODE_MIXED_SHIFT_RANK:                   9",
        "ACTIVE_EXP_N_MIXED_FORNEY_CERTIFICATE:               OPEN",
        "FAILURE_REDUCES_TO_GENERIC_OFFPOINT_TADIC_INFINITY:  PROVED",
        "JET_KERNEL_MAXIMUM_PROJECTED_SLOPE:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_mixed_certificate()
    check_degree_count_symbolically()
    check_failure_certificates()
    check_markers()
    print("T4_MULTISCALE_SHORT_SHELL_MIXED_FORNEY_DETERMINANT=PASS")
    print("LITERAL_M2_T3_MIXED_SHIFT_RANK=9")
    print("ACTIVE_EXP_N_MIXED_FORNEY_CERTIFICATE=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
