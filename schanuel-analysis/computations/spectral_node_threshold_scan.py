"""Complete modular node-threshold scan with three spectral layers."""

from adjacent_ideal_modular_a2_scan import run


if __name__ == "__main__":
    for nodes in (2, 3, 4):
        print(
            run(
                additive_bound=1,
                spectral_bound=2,
                node_count=nodes,
                jet_count=3,
            )
        )
