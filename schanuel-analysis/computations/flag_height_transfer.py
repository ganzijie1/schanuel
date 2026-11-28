"""Dynamic height transfer for the nested-tail flag monomials."""

from __future__ import annotations


def height_distribution(steps: int) -> dict[int, int]:
    distribution = {0: 1}
    for _ in range(steps):
        following: dict[int, int] = {}
        for height, multiplicity in distribution.items():
            for next_height in range(height + 3):
                total_exponent = height + 2 - next_height
                color_count = total_exponent + 1
                following[next_height] = (
                    following.get(next_height, 0)
                    + multiplicity * color_count
                )
        distribution = following
    return distribution


def top_exponent_distribution(additive_bound: int) -> dict[int, int]:
    n = additive_bound + 1
    incoming = height_distribution(n - 1)
    return {
        height + 2: multiplicity * (height + 3)
        for height, multiplicity in incoming.items()
    }


if __name__ == "__main__":
    for bound in range(1, 6):
        top = top_exponent_distribution(bound)
        total = sum(top.values())
        assert total == height_distribution(bound + 1)[0]
        print(f"A={bound} top={top} total={total}")
