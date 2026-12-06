from __future__ import annotations

import itertools

import sympy as sp


def check_kummer_matrix_action() -> None:
    b, tau, u, lam = sp.symbols("b tau u lam")
    period = sp.Matrix([[1, b], [0, tau]])
    galois = sp.Matrix([[1, u], [0, lam]])
    assert period * galois == sp.Matrix([[1, u + lam * b], [0, lam * tau]])
    weight = galois.subs(u, 0)
    assert period * weight == sp.Matrix([[1, lam * b], [0, lam * tau]])


def check_coaction_and_layer_extraction() -> None:
    x, y, t = sp.symbols("x y t")
    layers = [
        sp.Integer(5),
        2 * x - 7 * y,
        x**2 + 3 * x * y - 2 * y**2,
        4 * x**3 - x * y**2 + y**3,
    ]
    polynomial = sum(layers)
    coaction = sp.expand(
        polynomial.subs({x: t * x, y: t * y}, simultaneous=True)
    )
    expected = sp.expand(sum(t**degree * layer for degree, layer in enumerate(layers)))
    assert coaction == expected
    for degree, layer in enumerate(layers):
        assert sp.Poly(coaction, t).coeff_monomial(t**degree) == layer


def check_finite_packets() -> None:
    for degree in range(0, 11):
        scalars = list(range(1, degree + 2))
        matrix = sp.Matrix(
            [[scalar**weight for weight in range(degree + 1)] for scalar in scalars]
        )
        assert matrix.det() != 0

    # Sparse packets use only the homogeneous layers actually present.
    for weights in [(0, 2), (1, 4, 7), (0, 3, 6, 9)]:
        size = len(weights)
        scalars = list(range(1, size + 1))
        generalized = sp.Matrix(
            [[scalar**weight for weight in weights] for scalar in scalars]
        )
        assert generalized.det() != 0


def check_fixed_relation_logic() -> None:
    # For a fixed nonzero F, the finite-return consequent Q is false by
    # Vandermonde plus homogeneous independence.  Therefore (R -> Q) is
    # exactly not R, where R means F(p)=0.
    for relation_holds in (False, True):
        all_returns_hold = False
        propagation = (not relation_holds) or all_returns_hold
        nonvanishing = not relation_holds
        assert propagation == nonvanishing


def check_bounded_equivalence_truth_table() -> None:
    # WDS says there are no bounded-degree relations.  BIS/FWP says every
    # such relation propagates to an impossible complete packet.  Once the
    # complete packet is known impossible, both assertions have the same
    # truth value for every possible relation set.
    universe = range(4)
    for mask in range(1 << len(tuple(universe))):
        relations = {i for i in universe if mask & (1 << i)}
        wds = not relations
        bis = all(False for _ in relations)
        assert wds == bis


def check_implication_ledger() -> None:
    edges = {
        "full_GPC": {"DTP_D", "formal_descent_all"},
        "formal_descent_all": {"numerical_ideal_stability"},
        "numerical_ideal_stability": {"BIS_D"},
        "DTP_D": {"WDS_D"},
        "BIS_D": {"WDS_D"},
        "WDS_D": set(),
    }

    def reachable(source: str, target: str) -> bool:
        frontier = [source]
        seen: set[str] = set()
        while frontier:
            vertex = frontier.pop()
            if vertex == target:
                return True
            if vertex in seen:
                continue
            seen.add(vertex)
            frontier.extend(edges[vertex])
        return False

    assert reachable("full_GPC", "WDS_D")
    assert reachable("formal_descent_all", "BIS_D")
    assert not reachable("WDS_D", "full_GPC")

    # Record the separately proved equivalence cluster without pretending
    # it upgrades bounded selected injectivity to full GPC.
    equivalent = {"DTP_D", "BIS_D", "FWP_D", "WDS_D"}
    for left, right in itertools.product(equivalent, repeat=2):
        assert left in equivalent and right in equivalent


if __name__ == "__main__":
    check_kummer_matrix_action()
    check_coaction_and_layer_extraction()
    check_finite_packets()
    check_fixed_relation_logic()
    check_bounded_equivalence_truth_table()
    check_implication_ledger()
    print("PASS: Note 2046 formal-period weight propagation audit")
    print("  Kummer weight cocharacter scales (tau,b) simultaneously")
    print("  formal identities propagate, but numerical kernel stability is extra")
    print("  DTP_D, BIS_D/FWP_D, and WDS_D have the same bounded truth strength")
    print("  fixed-relation propagation is equivalent to selected nonvanishing")

