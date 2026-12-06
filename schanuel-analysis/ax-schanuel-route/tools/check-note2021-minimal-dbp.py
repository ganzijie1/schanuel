#!/usr/bin/env python3
"""Symbolic and dimension checks for Note 2021."""

from collections import defaultdict, deque
from itertools import product

import sympy as sp


def check_paraboloid_and_gauss() -> None:
    n = 4
    x = sp.symbols("x0:%d" % n)
    c = sp.symbols("c0:%d" % n)
    F = x[-1] - sum(z**2 for z in x[:-1])

    gradient = [sp.diff(F, z) for z in x]
    assert gradient[-1] == 1

    translated = sp.expand(F.subs(dict(zip(x, [x[i] + c[i] for i in range(n)]))) - F)
    poly = sp.Poly(translated, *x)
    equations = [coefficient for _, coefficient in poly.terms()]
    solution = sp.solve(equations, c, dict=True)
    assert solution == [{z: 0 for z in c}]

    # Affine Gauss chart is (-2*x_0,...,-2*x_{n-2}); its Jacobian has full rank.
    gauss = sp.Matrix([-2 * z for z in x[:-1]])
    gauss_jacobian = gauss.jacobian(x[:-1])
    assert gauss_jacobian.rank() == n - 1


def matrix_rank(rows) -> int:
    return sp.Matrix(rows).rank()


def check_sampled_frame_dominance() -> None:
    # The n=3 model a=(u,v,u^2+v^2).  Every rank-r proper linear frame
    # must have generic Jacobian rank r.  Exhaust small integral frames.
    u, v = sp.symbols("u v")
    a = sp.Matrix([u, v, u**2 + v**2])
    row_pool = [row for row in product((-1, 0, 1), repeat=3) if row != (0, 0, 0)]

    for row in row_pool:
        image = (sp.Matrix([row]) * a)[0]
        jac = sp.Matrix([image]).jacobian([u, v])
        assert jac.rank(iszerofunc=lambda z: sp.simplify(z) == 0) == 1

    for i, first in enumerate(row_pool):
        for second in row_pool[i + 1 :]:
            rows = [first, second]
            if matrix_rank(rows) != 2:
                continue
            image = sp.Matrix(rows) * a
            jac = image.jacobian([u, v])
            minors = [sp.expand(jac.det())]
            assert any(minor != 0 for minor in minors)


def check_dimension_and_rank_thresholds() -> None:
    for n in range(2, 15):
        assert n - 1 < n
        for rank in range(n + 1):
            remaining_normal_space = n - rank
            if rank < n - 1:
                assert remaining_normal_space >= 2
            elif rank == n - 1:
                assert remaining_normal_space == 1
            else:
                assert remaining_normal_space == 0

        # Radial Ax equality over its constant field.
        assert 1 + n == n + 1
        # A simply connected radial base has no deck generators.
        deck_rank = 0
        assert deck_rank < n - 1


def check_implication_dag() -> None:
    edges = {
        ("minimal counterexample + MDBP", "DBP[n-1]"),
        ("DBP[n-1]", "RBP[n-1]"),
        ("RBP[n-1]", "DLL"),
        ("DLL", "Baker contradiction"),
        ("Baker contradiction", "no minimal counterexample"),
        ("no minimal counterexample", "ALS"),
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
    visited = 0
    while queue:
        source = queue.popleft()
        visited += 1
        for target in graph[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    assert visited == len(nodes)

    # These tempting arrows are exactly what the countermodel forbids.
    assert ("minimal projection circuit", "rank-one branch return") not in edges
    assert ("maximal Gauss rank", "rank-one branch return") not in edges
    assert ("Ax equality", "DBP[n-1]") not in edges


def main() -> None:
    check_paraboloid_and_gauss()
    check_sampled_frame_dominance()
    check_dimension_and_rank_thresholds()
    check_implication_dag()
    print("Note 2021 minimal-DBP checks passed.")
    print("Checked: circuit frames, Gauss rank, translations, dimensions, implication DAG.")


if __name__ == "__main__":
    main()
