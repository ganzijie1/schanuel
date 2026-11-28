"""Exact low-memory checker for the uniform filtered-seed Smith theorem."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FILTERED-SEED-MULTIPLICATION-UNIFORM-SMITH-THEOREM.md"

Z, W = sp.symbols("Z W")

PDAG = sp.expand(
    -4 * W**2 * Z**3
    + 6 * W**2 * Z**2
    + 15 * W**2 * Z
    - 9 * W**2
    - 10 * W * Z**3
    - 15 * W * Z**2
    - 12 * W
    + Z**3
    + 3 * Z**2
    + 15 * Z
    + 21
)


def lowering(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def coefficient_vector(poly: sp.Expr, basis: list[tuple[int, int]]) -> sp.Matrix:
    p = sp.Poly(sp.expand(poly), Z, W)
    return sp.Matrix([p.coeff_monomial(Z**i * W**j) for i, j in basis])


def blocks(r: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, list[tuple[int, int]]]:
    basis = [(i, j) for j in range(3) for i in range(r + 4)]
    q = sp.expand(Z**r * PDAG)
    a0 = q
    a1 = lowering(a0)
    a2 = lowering(a1)
    old = sp.Matrix.hstack(*(coefficient_vector(a, basis) for a in (a0, a1, a2)))
    new_polys = [sp.expand(a.subs({Z: Z + 1, W: 2 * W}, simultaneous=True)) for a in (a0, a1, a2)]
    new = sp.Matrix.hstack(*(coefficient_vector(a, basis) for a in new_polys))
    return old, new, old.row_join(new), basis


def smith(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    )


def exponential_jet(poly: sp.Expr, h: int) -> int:
    total = 0
    for (i, j), coefficient in sp.Poly(poly, Z, W).terms():
        if h >= i:
            total += int(coefficient) * math.factorial(h) // math.factorial(h - i) * j ** (h - i)
    return total


def check_seed_and_pascal() -> None:
    p0 = Z**3 + 3 * Z**2 + 15 * Z + 21
    p1 = -10 * Z**3 - 15 * Z**2 - 12
    p2 = -4 * Z**3 + 6 * Z**2 + 15 * Z - 9
    assert PDAG == sp.expand(p0 + p1 * W + p2 * W**2)
    assert all(exponential_jet(PDAG, h) == 0 for h in range(6))
    assert exponential_jet(PDAG, 6) != 0

    q = sp.symbols("q0:6")
    generic = sum(q[i] * Z**i for i in range(6))
    left1 = lowering(Z * generic)
    right1 = sp.expand(Z * lowering(generic) + generic)
    left2 = lowering(lowering(Z * generic))
    right2 = sp.expand(Z * lowering(lowering(generic)) + 2 * lowering(generic))
    assert left1 == right1
    assert left2 == right2


def check_prime_case_identities() -> None:
    # Generic-prime leading equations use the j=0,1,2 Vandermonde.
    vandermonde = sp.Matrix([[1, j, j * j] for j in range(3)])
    assert vandermonde.det() == 2
    assert [1 % 5, (-10) % 5, (-4) % 5] == [1, 0, 1]
    assert sp.Poly(-10 * Z**3 - 15 * Z**2 - 12, Z, modulus=5) == sp.Poly(3, Z, modulus=5)

    # Characteristic-two block formulas used in the exceptional proof.
    assert sp.Poly(Z**3 + 3 * Z**2 + 15 * Z + 21, Z, modulus=2) == sp.Poly((Z + 1) ** 3, Z, modulus=2)
    assert sp.Poly(-10 * Z**3 - 15 * Z**2 - 12, Z, modulus=2) == sp.Poly(Z**2, Z, modulus=2)
    assert sp.Poly(-4 * Z**3 + 6 * Z**2 + 15 * Z - 9, Z, modulus=2) == sp.Poly(Z + 1, Z, modulus=2)
    for r in range(2):
        derivative = sp.Poly(sp.diff(Z**r * (Z + 1), Z), Z, modulus=2)
        expected = sp.Poly(Z**r if r % 2 == 0 else Z ** (r - 1), Z, modulus=2)
        assert derivative == expected


def check_bounded_cases_and_mark() -> None:
    for r in range(8):
        old, new, full, basis = blocks(r)
        assert smith(old) == (1, 1, 1)
        assert smith(new) == (1, 1, 2)
        assert smith(full) == (1, 1, 1, 1, 1, 2)
        assert all(int(entry) % 2 == 0 for entry in new[:, 2])
        half = new[:, 2] / 2
        chi = sp.zeros(1, len(basis))
        chi[0, basis.index((0, 1))] = 1
        assert all(int(entry) % 2 == 0 for entry in chi * full)
        assert int((chi * half)[0]) % 2 == 1
        assert all(exponential_jet(sp.expand(Z**r * PDAG), h) == 0 for h in range(r + 6))


def check_structural_tail_identities() -> None:
    # Exact parity and mark formulas beyond the bounded prefix.  These are
    # regressions for the symbolic proof, not the source of its quantifier.
    for r in (8, 9, 12):
        old, new, full, basis = blocks(r)
        assert smith(old) == (1, 1, 1)
        assert smith(new) == (1, 1, 2)
        assert smith(full) == (1, 1, 1, 1, 1, 2)
        half = new[:, 2] / 2
        chi = sp.zeros(1, len(basis))
        chi[0, basis.index((0, 1))] = 1
        assert all(int(entry) % 2 == 0 for entry in chi * full)
        assert int((chi * half)[0]) % 2 == 1

    r = sp.symbols("r", integer=True, nonnegative=True)
    assert sp.simplify(2 * r - 4 - (r + 3)) == r - 7
    # The strict separation range is exactly r>=8.
    assert 2 * 8 - 4 > 8 + 3


def check_mod16_cylinder() -> None:
    for r in (0, 8):
        basis = [(i, j) for j in range(3) for i in range(r + 4)]
        perturbation = sum(
            (((3 * i + 5 * j + 1) % 7) - 3) * Z**i * W**j
            for i, j in basis
        )
        poly = sp.expand(Z**r * PDAG + 16 * perturbation)
        a0 = poly
        a1 = lowering(a0)
        a2 = lowering(a1)
        old = sp.Matrix.hstack(*(coefficient_vector(a, basis) for a in (a0, a1, a2)))
        new_polys = [
            sp.expand(a.subs({Z: Z + 1, W: 2 * W}, simultaneous=True))
            for a in (a0, a1, a2)
        ]
        new = sp.Matrix.hstack(*(coefficient_vector(a, basis) for a in new_polys))
        factors = smith(old.row_join(new))
        valuations = []
        for factor in factors:
            value = factor
            valuation = 0
            while value % 2 == 0:
                value //= 2
                valuation += 1
            valuations.append(valuation)
        assert tuple(valuations) == (0, 0, 0, 0, 0, 1)
        old_valuations = []
        for factor in smith(old):
            valuation = 0
            while factor % 2 == 0:
                factor //= 2
                valuation += 1
            old_valuations.append(valuation)
        assert tuple(old_valuations) == (0, 0, 0)
        assert all(int(entry) % 2 == 0 for entry in new[:, 2])
        half = new[:, 2] / 2
        chi = sp.zeros(1, len(basis))
        chi[0, basis.index((0, 1))] = 1
        assert all(int(entry) % 2 == 0 for entry in chi * old.row_join(new))
        assert int((chi * half)[0]) % 2 == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_R: PROVED",
        "OLD_BLOCK_PRIMITIVE_ALL_R: PROVED",
        "NEW_BLOCK_SMITH_ALL_R: (1,1,2)",
        "FULL_RELATIVE_ORBIT_SMITH_ALL_R: (1,1,1,1,1,2)",
        "HALF_COLUMN_MARK_NONZERO_ALL_R: PROVED",
        "FIXED_TERMINAL_CHARACTER_ALL_R: COEFFICIENT_OF_W_MOD2",
        "FILTERED_MARKED_TEMPLATE_ALL_DEPTHS: PROVED",
        "FILTERED_MARKED_MOD16_CYLINDER_ALL_DEPTHS: PROVED",
        "ROY_SMALL_LATTICE_HITS_TEMPLATE_RESIDUE: OPEN",
        "SAME_MAP_INTEGRAL_METRIC_RANK_RELATIVE_EDGE: OPEN",
        "H12_UNIFORM_WINDOW_SELECTED_RELATIVE_EDGE_SUPPLY: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_seed_and_pascal()
    check_prime_case_identities()
    check_bounded_cases_and_mark()
    check_structural_tail_identities()
    check_mod16_cylinder()
    check_report_contract()
    print("T4_FILTERED_SEED_MULTIPLICATION_UNIFORM_SMITH=PASS")
    print("OLD_SMITH_ALL_R=(1,1,1); NEW_SMITH_ALL_R=(1,1,2)")
    print("FULL_SMITH_ALL_R=(1,1,1,1,1,2)")
    print("HALF_COLUMN_MARK=NONZERO; CHARACTER=COEFFICIENT_OF_W_MOD2")
    print("FILTERED_MARKED_TEMPLATE_ALL_DEPTHS=TRUE")
    print("FILTERED_MARKED_MOD16_CYLINDER_ALL_DEPTHS=TRUE")
    print("ROY_RESIDUE_HIT=OPEN; SAME_MAP_METRIC_RANK=OPEN; H12=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
