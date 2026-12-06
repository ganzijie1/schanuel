"""Symbolic unit elimination for the affine three-channel residual cone."""

import sympy as sp


def main() -> None:
    P0, P1, P2 = sp.symbols("P0 P1 P2", nonzero=True)
    Q0, Q1, Q2, y, mu = sp.symbols("Q0 Q1 Q2 y mu")
    P = [P0, P1, P2]
    Q = [Q0, Q1, Q2]
    nu = [P[i] - y * Q[i] for i in range(3)]
    residual = [nu[i] + P[i] * mu for i in range(3)]
    mu_prime = mu + nu[0] / P0

    assert sp.simplify(residual[0] - P0 * mu_prime) == 0
    for i in (1, 2):
        eliminated = sp.simplify(residual[i] - P[i] / P0 * residual[0])
        cross = sp.simplify((P0 * nu[i] - P[i] * nu[0]) / P0)
        source_plucker = sp.simplify(-y * (P0 * Q[i] - P[i] * Q0) / P0)
        assert sp.simplify(eliminated - cross) == 0
        assert sp.simplify(cross - source_plucker) == 0

    print("affine three-channel residual cone splits into residual and source blocks: passed")


if __name__ == "__main__":
    main()
