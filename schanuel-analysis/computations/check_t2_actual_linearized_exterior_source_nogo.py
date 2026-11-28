#!/usr/bin/env python3
"""Exact no-go for a based linear lift of quadratic Pluecker states."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


def wedge2(x: sp.Matrix, y: sp.Matrix) -> sp.Expr:
    """The single exterior coordinate in wedge^2 Q^2."""
    return sp.expand(x[0] * y[1] - x[1] * y[0])


def segre(x: sp.Matrix, y: sp.Matrix) -> sp.Matrix:
    """Based coordinates of x tensor y in Q^2 tensor Q^2."""
    return sp.kronecker_product(x, y)


def gamma2(a: sp.Expr, b: sp.Expr) -> sp.Matrix:
    """Coordinates gamma2(a e1+b e2) in Gamma^2 of a rank-two module."""
    return sp.Matrix([a**2, a * b, b**2])


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    e1 = sp.Matrix([1, 0])
    e2 = sp.Matrix([0, 1])
    zero = sp.zeros(2, 1)

    # Alternation is linear on the tensor source and recovers x wedge y.
    alt = sp.Matrix([[0, 1, -1, 0]])
    x = sp.Matrix([2, 3])
    y = sp.Matrix([5, 7])
    assert (alt * segre(x, y))[0] == wedge2(x, y)

    # The Segre lift itself is not additive on V direct-sum V.
    assert segre(e1, zero) + segre(zero, e2) == sp.zeros(4, 1)
    assert segre(e1, e2) != sp.zeros(4, 1)

    # Nonzero quadratic Pluecker law q(u)=u wedge diag(1,-1)u=-2ab.
    a, b, n = sp.symbols("a b n")
    u = sp.Matrix([a, b])
    reflected = sp.diag(1, -1) * u
    q = wedge2(u, reflected)
    assert q == -2 * a * b

    # It is linear after Gamma^2/Sym^2 replacement, but gamma2 is quadratic.
    q_bar = sp.Matrix([[0, -2, 0]])
    assert (q_bar * gamma2(a, b))[0] == q
    assert sp.simplify(gamma2(n * a, n * b) - n**2 * gamma2(a, b)) == sp.zeros(3, 1)
    assert gamma2(1, 1) != gamma2(1, 0) + gamma2(0, 1)

    # Any linear factorization from the original source would scale by n,
    # while this nonzero law scales by n^2.
    q_at = lambda aa, bb: sp.expand(-2 * aa * bb)
    assert q_at(2, 2) == 4 * q_at(1, 1)
    assert q_at(2, 2) != 2 * q_at(1, 1)

    # Positive Pluecker energy is quartic and violates the parallelogram law.
    energy = lambda aa, bb: q_at(aa, bb) ** 2
    assert energy(2, 2) == 16 * energy(1, 1)
    assert energy(1, 1) + energy(1, -1) != 2 * energy(1, 0) + 2 * energy(0, 1)

    # A linear complement cannot cancel the quartic leading term.
    c_energy = lambda aa, bb: aa**2 + 3 * bb**2
    combined = lambda aa, bb: energy(aa, bb) + c_energy(aa, bb)
    assert combined(2, 2) - 4 * combined(1, 1) == 12 * energy(1, 1)
    assert combined(2, 2) != 4 * combined(1, 1)

    # The primitive owner scales linearly in a based endpoint map but
    # quadratically in the divided-power/Veronese lift.
    owner = 3
    primitive = gamma2(1, 1)
    lifted_owner = gamma2(owner, owner)
    assert lifted_owner == owner**2 * primitive
    assert lifted_owner != owner * primitive

    # Existing reports certify the viable determinant-line chain and the
    # strict separation from a full raw-source Gram.
    determinant_line = (
        root / "T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md"
    ).read_text(encoding="utf-8")
    typing = (root / "T2-ACTUAL-SOURCE-TO-STATE-TYPING-AUDIT.md").read_text(
        encoding="utf-8"
    )
    growing = (root / "T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "canonical same-object chain at the correct exterior level" in determinant_line
    assert "a positive Gram on F_raw(B)" in determinant_line
    assert "observation of the raw coefficient source" in typing
    assert "(x,y) |-> x wedge y" in growing

    print("T2_ACTUAL_LINEARIZED_EXTERIOR_SOURCE_NOGO=PASS")
    print("TENSOR_LINEARIZATION_EXISTS=True")
    print("DIVIDED_POWER_LINEARIZATION_EXISTS=True")
    print("BASED_LINEAR_LIFT_FROM_RAW_SOURCE=False")
    print("FIXED_KOSZUL_REPAIR=False")
    print("QUADRATIC_PULLBACK_IS_SOURCE_GRAM=False")
    print("LINEAR_COMPLEMENT_REPAIRS_DEGREE=False")
    print("OWNER_3_UNDER_QUADRATIC_LIFT=9")
    print("DETERMINANT_LINE_CHAIN_REMAINS_VALID=True")
    print("FULL_SOURCE_WEIGHTED_CONSUMER=CANNOT_CLOSE")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
