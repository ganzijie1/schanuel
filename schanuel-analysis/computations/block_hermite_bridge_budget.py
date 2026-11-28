"""Parameter and exact-small-case audit for block Hermite interpolation."""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp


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

    def verify_barrier(self) -> None:
        assert self.admissible()
        ell = self.t0 + self.t1 - self.s0
        assert ell > 0
        assert self.s0 > self.t1
        loss_power = 2 * (self.t0 + self.t1)
        gain_power = self.t0 + self.t1 + self.u
        assert loss_power > gain_power


def collocation_determinant(A: int, B: int, K: int, L: int) -> sp.Expr:
    assert K * L == (A + 1) * (B + 1)
    x, z = sp.symbols("x z")
    rows = []
    for m in range(L):
        for k in range(K):
            row = []
            for j in range(B + 1):
                for i in range(A + 1):
                    value = sp.diff(z**i * sp.exp(j * z), z, k).subs(z, m * x)
                    value = sp.expand(value).subs(sp.exp(m * j * x), 2 ** (m * j))
                    row.append(value)
            rows.append(row)
    return sp.factor(sp.Matrix(rows).det())


if __name__ == "__main__":
    examples = (
        RoyExponents(1.1, 0.6, 1.23, 0.64, 1.25),
        RoyExponents(1.2, 0.6, 1.28, 0.66, 1.3),
        RoyExponents(1.4, 0.55, 1.43, 0.72, 1.45),
    )
    for example in examples:
        example.verify_barrier()
        ell = example.t0 + example.t1 - example.s0
        print(
            f"{example}: ell={ell:.3f}, loss={2*(example.t0+example.t1):.3f}, "
            f"gain={example.t0+example.t1+example.u:.3f}"
        )
    for case in ((1, 1, 2, 2), (2, 1, 3, 2), (1, 2, 3, 2), (1, 2, 2, 3)):
        print(f"{case}: {collocation_determinant(*case)}")

