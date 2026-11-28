"""Regression audit for the uniform Roy AB-cost obstruction."""

from __future__ import annotations

from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class RoyTuple:
    t0: float
    t1: float
    s0: float
    s1: float
    u: float

    @property
    def h(self) -> float:
        return max(1.0, self.t0, 2.0 * self.t1)

    def admissible(self) -> bool:
        return (
            self.h < min(self.s0, 2.0 * self.s1)
            and max(self.s0, self.s1 + self.t1) < self.u
            and self.u < (1.0 + self.t0 + self.t1) / 2.0
        )

    def verify_no_bypass(self) -> None:
        assert self.admissible()
        total_degree = self.t0 + self.t1
        assert total_degree > 1.0
        assert self.u < total_degree
        assert self.s0 < total_degree


def main() -> None:
    examples = (
        RoyTuple(1.1, 0.6, 1.23, 0.64, 1.25),
        RoyTuple(1.2, 0.6, 1.28, 0.66, 1.30),
        RoyTuple(1.2, 0.6, 1.28, 0.66, 1.35),
        RoyTuple(1.4, 0.55, 1.43, 0.72, 1.45),
    )
    for item in examples:
        item.verify_no_bypass()
        print(
            {
                "tuple": item,
                "AB_exponent": item.t0 + item.t1,
                "smallness_gap": item.t0 + item.t1 - item.u,
                "jet_gap": item.t0 + item.t1 - item.s0,
            }
        )

    rng = Random(20261125)
    accepted = 0
    minimum_smallness_gap = float("inf")
    minimum_jet_gap = float("inf")
    for _ in range(500_000):
        item = RoyTuple(
            t0=rng.uniform(0.01, 2.5),
            t1=rng.uniform(0.01, 1.5),
            s0=rng.uniform(0.01, 2.5),
            s1=rng.uniform(0.01, 1.5),
            u=rng.uniform(0.01, 2.5),
        )
        if not item.admissible():
            continue
        accepted += 1
        item.verify_no_bypass()
        minimum_smallness_gap = min(
            minimum_smallness_gap, item.t0 + item.t1 - item.u
        )
        minimum_jet_gap = min(
            minimum_jet_gap, item.t0 + item.t1 - item.s0
        )
    print(
        {
            "accepted": accepted,
            "minimum_sampled_smallness_gap": minimum_smallness_gap,
            "minimum_sampled_jet_gap": minimum_jet_gap,
        }
    )


if __name__ == "__main__":
    main()
