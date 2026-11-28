"""Tests whether A=2 exterior observability only degenerates at q=0,1."""

from adjacent_ideal_modular_a2_scan import run


if __name__ == "__main__":
    for ratio in (-3, -2, -1, 0, 1, 2, 3, 4, 5):
        print(
            run(
                additive_bound=2,
                spectral_bound=1,
                node_count=3,
                jet_count=3,
                spectral_base=1,
                spectral_ratio=ratio,
                full_only=True,
                stop_at_flag_rank=True,
            )
        )
