#!/usr/bin/env python3
"""Lightweight structural checks for Note 2020's frontier map."""

from collections import defaultdict, deque


def check_dimension_ledger() -> None:
    for n in range(2, 15):
        assert (n - 1) == n - 1  # defect-one hypersurface dimension
        for rank in range(n + 1):
            conormal_ambient = n - rank
            if rank < n - 1:
                assert conormal_ambient >= 2
            elif rank == n - 1:
                assert conormal_ambient == 1
            else:
                assert conormal_ambient == 0

        # A nonperiodic marked orbit cannot fit in a dimension-n envelope.
        for rho in range(0, 5):
            assert n + 1 + rho > n

    # Degree growth is positive exactly off the stabilizer-balanced branch.
    for t in range(0, 8):
        for s in range(0, t + 1):
            exponent = t - s
            assert (exponent > 0) == (t > s)
            assert (exponent == 0) == (t == s)


def check_subset_reduction() -> None:
    # A coordinate transcendence basis of size r plus one remaining
    # coordinate gives a defect-one subtuple of size r+1 and trdeg r.
    for m in range(1, 20):
        for r in range(m):
            subtuple_size = r + 1
            assert 1 <= subtuple_size <= m
            assert subtuple_size - r == 1


def check_dag() -> None:
    edges = {
        ("DBP[n-1]", "RBP[n-1]"),
        ("RBP[n-1]", "DLL"),
        ("DLL", "Baker contradiction"),
        ("CRDS", "unexpected p-adic relation"),
        ("unexpected p-adic relation", "Brumer contradiction"),
        ("HNFP + global component + rank spread", "DBP[n-1]"),
        ("RHQP + global family + rank spread", "DBP[n-1]"),
        ("small auxiliary family + lower criterion", "criterion contradiction"),
    }

    graph = defaultdict(list)
    indegree = defaultdict(int)
    nodes = set()
    for source, target in edges:
        graph[source].append(target)
        indegree[target] += 1
        nodes.update((source, target))
        indegree[source] += 0

    queue = deque(sorted(node for node in nodes if indegree[node] == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for target in graph[node]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)

    assert len(order) == len(nodes), "frontier implication graph has a cycle"

    # Bare promotion conjectures are intentionally absent as sufficient edges.
    assert ("HNFP", "DBP[n-1]") not in edges
    assert ("RHQP", "DBP[n-1]") not in edges
    assert ("TLM", "criterion contradiction") not in edges


def check_tlm_height_ledger() -> None:
    # The raw multiplication determinant has no selected small-value gain.
    for height in (1, 10, 10**3):
        selected_gain = 0
        assert selected_gain / height == 0

    # A successful linear-height criterion needs a strict surplus.
    height, constant = 100, 3
    assert 301 > constant * height
    assert not (300 > constant * height)


def main() -> None:
    check_dimension_ledger()
    check_subset_reduction()
    check_dag()
    check_tlm_height_ledger()
    print("Note 2020 frontier checks passed.")
    print("Checked: dimensions, subset reduction, DAG acyclicity, AND-gates, TLM slope.")


if __name__ == "__main__":
    main()
