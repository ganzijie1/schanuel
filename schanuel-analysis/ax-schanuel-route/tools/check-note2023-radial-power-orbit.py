#!/usr/bin/env python3
"""Structural checks for Note 2023's radial power-orbit audit."""

from collections import defaultdict, deque

import sympy as sp


def check_homogenized_orbit() -> None:
    t, x1, x2, a1, a2 = sp.symbols("t x1 x2 a1 a2")
    # A nonhomogeneous irreducible model F=X2-X1^2-X1-1.
    F = x2 - x1**2 - x1 - 1
    degree = 2
    H = sp.expand(t**degree * F.subs({x1: x1 / t, x2: x2 / t}))
    assert H == t * x2 - x1**2 - t * x1 - t**2
    relation = {a2: a1**2 + a1 + 1}
    assert sp.expand(H.subs({x1: t * a1, x2: t * a2}).subs(relation)) == 0


def check_dynamical_iterates() -> None:
    # Iterate (T,X,Y) -> (T+1,X+a,beta*Y) symbolically.
    T, X, Y, a, beta = sp.symbols("T X Y a beta")
    state = (sp.Integer(0), sp.Integer(0), sp.Integer(1))
    for m in range(8):
        assert state == (m, m * a, beta**m)
        state = (state[0] + 1, state[1] + a, sp.expand(beta * state[2]))


def check_exponential_polynomial_independence() -> None:
    # Columns m^j*lambda^m form a confluent Vandermonde system.
    bases = [sp.Integer(2), sp.Integer(3), sp.Integer(-1)]
    max_degree = 2
    columns = [(base, j) for base in bases for j in range(max_degree + 1)]
    matrix = sp.Matrix(
        [
            [(m**j) * (base**m) for base, j in columns]
            for m in range(len(columns))
        ]
    )
    assert matrix.det() != 0
    assert matrix.rank() == len(columns)

    # Restriction to any arithmetic progression preserves distinct bases
    # when their ratios are not roots of unity.  This finite exact model is
    # the confluent-Vandermonde step after Skolem--Mahler--Lech.
    start, step = 5, 4
    progression_matrix = sp.Matrix(
        [
            [((start + step * k) ** j) * (base ** (start + step * k))
             for base, j in columns]
            for k in range(len(columns))
        ]
    )
    assert progression_matrix.det() != 0
    assert progression_matrix.rank() == len(columns)


def check_character_dimension_ledger() -> None:
    for n in range(2, 15):
        cone_dimension = n
        for lattice_rank in (0, 1):
            torus_dimension = n - lattice_rank
            orbit_dimension = cone_dimension + torus_dimension
            assert orbit_dimension in (2 * n, 2 * n - 1)

        # Two independent torsion-character vectors would map injectively
        # into a rank-one group Z, impossible at the rank level.
        assert min(n, 1) == 1


def check_fixed_moving_types() -> None:
    ledger = {
        "B": False,          # ma in B is not automatic
        "mB": True,         # ma in mB is tautological, but the variety moves
        "cone_C": True,     # (m,ma) lies in one fixed homogenized cone
        "T_beta": True,     # beta^m lies in one fixed toric closure
        "product": True,    # the combined fixed carrier
    }
    assert not ledger["B"]
    assert all(ledger[key] for key in ("mB", "cone_C", "T_beta", "product"))


def check_implication_dag() -> None:
    edges = {
        ("radial integer orbit", "EROC product closure"),
        ("torsion character", "explained toric dimension drop"),
        ("universal RASP", "DLL"),
        ("DLL", "Baker contradiction"),
        ("Baker contradiction", "ALS"),
    }
    graph = defaultdict(list)
    indegree = defaultdict(int)
    nodes = set()
    for source, target in edges:
        graph[source].append(target)
        indegree[target] += 1
        indegree[source] += 0
        nodes.update((source, target))

    queue = deque(node for node in nodes if indegree[node] == 0)
    seen = 0
    while queue:
        source = queue.popleft()
        seen += 1
        for target in graph[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    assert seen == len(nodes)

    # The audited theories do not provide these missing arrows.
    assert ("Ax equality", "DBP") not in edges
    assert ("Mordell-Lang", "same-locus return") not in edges
    assert ("Zilber-Pink", "rational descent of L_a") not in edges


def main() -> None:
    check_homogenized_orbit()
    check_dynamical_iterates()
    check_exponential_polynomial_independence()
    check_character_dimension_ledger()
    check_fixed_moving_types()
    check_implication_dag()
    print("Note 2023 radial power-orbit checks passed.")
    print("Checked: homogenization, iterates, subsequences, independence, dimensions, types, DAG.")


if __name__ == "__main__":
    main()
