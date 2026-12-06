"""Symbolic residual coefficient check for the Padé connection cross-symbol."""

import sympy as sp


def wedge(u, v):
    return sp.Matrix([
        u[0] * v[1] - u[1] * v[0],
        u[0] * v[2] - u[2] * v[0],
        u[1] * v[2] - u[2] * v[1],
    ])


def main() -> None:
    x, mu = sp.symbols("x mu")
    P = sp.Matrix([sp.Function(f"P{i}")(x) for i in range(3)])
    nu = sp.Matrix([sp.Function(f"nu{i}")(x) for i in range(3)])
    R = nu + P * mu
    D = lambda vector: vector.diff(x)

    omega = sp.simplify(wedge(P, D(R)) - wedge(D(P), R))
    expected = sp.simplify(
        wedge(P, D(nu)) - wedge(D(P), nu) + 2 * mu * wedge(P, D(P))
    )
    assert sp.simplify(omega - expected) == sp.zeros(3, 1)

    # Three-channel base jets: P(0)=e0 and DP(0)=e1.
    P0 = sp.Matrix([1, 0, 0])
    DP0 = sp.Matrix([0, 1, 0])
    assert 2 * wedge(P0, DP0) == sp.Matrix([2, 0, 0])

    print("Pade connection cross-symbol has primitive residual coefficient 2: passed")


if __name__ == "__main__":
    main()
