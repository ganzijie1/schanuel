"""Check the transverse/block exponent conservation law on Roy parameters."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RoyTuple:
    t0: float
    t1: float
    s0: float
    s1: float
    u: float

    @property
    def h_j(self) -> float:
        return 1.0 + self.t0 + self.t1 - 2.0 * self.u

    def admissible(self) -> bool:
        return (
            max(1.0, self.t0, 2.0 * self.t1) < min(self.s0, 2.0 * self.s1)
            and max(self.s0, self.s1 + self.t1) < self.u
            and self.u < (1.0 + self.t0 + self.t1) / 2.0
        )

    def allocation(self, transverse: float, epsilon: float = 1e-6) -> tuple[float, float, float]:
        """Return minimum block width, maximum block count, and total modes."""
        block_width = transverse + 2.0 * self.u - 1.0 - self.t0 + epsilon
        block_count = self.t1 - block_width
        return block_width, block_count, transverse + block_count


def main() -> None:
    params = RoyTuple(t0=1.2, t1=0.5, s0=1.25, s1=0.7, u=1.3)
    assert params.admissible()
    print(f"h_J={params.h_j:.6f}")
    for transverse in (0.0, 0.04, 0.08):
        width, count, total = params.allocation(transverse)
        print(
            f"h={transverse:.2f} min_b={width:.6f} "
            f"max_c={count:.6f} h+c={total:.6f}"
        )
        assert total < params.h_j


if __name__ == "__main__":
    main()
