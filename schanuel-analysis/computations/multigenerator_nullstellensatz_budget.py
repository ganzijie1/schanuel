"""Exponent audit for simultaneous arithmetic Nullstellensatz bounds."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RoyExponents:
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

    @property
    def certificate_exponent(self) -> float:
        # On a fixed curve the DKS leading term is degree * input height.
        return self.t0 + self.h


EXAMPLES = (
    RoyExponents(1.1, 0.6, 1.23, 0.64, 1.25),
    RoyExponents(1.2, 0.6, 1.28, 0.66, 1.3),
    RoyExponents(1.4, 0.55, 1.43, 0.72, 1.45),
)


def grid_audit() -> tuple[int, float]:
    checked = 0
    smallest_gap = float("inf")
    values = [i / 20 for i in range(1, 41)]
    for t0 in values:
        for t1 in values:
            for s0 in values:
                for s1 in values:
                    lower = max(s0, s1 + t1)
                    upper = (1 + t0 + t1) / 2
                    if lower >= upper:
                        continue
                    u = (lower + upper) / 2
                    p = RoyExponents(t0, t1, s0, s1, u)
                    if p.admissible():
                        checked += 1
                        gap = p.certificate_exponent - p.u
                        assert gap > 0
                        smallest_gap = min(smallest_gap, gap)
    return checked, smallest_gap


if __name__ == "__main__":
    for p in EXAMPLES:
        assert p.admissible(), p
        print(
            f"{p}: h={p.h:.3f}, dH exponent={p.certificate_exponent:.3f}, "
            f"Roy exponent={p.u:.3f}, gap={p.certificate_exponent-p.u:.3f}"
        )
    count, gap = grid_audit()
    print(f"admissible grid points={count}, smallest sampled gap={gap:.6f}")

