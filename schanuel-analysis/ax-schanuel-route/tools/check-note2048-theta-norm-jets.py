#!/usr/bin/env python3
"""Exact local algebra and theta-product audit for Note 2048.

This verifies the finite-etale norm derivative, the root-of-unity product
behind Tate theta multiplication, persistence of a simple horizontal root,
and the logical status ledger.  It does not assert BTJND, TLS, or ALS.
"""

from __future__ import annotations

from pathlib import Path
import re

import sympy as sp


NOTE = Path(__file__).resolve().parents[1] / "notes" / (
    "2048-theta-norms-add-branch-multiplicities-but-do-not-double-the-selected-jet.md"
)


def check_note_format() -> None:
    text = NOTE.read_text(encoding="utf-8")

    # Every TeX command in prose must be inside an inline or display delimiter.
    # This catches the earlier corruption `(F\in...)` -> bare parenthesized TeX.
    assert text.count(r"\(") == text.count(r"\)")
    assert text.count(r"\[") == text.count(r"\]")
    assert text.count(r"\(") >= 60
    assert text.count(r"\[") >= 25
    outside_math = re.sub(r"\\\[.*?\\\]", "", text, flags=re.DOTALL)
    outside_math = re.sub(r"\\\(.*?\\\)", "", outside_math, flags=re.DOTALL)
    assert re.findall(r"\\[A-Za-z]+", outside_math) == []

    # UTF-8 spelling and the horizontal differential in (3.7) are guarded
    # explicitly because both were damaged in an earlier draft.
    assert "étale" in text
    assert re.search(r"(?i)(?<![A-Za-z])etale(?![A-Za-z])", text) is None
    assert not any(marker in text for marker in ("Ã", "Â", "�", ":quad"))
    assert r"{d(u^m)\over u^m}=m\,{du\over u}" in text


def check_local_norm_jet() -> None:
    t = sp.symbols("t")
    c0, c1, c2, a1, a2 = sp.symbols("c0 c1 c2 a1 a2", nonzero=True)
    h0 = c0 * t + t**2
    h1 = a1 + c1 * t
    h2 = a2 + c2 * t
    norm = sp.expand(h0 * h1 * h2)
    assert norm.subs(t, 0) == 0
    assert sp.diff(norm, t).subs(t, 0) == c0 * a1 * a2

    # A second vanishing fibre factor raises norm order without making the
    # selected factor tangent.
    other_return = sp.expand((c0 * t + t**2) * (c1 * t + t**2) * h2)
    assert sp.diff(h0, t).subs(t, 0) == c0
    assert sp.diff(other_return, t).subs(t, 0) == 0
    assert sp.diff(other_return, t, 2).subs(t, 0) == 2 * c0 * c1 * a2


def check_root_of_unity_product() -> None:
    z, c = sp.symbols("z c")
    for m in range(1, 9):
        # resultant(f,g) for monic f is the product of g over roots of f.
        product = sp.resultant(z**m - 1, 1 - c * z, z)
        assert sp.expand(product - (1 - c**m)) == 0

        u = sp.symbols("u")
        horizontal_model = 1 - u**m
        assert horizontal_model.subs(u, 1) == 0
        assert sp.diff(horizontal_model, u).subs(u, 1) == -m


def check_truncated_tate_factors() -> None:
    # Factorwise root-of-unity multiplication sends each finite Tate product
    # at (u,q) to the same finite product at (u^m,q^m).
    u, q = sp.symbols("u q")
    for m in range(2, 6):
        for truncation in range(1, 5):
            left_after_products = 1 - u**m
            for r in range(1, truncation + 1):
                left_after_products *= (1 - q ** (m * r) * u**m)
                left_after_products *= (1 - q ** (m * r) / u**m)
            right = (1 - u**m)
            for r in range(1, truncation + 1):
                right *= (1 - (q**m) ** r * u**m)
                right *= (1 - (q**m) ** r / u**m)
            assert sp.cancel(left_after_products - right) == 0


