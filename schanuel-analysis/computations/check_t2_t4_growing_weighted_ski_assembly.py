#!/usr/bin/env python3
"""Exact audit of the growing weighted-SKI assembly boundary.

PASS proves the linear-algebra statements and checks the finite q=2 raw
pullback.  It does not construct the missing linearized exterior provider.
"""

from math import ceil
from pathlib import Path

import sympy as sp

from check_t2_t4_weighted_ski_pullback_cross_terms import raw_window


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md"


def exact_assembly_and_cross_formula() -> None:
    # A nontrivial two-fibre assembly with a one-dimensional invisible kernel.
    r = sp.Matrix([[2, 1], [1, 1]])
    h0 = sp.Matrix([[3, 1], [1, 2]])
    h1 = sp.Matrix([[5, 2], [2, 4]])
    assembly = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.eye(2), sp.zeros(2), sp.zeros(2, 1)),
        sp.Matrix.hstack(r, sp.eye(2), sp.zeros(2, 1)),
    )
    complement = sp.Matrix([[0, 0, 0, 0, 1]])
    gram = assembly.T * sp.diag(h0, h1) * assembly + complement.T * complement
    assert assembly.rank() == 4
    assert sp.Matrix.vstack(assembly, complement).rank() == 5
    assert gram.is_positive_definite

    # Exact SKI constrained Schur formula on an independent rational example.
    alpha = sp.Integer(17)
    cross = sp.Matrix([[2, -1, 3]])
    bulk = sp.Matrix([[5, 1, 0], [1, 4, 1], [0, 1, 6]])
    full_gram = sp.Matrix.vstack(
        sp.Matrix.hstack(sp.Matrix([[alpha]]), cross),
        sp.Matrix.hstack(cross.T, bulk),
    )
    assert full_gram.is_positive_definite
    boundary = sp.Matrix([[1, 1, 0], [0, 1, 1]])
    kernel = sp.Matrix.hstack(*boundary.nullspace())
    quotient = sp.factor(
        alpha
        - (cross * kernel
           * (kernel.T * bulk * kernel).inv()
           * kernel.T * cross.T)[0]
    )
    t = sp.symbols("t", real=True)
    vector = sp.Matrix.vstack(sp.Matrix([[1]]), kernel * t)
    direct = sp.expand((vector.T * full_gram * vector)[0])
    optimum = sp.solve(sp.diff(direct, t), t)[0]
    assert sp.factor(direct.subs(t, optimum)) == quotient
    full_schur = sp.factor(alpha - (cross * bulk.inv() * cross.T)[0])
    assert 0 < full_schur <= quotient <= alpha


def pluecker_linearity_nogo() -> None:
    # If a linear L on X+X agrees with wedge on the coordinate axes, both
    # axis restrictions vanish, so L itself vanishes.  An independent pair
    # has nonzero wedge coordinate, giving the contradiction.
    e1 = sp.Matrix([1, 0])
    e2 = sp.Matrix([0, 1])
    zero = sp.zeros(2, 1)
    wedge = lambda x, y: x[0] * y[1] - x[1] * y[0]
    assert wedge(e1, zero) == 0
    assert wedge(zero, e2) == 0
    linear_sum_forced = wedge(e1, zero) + wedge(zero, e2)
    assert linear_sum_forced == 0
    assert wedge(e1, e2) == 1

    # A quadratic Gram on the pair source scales by t^2, whereas the squared
    # positive Pluecker norm scales by t^4.  At t=2 these are already unequal
    # on the independent pair.
    t = sp.Integer(2)
    base_pluecker_energy = wedge(e1, e2) ** 2
    assert t**4 * base_pluecker_energy == 16
    assert t**2 * base_pluecker_energy == 4
    assert t**4 * base_pluecker_energy != t**2 * base_pluecker_energy


def endpoint_energy_direction() -> None:
    # A typed injective source map sends the actual feasible affine set into
    # the T2 feasible set.  The latter can have extra kernel directions, so
    # its minimum is no larger.  This toy instance makes the inequality strict.
    source_map = sp.Matrix([[1], [0]])
    actual_endpoint = sp.Matrix([[1]])
    t2_endpoint = sp.Matrix([[1, 0]])
    target_map = sp.Matrix([[1]])
    assert target_map * actual_endpoint == t2_endpoint * source_map
    t2_gram = sp.Matrix([[2, 1], [1, 2]])
    actual_gram = source_map.T * t2_gram * source_map
    actual_energy = actual_gram[0, 0]
    y2 = sp.symbols("y2", real=True)
    y = sp.Matrix([1, y2])
    expression = sp.expand((y.T * t2_gram * y)[0])
    optimum = sp.solve(sp.diff(expression, y2), y2)[0]
    t2_energy = sp.factor(expression.subs(y2, optimum))
    assert actual_energy == 2
    assert t2_energy == sp.Rational(3, 2)
    assert actual_energy > t2_energy


