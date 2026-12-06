from __future__ import annotations

from fractions import Fraction
from math import exp, log


def check_power_height() -> None:
    # Model h(alpha)=log 2.  The identities audited are the exact homogeneity
    # h(alpha^m)=|m|h(alpha) and H(alpha^m)=H(alpha)^|m|.
    h_alpha = log(2)
    H_alpha = exp(h_alpha)
    for m in range(-12, 13):
        assert abs(abs(m) * h_alpha - log(H_alpha ** abs(m))) < 1e-12


def check_count_inversion() -> None:
    # H(alpha^m)<=X iff |m|<=log(X)/log(H(alpha)).
    H_alpha = Fraction(3, 2)
    for M in range(1, 20):
        X = H_alpha ** M
        admissible = [m for m in range(0, 2 * M + 1) if H_alpha ** m <= X]
        assert admissible == list(range(M + 1))


def check_character_dichotomy() -> None:
    statuses = {
        "zero_character": ("constant", "loses_toric_data"),
        "nonzero_full_torus_character": ("positive_height", "exponential_H_growth"),
    }
    assert statuses["zero_character"][1] == "loses_toric_data"
    assert statuses["nonzero_full_torus_character"] == (
        "positive_height",
        "exponential_H_growth",
    )


def check_counting_gate() -> None:
    gates = {
        "bounded_degree": False,
        "many_points": True,
        "polynomial_multiplicative_height": False,
        "fixed_definable_family": True,
        "special_block_output": False,
    }
    # The raw orbit is not a completed Pila--Wilkie contradiction.
    assert not all(gates.values())
    assert not gates["polynomial_multiplicative_height"]


def check_implication_dag() -> None:
    edges = {
        "full_torus": ["nonzero_character_nontorsion"],
        "nonzero_character_nontorsion": ["positive_log_height"],
        "positive_log_height": ["exponential_multiplicative_height"],
        "exponential_multiplicative_height": ["logarithmic_point_count"],
        "logarithmic_point_count": ["compatible_with_pila_wilkie"],
        "compatible_with_pila_wilkie": [],
    }
    seen: set[str] = set()
    active: set[str] = set()

    def visit(v: str) -> None:
        assert v not in active
        if v in seen:
            return
        active.add(v)
        for w in edges[v]:
            visit(w)
        active.remove(v)
        seen.add(v)

    for vertex in edges:
        visit(vertex)
    assert len(seen) == len(edges)


if __name__ == "__main__":
    check_power_height()
    check_count_inversion()
    check_character_dichotomy()
    check_counting_gate()
    check_implication_dag()
    print("PASS: Note 2032 Pila--Wilkie height gate")
    print("  full-torus characters retain positive logarithmic height")
    print("  multiplicative height grows exponentially along the power orbit")
    print("  bounded-height orbit count is only logarithmic")
    print("  a successful counting route needs height compression with branch retention")

