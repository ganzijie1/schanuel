"""Audit the Roy inequality delta=2u-t0-t1 > s1."""

from __future__ import annotations

from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class Parameters:
    t0: float
    t1: float
    s0: float
    s1: float
    u: float

    def admissible(self) -> bool:
        return (
            max(1.0, self.t0, 2.0 * self.t1) < min(self.s0, 2.0 * self.s1)
            and max(self.s0, self.s1 + self.t1) < self.u
            and self.u < (1.0 + self.t0 + self.t1) / 2.0
        )

    @property
    def height_minus_seed(self) -> float:
        return 2.0 * self.u - self.t0 - self.t1 - self.s1


def main() -> None:
    standard = Parameters(1.2, 0.5, 1.25, 0.7, 1.3)
    assert standard.admissible()
    print(f"standard delta-s1={standard.height_minus_seed:.6f}")

    rng = Random(20261125)
    minimum = float("inf")
    accepted = 0
    for _ in range(500_000):
        p = Parameters(
            t0=rng.uniform(0.05, 1.95),
            t1=rng.uniform(0.05, 0.95),
            s0=rng.uniform(0.1, 2.0),
            s1=rng.uniform(0.1, 1.2),
            u=rng.uniform(0.2, 2.0),
        )
        if not p.admissible():
            continue
        accepted += 1
        minimum = min(minimum, p.height_minus_seed)
        assert p.height_minus_seed > 0.0
    print(f"accepted={accepted} sampled_min_margin={minimum:.9f}")


if __name__ == "__main__":
    main()
