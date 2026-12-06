#!/usr/bin/env python3
"""Exact audits for Note 1601's rational multipoint ledger."""

from math import comb
import sympy as sp


def check_shared_rank_and_defect() -> None:
    for n in range(1, 9):
        for qs in [
            [sp.Rational(1)],
            [sp.Rational(1), sp.Rational(2)],
            [sp.Rational(-2, 3), sp.Rational(5, 7), sp.Rational(11, 4)],
        ]:
            coefficient_matrix = sp.kronecker_product(sp.Matrix(qs), sp.eye(n))
            assert coefficient_matrix.rank() == n
            shared_dimension = n - 1
            assert shared_dimension - coefficient_matrix.rank() == -1


def check_product_ledger() -> None:
    for n in range(1, 10):
        for copies in range(1, 8):
            diagonal_dimension = n - 1
            diagonal_rank = n
            assert diagonal_dimension - diagonal_rank == -1
            for constant_rank in range(n + 1):
                variable_rank = n - constant_rank
                product_dimension = copies * (n - 1)
                product_rank = copies * variable_rank + constant_rank
                product_defect = product_dimension - product_rank
                assert product_defect == copies * (constant_rank - 1) - constant_rank
                if constant_rank == 0:
                    assert product_defect == -copies


def check_transported_equation_cancellation() -> None:
    q, x, z = sp.symbols("q x z", nonzero=True)
    X, Z = sp.symbols("X Z")
    f = X**3 + X**2 * Z + 2 * X * Z**2 + 5 * Z + 7
    transported = f.subs({X: X / q, Z: Z / q}, simultaneous=True)
    selected = sp.expand(transported.subs({X: q * x, Z: q * z}, simultaneous=True))
    original = f.subs({X: x, Z: z}, simultaneous=True)
    assert sp.simplify(selected - original) == 0
    assert sp.simplify(sp.diff(selected, q)) == 0

    # A fixed equation has the radial derivative instead; it need not vanish.
    fixed_along_orbit = f.subs({X: q * x, Z: q * z}, simultaneous=True)
    radial = sp.diff(fixed_along_orbit, q).subs(q, 1)
    expected = (x * sp.diff(f, X) + z * sp.diff(f, Z)).subs(
        {X: x, Z: z}, simultaneous=True
    )
    assert sp.expand(radial - expected) == 0
    assert radial != 0


def check_collision_lengths() -> None:
    # Model A=k[t]/(t^ell).  Tensor powers have ell^N standard monomials;
    # S_N-invariants are indexed by multisets of N exponents in [0,ell-1].
    for ell in range(1, 9):
        for copies in range(1, 8):
            tensor_length = ell**copies
            invariant_dimension = comb(ell + copies - 1, copies)
            assert 1 <= invariant_dimension <= tensor_length
            if ell == 1:
                assert tensor_length == invariant_dimension == 1


def check_ax_envelope_threshold() -> None:
    for n in range(1, 40):
        curve_dimension = 1
        rank_mod_constants = n
        ax_lower_bound = rank_mod_constants + curve_dimension
        assert ax_lower_bound == n + 1
        for proposed_envelope_dimension in range(0, n + 1):
            assert proposed_envelope_dimension < ax_lower_bound


def main() -> None:
    check_shared_rank_and_defect()
    check_product_ledger()
    check_transported_equation_cancellation()
    check_collision_lengths()
    check_ax_envelope_threshold()
    print("rational multipoint configuration checks: PASS")


if __name__ == "__main__":
    main()