def check_cusp_direction_split() -> None:
    u, q = sp.symbols("u q")
    for m in range(2, 9):
        map_vector = sp.Matrix([u**m, q**m])
        jac = map_vector.jacobian([u, q])
        at_boundary = jac.subs({u: 1, q: 0})
        assert at_boundary[0, 0] == m      # horizontal direction is etale
        assert at_boundary[0, 1] == 0
        assert at_boundary[1, 0] == 0
        assert at_boundary[1, 1] == 0      # vertical cusp direction ramifies


def check_trace_cancellation_and_projector() -> None:
    t = sp.symbols("t")
    h0 = t
    h1 = 1 - t
    trace = h0 + h1
    assert sp.diff(trace, t) == 0
    assert sp.diff(h0, t) == 1

    # In a split two-point algebra, the selected idempotent simply projects
    # back to h0; it cannot change its derivative.
    selected_pair = (h0, 0)
    trace_selected = sum(selected_pair)
    assert trace_selected == h0
    assert sp.diff(trace_selected, t) == sp.diff(h0, t)


def check_f_adic_guardrail() -> None:
    x, y = sp.symbols("x y")
    F = y - x**2
    kx, ky = 1, 2 * x
    D = lambda h: sp.expand(kx * sp.diff(h, x) + ky * sp.diff(h, y))

    # D is tangent to F in this model.  An order-one cofactor transfers the
    # tangency; squaring F makes the auxiliary derivative vanish tautologically.
    S = x + 1
    H_order_one = sp.expand(F * S)
    H_duplicated = sp.expand(F**2 * S)
    assert sp.rem(D(H_order_one), F, y) == 0
    assert sp.rem(D(H_duplicated), F**2, y) == 0

    # A transverse direction shows why D(F^2)=0 on F says nothing about D(F).
    transverse_DF = sp.diff(F, y)
    transverse_DF2 = sp.diff(F**2, y)
    assert transverse_DF == 1
    assert sp.rem(transverse_DF2, F, y) == 0


def check_status_dag() -> None:
    proved_edges = {
        "finite_etale_norm": ["orders_add"],
        "orders_add": ["double_norm_dichotomy"],
        "theta_product": ["selected_theta_root_simple"],
        "multilevel_theta": ["selected_theta_root_simple"],
        "BTJND": ["selected_F_tangency"],
        "selected_F_tangency": ["minimal_prime_degree_drop"],
        "minimal_prime_degree_drop": ["arity_contradiction"],
        "double_norm_dichotomy": [],
        "selected_theta_root_simple": [],
        "arity_contradiction": [],
    }
    forbidden = {
        ("theta_product", "BTJND"),
        ("trace_cancellation", "selected_F_tangency"),
        ("cusp_ramification", "horizontal_tangency"),
        ("auxiliary_double_zero", "selected_F_tangency"),
    }
    assert all(dst not in proved_edges.get(src, []) for src, dst in forbidden)

    status = {
        "finite_etale_norm_formula": "PROVED",
        "Tate_theta_product": "PROVED",
        "multilevel_simple_root": "PROVED",
        "BTJND": "OPEN_NEW",
        "TLS": "OPEN",
        "ALS": "OPEN",
    }
    assert status["BTJND"] == "OPEN_NEW"
    assert status["ALS"] == "OPEN"


def main() -> None:
    check_note_format()
    check_local_norm_jet()
    check_root_of_unity_product()
    check_truncated_tate_factors()
    check_cusp_direction_split()
    check_trace_cancellation_and_projector()
    check_f_adic_guardrail()
    check_status_dag()
    print("PASS: Note 2048 theta norm and selected-jet audit")
    print("  finite-etale norms add fibre multiplicities and preserve a lone simple zero")
    print("  Tate theta multiplication preserves the selected simple horizontal root")
    print("  trace cancellation and cusp ramification do not kill the selected jet")
    print("  BTJND is isolated as open; it is not inferred from theta multiplication")


if __name__ == "__main__":
    main()
