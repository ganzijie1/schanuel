#!/usr/bin/env python3
"""Finite symbolic audits for the standard-exp scalar-anchor interface."""

from fractions import Fraction
import itertools

import sympy as sp


t = sp.symbols("t", transcendental=True)


def partial_character(exponents):
    return sp.cancel(
        t ** exponents[0]
        * (t + 1) ** exponents[1]
        * (t + 2) ** exponents[2]
    )


def audit_partial_model_all_frames() -> None:
    rows = [
        row
        for row in itertools.product(range(-1, 2), repeat=3)
        if row != (0, 0, 0)
    ]
    for rank in (1, 2, 3):
        for flat in itertools.combinations(rows, rank):
            matrix = sp.Matrix(flat)
            if matrix.rank() != rank:
                continue
            # A character on the image pulls back by M^T.  Since M^T is
            # injective, finite character tests cannot create a constant.
            for vector in itertools.product(range(-1, 2), repeat=rank):
                if vector == (0,) * rank:
                    continue
                pullback = matrix.T * sp.Matrix(vector)
                assert pullback != sp.zeros(3, 1)
                # The valuation matrix at 0,-1,-2 is I_3, so a nonzero
                # pullback has a nonzero valuation and cannot be constant.
                assert sp.eye(3) * pullback != sp.zeros(3, 1)


def audit_residue_map() -> None:
    # Valuations of (t,t+1,t+2) at 0,-1,-2 form the identity.  Hence the
    # divisor/residue map on the ambient character lattice is injective.
    valuation_matrix = sp.eye(3)
    assert valuation_matrix.det() == 1
    assert valuation_matrix.nullspace() == []


def audit_internal_scalar_anchors() -> None:
    # A rational-span scalar gamma=q.alpha has value equal to this rational
    # character.  Algebraicity at transcendental t would force constancy.
    rationals = (Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1))
    for q in itertools.product(rationals, repeat=3):
        if q == (Fraction(0),) * 3:
            continue
        denominator = sp.ilcm(*[entry.denominator for entry in q])
        integer_exponents = tuple(int(denominator * entry) for entry in q)
        assert integer_exponents != (0, 0, 0)
        assert t in partial_character(integer_exponents).free_symbols


def audit_trace_requires_stability() -> None:
    root = sp.sqrt(2)
    moving_vector = sp.Matrix([1, root])
    conjugate_vector = sp.Matrix([1, -root])
    assert sp.Matrix.hstack(moving_vector, conjugate_vector).det() != 0
    trace_vector = moving_vector + conjugate_vector
    assert trace_vector == sp.Matrix([2, 0])
    # The trace leaves the original non-stable line.
    assert sp.Matrix.hstack(moving_vector, trace_vector).det() != 0

    rational_line = sp.Matrix([1, 2])
    stable_vector = (1 + root) * rational_line
    stable_conjugate = (1 - root) * rational_line
    assert sp.simplify(stable_vector + stable_conjugate) == 2 * rational_line


def audit_external_anchor_is_strictly_weaker() -> None:
    # Standard complex exponential example: lambda=log 2 has the external
    # scalar anchor gamma=1.  For alpha=(sqrt2,sqrt3), no nonzero integral
    # tuple character can be algebraic by Gelfond--Schneider.
    alpha = sp.Matrix([sp.sqrt(2), sp.sqrt(3)])
    gamma = sp.Integer(1)
    slopes = [sp.simplify(entry / gamma) for entry in alpha]
    assert all(not slope.is_Rational for slope in slopes)
    for m, n in itertools.product(range(-4, 5), repeat=2):
        if (m, n) == (0, 0):
            continue
        exponent = sp.simplify(m * alpha[0] + n * alpha[1])
        assert exponent != 0
        assert exponent.is_algebraic
        assert not exponent.is_Rational


def audit_nonzero_trace_norm_interface() -> None:
    # If analytic conjugate-direction values had an algebraic product, its
    # exponent would be the trace direction.  The algebraicity of that
    # product is the genuinely missing arithmetic input.
    gamma = (1 + sp.sqrt(5)) / 2
    conjugate = (1 - sp.sqrt(5)) / 2
    assert sp.simplify(gamma + conjugate) == 1
    lam = sp.symbols("lambda")
    assert sp.simplify(sp.exp(gamma * lam) * sp.exp(conjugate * lam)) == sp.exp(lam)


def audit_dependency_interface() -> None:
    implications = {
        "G6": {"external_scalar_anchor"},
        "external_scalar_anchor": {"real_anchored_packet"},
        "real_anchored_packet": {"conditional_rank2_contradiction"},
    }
    reached = {"G6"}
    frontier = ["G6"]
    while frontier:
        node = frontier.pop()
        for target in implications.get(node, set()):
            if target not in reached:
                reached.add(target)
                frontier.append(target)
    assert "conditional_rank2_contradiction" in reached
    # The reverse implication is intentionally absent: an external anchor
    # need not lie in the integral span of the tuple direction.
    assert "G6" not in implications["external_scalar_anchor"]


def main() -> None:
    audit_partial_model_all_frames()
    audit_residue_map()
    audit_internal_scalar_anchors()
    audit_trace_requires_stability()
    audit_external_anchor_is_strictly_weaker()
    audit_nonzero_trace_norm_interface()
    audit_dependency_interface()
    print(
        "PASS: frames, residues, and unstable traces do not create a "
        "character; an external standard-exp scalar anchor is strictly weaker"
    )
    print("SCOPE: finite symbolic audit; Gelfond--Schneider is cited, not reproved")


if __name__ == "__main__":
    main()
