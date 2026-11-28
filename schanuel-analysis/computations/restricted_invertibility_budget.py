"""Exponent budget for the numerical-rank restricted-invertibility audit."""

from __future__ import annotations


def main() -> None:
    t0, t1, s0, s1, u = 1.2, 0.5, 1.25, 0.7, 1.3
    visible_growth = max(t0, s0, s1 + t1)
    epsilon = (u - 1.0) / 2.0
    numerical_rank = u + epsilon
    exceptional_codimension = 2.0 * u - 1.0

    print(f"subcritical normalization exponent={visible_growth:.6f}")
    print(f"numerical-rank exponent={numerical_rank:.6f}")
    print(f"exceptional-codimension exponent={exceptional_codimension:.6f}")
    print(f"gap={exceptional_codimension - numerical_rank:.6f}")

    assert visible_growth < u
    assert numerical_rank < exceptional_codimension


if __name__ == "__main__":
    main()
