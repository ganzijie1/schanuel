"""Exact checks for the Smith Fourier major/minor arc audit."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMITH-FOURIER-MAJOR-MINOR-ARC-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "JET_WRAPPED_ENERGY_EQUALS_DERIVATIVE_DISTANCE:       PROVED",
        "TRUE_PERIOD_LATTICE_EQUALS_H_DUAL:                   PROVED",
        "TRUE_PERIODS_ON_QUOTIENT_TORUS:                      ONE",
        "SMITH_FACTOR_REMOVES_ALL_EXACT_PERIOD_COPIES:        PROVED",
        "SECONDARY_CENTERS_INDEXED_BY_L_DUAL_MOD_L:           PROVED",
        "SECONDARY_CLASS_SHEET_FLOOR_EQUALS_SHORTEST_COSET_NORM: PROVED",
        "SMITH_FACTOR_CONTROLS_SECONDARY_FLOORS:              FALSE",
        "ACTIVE_MINOR_ARC_BOUND_FROM_BOUNDARY_BLOCKS:          OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def falling(a: int, i: int) -> int:
    if i > a:
        return 0
    return factorial(a) // factorial(a - i)


def jet_matrix(A: int, W: int, T: int) -> sp.Matrix:
    return sp.Matrix(
        T,
        (A + 1) * W,
        lambda a, c: falling(a, c % (A + 1))
        * (c // (A + 1)) ** (a - c % (A + 1))
        if a >= c % (A + 1)
        else 0,
    )


def gcd_maximal_minors(matrix: sp.Matrix) -> int:
    value = 0
    for cols in combinations(range(matrix.cols), matrix.rows):
        value = gcd(value, abs(int(matrix[:, cols].det())))
    return value


def frac_mod_one(x: sp.Rational) -> sp.Rational:
    return x - sp.floor(x)


def center_mod_period(jet: sp.Matrix, z: sp.Matrix) -> tuple[sp.Rational, ...]:
    # The six-center example has H^dual=Z^T, so reduction coordinatewise is exact.
    tau = (jet * jet.T).inv() * jet * z
    return tuple(frac_mod_one(sp.Rational(x)) for x in tau)


def wrapped_energy(jet: sp.Matrix, t: sp.Matrix, radius: int = 4) -> sp.Rational:
    y = jet.T * t
    choices = []
    for value in y:
        base = int(sp.floor(value))
        choices.append(range(base - radius, base + radius + 1))
    best = None
    for zz in product(*choices):
        delta = y - sp.Matrix(zz)
        value = sp.Rational((delta.T * delta)[0])
        best = value if best is None or value < best else best
    assert best is not None
    return best


def primitive_rank_one_kernel(jet: sp.Matrix) -> sp.Matrix:
    basis = jet.nullspace()
    assert len(basis) == 1
    v = basis[0]
    den = sp.ilcm(*[sp.denom(x) for x in v])
    entries = [int(x * den) for x in v]
    content = reduce(gcd, (abs(x) for x in entries))
    entries = [x // content for x in entries]
    for x in entries:
        if x:
            if x < 0:
                entries = [-y for y in entries]
            break
    return sp.Matrix(entries)


def check_derivative_energy_identity() -> None:
    A, W, T = 2, 3, 4
    jet = jet_matrix(A, W, T)
    t = sp.Matrix([sp.Rational(1, 7), sp.Rational(2, 5), -sp.Rational(1, 3), sp.Rational(3, 8)])
    p = sum((t[a] * sp.Symbol("X") ** a for a in range(T)), sp.Integer(0))
    direct = []
    for j in range(W):
        for i in range(A + 1):
            direct.append(sp.diff(p, sp.Symbol("X"), i).subs(sp.Symbol("X"), j))
    assert sp.Matrix(direct) == jet.T * t


def check_six_center_model() -> None:
    jet = jet_matrix(A=0, W=3, T=2)
    assert jet == sp.Matrix([[1, 1, 1], [0, 1, 2]])
    assert gcd_maximal_minors(jet) == 1
    v = primitive_rank_one_kernel(jet)
    assert tuple(v) == (1, -2, 1)
    gram = int((v.T * v)[0])
    assert gram == 6

    center_set: set[tuple[sp.Rational, ...]] = set()
    class_floors: dict[tuple[sp.Rational, ...], sp.Rational] = {}
    G = jet * jet.T
    P_L = sp.eye(3) - jet.T * G.inv() * jet
    for zz in product(range(-6, 7), repeat=3):
        z = sp.Matrix(zz)
        center = center_mod_period(jet, z)
        center_set.add(center)
        sheet_floor = sp.Rational((z.T * P_L * z)[0])
        class_floors[center] = min(class_floors.get(center, sheet_floor), sheet_floor)
    centers = {
        center: wrapped_energy(jet, sp.Matrix(center), radius=2)
        for center in center_set
    }
    assert len(centers) == 6
    assert sorted(class_floors.values()) == sorted(
        sp.Rational(min(k, 6 - k) ** 2, 6) for k in range(6)
    )
    assert sorted(centers.values()) == [
        sp.Rational(0), sp.Rational(1, 6), sp.Rational(1, 6),
        sp.Rational(1, 3), sp.Rational(1, 3), sp.Rational(1, 2),
    ]

    # On a denominator-six grid, zero energy occurs only at the true period.
    zeroes = []
    for a, b in product(range(6), repeat=2):
        t = sp.Matrix([sp.Rational(a, 6), sp.Rational(b, 6)])
        if wrapped_energy(jet, t, radius=2) == 0:
            zeroes.append((a, b))
    assert zeroes == [(0, 0)]

    # Exact completed square for one integer lift z.
    z = sp.Matrix([1, 0, 0])
    tau = G.inv() * jet * z
    r = P_L * z
    t = sp.Matrix([sp.Rational(2, 7), -sp.Rational(1, 5)])
    lhs = ((jet.T * t - z).T * (jet.T * t - z))[0]
    rhs = ((t - tau).T * G * (t - tau))[0] + (r.T * r)[0]
    assert sp.simplify(lhs - rhs) == 0
    assert sp.simplify((r.T * r)[0] - sp.Rational(1, 6)) == 0


def check_pade_secondary_center() -> None:
    for A in range(1, 6):
        jet = jet_matrix(A=A, W=2, T=2 * A + 1)
        v = primitive_rank_one_kernel(jet)
        assert max(abs(int(x)) for x in v) == factorial(A) * sp.binomial(2 * A, A)
        norm2 = int((v.T * v)[0])
        unit_index = next(k for k, x in enumerate(v) if abs(int(x)) == 1)
        z = sp.zeros(jet.cols, 1)
        z[unit_index] = 1 if v[unit_index] > 0 else -1
        G = jet * jet.T
        P_L = sp.eye(jet.cols) - jet.T * G.inv() * jet
        r = sp.simplify(P_L * z)
        assert r == v / norm2
        assert sp.simplify((r.T * r)[0] - sp.Rational(1, norm2)) == 0


def check_active_exponents() -> None:
    A = Fraction(6, 5)
    W = Fraction(11, 20)
    T = Fraction(27, 20)
    D = A + W
    log_covol = 2 * T
    log_sigma = log_covol - D
    assert D == Fraction(7, 4)
    assert log_covol == Fraction(27, 10)
    assert log_sigma == Fraction(19, 20)


def main() -> None:
    require_markers()
    check_derivative_energy_identity()
    check_six_center_model()
    check_pade_secondary_center()
    check_active_exponents()
    print("PASS: Smith exact periods and discriminant secondary arcs are separated")


if __name__ == "__main__":
    main()
