from __future__ import annotations

from pathlib import Path
import re

import sympy as sp


def check_split_etale_local_algebra() -> None:
    T, S = sp.symbols("T S")
    u = sp.symbols("u1:6")
    values = (sp.Integer(0),) + u
    chi = sp.expand(sp.prod(T - value for value in values))
    assert chi.subs(T, 0) == 0
    assert sp.factor(sp.diff(chi, T).subs(T, 0)) == -sp.prod(u)
    shifted_norm = sp.expand(sp.prod(S + value for value in values))
    assert sp.factor(shifted_norm) == S * sp.prod(S + value for value in u)
    assert sp.factor(sp.diff(shifted_norm, S).subs(S, 0)) == sp.prod(u)


def check_parabola_m2_model() -> None:
    t, q, T = sp.symbols("t q T")
    values = (
        sp.Integer(0),
        q,
        -q * (2 * t + q),
        q * (1 - 2 * t - q),
    )
    chi = sp.factor(sp.prod(T - value for value in values))
    expected = -T * (-T + q) * (T + q**2 + 2 * q * t) * (T + q**2 + 2 * q * t - q)
    assert sp.expand(chi - expected) == 0
    assert sp.factor(sp.diff(chi, T).subs(T, 0)) == -q**3 * (q + 2 * t) * (q + 2 * t - 1)
    assert sp.factor(sum(values)) == -2 * q * (q + 2 * t - 1)
    disc = sp.factor(sp.discriminant(sp.Poly(chi, T)))
    expected_disc = q**12 * (q + 2 * t) ** 4 * (q + 2 * t - 1) ** 2 * (q + 2 * t + 1) ** 2
    assert sp.expand(disc - expected_disc) == 0
    assert sp.factor(sp.resultant(chi, sp.diff(chi, T), T) - disc) == 0
    # A concrete specialization has one zero and three distinct nonzero values.
    concrete = tuple(value.subs({t: 2, q: 3}) for value in values)
    assert concrete == (0, 3, -21, -18)
    assert len(set(concrete)) == 4


def check_discriminant_detects_wrong_collision() -> None:
    T = sp.symbols("T")
    values = (0, 2, 2, 5)
    chi = sp.prod(T - value for value in values)
    assert sp.discriminant(sp.Poly(chi, T)) == 0
    assert sp.diff(chi, T).subs(T, 0) != 0
    assert sum(value == 0 for value in values) == 1


def check_lift_dependence_and_periodicity_guardrail() -> None:
    z, c = sp.symbols("z c", nonzero=True)
    for degree in range(1, 8):
        polynomial = sum((j + 1) * z**j for j in range(degree + 1))
        difference = sp.Poly(sp.expand(polynomial.subs(z, z + c) - polynomial), z)
        assert difference.degree() == degree - 1
        assert difference.LC() == (degree + 1) * degree * c
    m, ell, a, q = sp.symbols("m ell a q")
    P = lambda x: x**2 + 3 * x + 1
    changed = sp.factor(P(a + q + m * q * ell) - P(a + q))
    assert changed != 0
    assert sp.factor(changed) == ell * m * q * (2 * a + ell * m * q + 2 * q + 3)


def check_dual_number_jet() -> None:
    x, y, eps, q, k1, k2 = sp.symbols("x y eps q k1 k2")
    F = y - x**2
    shifted = sp.expand(F.subs({x: x + eps * q * k1, y: y + eps * q * k2}, simultaneous=True))
    # Substitute eps^2=0 explicitly by keeping coefficients through order one.
    jet = sp.Poly(shifted, eps).coeff_monomial(1) + eps * sp.Poly(shifted, eps).coeff_monomial(eps)
    directional = k1 * sp.diff(F, x) + k2 * sp.diff(F, y)
    assert sp.expand(jet - (F + eps * q * directional)) == 0


def check_zero_multiplicity_and_labels() -> None:
    T = sp.symbols("T")
    # Three zero components force T^3, but their abstract labels need not be collinear.
    chi = sp.expand(T**3 * (T - 2) * (T + 7))
    assert all(sp.diff(chi, T, j).subs(T, 0) == 0 for j in range(3))
    assert sp.diff(chi, T, 3).subs(T, 0) != 0
    # The collinear interpolation budget itself is exact.
    delta = 4
    matrix = sp.Matrix([[r**j for j in range(delta + 1)] for r in range(delta + 1)])
    assert matrix.det() != 0


def check_status_dag() -> None:
    edges = {
        "selected_component_zero": ["ordinary_norm_zero", "T_divides_characteristic"],
        "ordinary_norm_zero": [],
        "T_divides_characteristic": [],
        "complementary_norm_zero": ["second_component_zero"],
        "second_component_zero": [],
        "marked_dual_jet_zero": ["directional_derivative_zero"],
        "directional_derivative_zero": ["minimal_prime_degree_drop"],
        "minimal_prime_degree_drop": ["arity_contradiction"],
        "arity_contradiction": [],
    }
    seen: set[str] = set()
    active: set[str] = set()

    def visit(vertex: str) -> None:
        assert vertex not in active
        if vertex in seen:
            return
        active.add(vertex)
        for target in edges[vertex]:
            visit(target)
        active.remove(vertex)
        seen.add(vertex)

    for vertex in edges:
        visit(vertex)
    assert len(seen) == len(edges)


def check_note_formatting() -> None:
    note = (
        Path(__file__).resolve().parents[1]
        / "notes"
        / "2049-finite-isogeny-norms-detect-existing-returns-but-cannot-create-them.md"
    ).read_text(encoding="utf-8")
    assert note.count(r"\[") == note.count(r"\]") >= 2
    assert note.count(r"\(") == note.count(r"\)") >= 40
    for mojibake in ("ﾃ", "Ã", "Â", "�"):
        assert mojibake not in note
    for damaged_math in (
        r"(?<!\\)\(F\\in",
        r"(?<!\\)\(I\(a\)",
        r"(?<!\\)\(D_k",
        r"(?<!\\)\(epsilon",
        r"(?<!\\)\(delta",
        r"(?<!\\)\(T\\mid",
    ):
        assert re.search(damaged_math, note) is None
    assert " qquad" not in note
    assert ")pmod" not in note


if __name__ == "__main__":
    check_split_etale_local_algebra()
    check_parabola_m2_model()
    check_discriminant_detects_wrong_collision()
    check_lift_dependence_and_periodicity_guardrail()
    check_dual_number_jet()
    check_zero_multiplicity_and_labels()
    check_status_dag()
    check_note_formatting()
    print("PASS: Note 2049 finite-isogeny norm and marked-jet audit")
    print("  a selected zero kills only the ordinary norm, not the complementary norm")
    print("  discriminants detect arbitrary value collisions, not selected tangency")
    print("  finite etale fibres lose deck jets; a marked dual-number lift is the minimal escape")