def actual_q2_cross_energy() -> None:
    rows, _, phi, a1, _, s_raw, _, z = raw_window(2)
    gram = s_raw.T * s_raw
    alpha = sp.factor((z.T * gram * z)[0])
    assert alpha == 198

    omitted = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    kept = [row for row in range(len(rows)) if row not in omitted]
    phi_reduced = phi[kept, :]
    e = sp.eye(len(rows))[kept, rows.index((0, 0, 0))]
    raw_energy = sp.factor(
        (e.T * (phi_reduced * phi_reduced.T).inv() * e)[0]
    )
    assert raw_energy == sp.Rational(32317, 2337)
    pullback_energy = sp.factor(9 * raw_energy)
    correction = sp.factor(alpha - pullback_energy)
    rho = sp.factor(correction / alpha)
    assert pullback_energy == sp.Rational(96951, 779)
    assert correction == sp.Rational(57291, 779)
    assert rho == sp.Rational(19097, 51414)
    assert sp.factor(1 - rho) == sp.Rational(32317, 51414)

    # Necessary source-rank and fibre-count tests from the all-q formulas.
    for q in range(7):
        n_q = 372 * q + 420
        minimum_b = ceil((n_q - 14) / 20)
        assert 20 * minimum_b + 14 >= n_q
        assert minimum_b == ceil((372 * q + 406) / 20)
        for complement_rank in (0, 1, 45):
            fibres = max(0, ceil((n_q - complement_rank) / 45))
            assert 45 * fibres + complement_rank >= n_q


def audit_sources_and_report() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for token in (
        "ABSTRACT GROWING MULTI-FIBRE ASSEMBLY                  PROVED",
        "EXISTING T2 WINDOWS ON ACTUAL COEFFICIENT SOURCE       TYPE NO-GO",
        "MORE 45-FIBRES ALONE REPAIR THE TYPE ERROR             FALSE",
        "PLUECKER METRIC PULLBACK IS A QUADRATIC GRAM           FALSE",
        "EXACT SKI CROSS-TERM QUOTIENT FORMULA                  PROVED",
        "q=2 RAW PULLBACK CROSS ENERGY FRACTION                 19097/51414",
        "LinearizedExteriorWeightedSKIAssembly(q,p)",
        "MASULLO_940_PAGE_ROUTE                                 EXCLUDED_FALSE_PROOF",
    ):
        assert token in report, token

    sources = {
        "T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md": (
            "ker A_n=H",
            "real stabilized coefficient source F_T2,N",
        ),
        "T2-ACTUAL-SOURCE-TO-STATE-TYPING-AUDIT.md": (
            "dim F_raw(B)=dim R_raw(B)=20B+14",
            "V tensor V -> wedge^2 V",
        ),
        "T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md": (
            "det S_top(B) -> wedge^4 X_pre",
            "a positive Gram on F_raw(B)",
        ),
        "T2-T4-WEIGHTED-SKI-PULLBACK-CROSS-TERM-AUDIT.md": (
            "RAW PULLBACK CONSTANT/BULK CROSS SUPPORT             23 NONZERO",
            "G_act,q=[alpha_q h_q; h_q^T K_bulk,q]",
        ),
    }
    for filename, anchors in sources.items():
        text = (ROOT / filename).read_text(encoding="utf-8")
        for anchor in anchors:
            assert anchor in text, (filename, anchor)


def main() -> None:
    exact_assembly_and_cross_formula()
    pluecker_linearity_nogo()
    endpoint_energy_direction()
    actual_q2_cross_energy()
    audit_sources_and_report()
    print("T2_T4_GROWING_WEIGHTED_SKI_ASSEMBLY: PASS")
    print("EXISTING_T2_ACTUAL_SOURCE_ASSEMBLY: TYPE_NO_GO")
    print("Q2_CROSS_FRACTION: 19097/51414")
    print("LINEARIZED_EXTERIOR_PROVIDER: MISSING")


if __name__ == "__main__":
    main()
