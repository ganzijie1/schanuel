"""Target-specific polynomial-preimage sweep for the distributed selector."""

from distributed_selector_right_inverse import minimum_degree


def sweep(maximum_a=4, maximum_b=3, extra_nodes=4, maximum_degree=8):
    results = []
    for a in range(1, maximum_a + 1):
        for b in range(1, maximum_b + 1):
            k = a + 1
            critical_nodes = b + 1
            for node_count in range(critical_nodes, critical_nodes + extra_nodes + 1):
                try:
                    degree = minimum_degree(
                        a,
                        b,
                        node_count,
                        k,
                        color=b,
                        derivative=a,
                        maximum=maximum_degree,
                    )
                except ArithmeticError:
                    degree = None
                    print(
                        {
                            "A": a,
                            "B": b,
                            "L": node_count,
                            "K": k,
                            "minimum_degree": None,
                        },
                        flush=True,
                    )
                results.append((a, b, node_count, degree))
    return results


if __name__ == "__main__":
    sweep()
