"""Exact checks for the algebraic Padé cokernel framing in Note 845."""

import sympy as sp

from check_three_channel_pade_frame import pair, rows, x, y


def build_channels(L: int, m: int):
    N = 2 * L - m - 2
    us = [L - j for j in range(m + 3)]
    vs = [N - u for u in us]
    basis = [pair(u, v) for u, v in zip(us, vs)]
    matrix = sp.Matrix([
        [rows(u, N, m)[r] for u in us]
        for r in range(m + 3)
    ])
    result = []
    for index in range(3):
        target = sp.zeros(m + 3, 1)
        target[index] = 1
        weights = matrix.inv() * target
        P = sp.expand(sum(w * pq[0] for w, pq in zip(weights, basis)))
        Q = sp.expand(sum(w * pq[1] for w, pq in zip(weights, basis)))
        result.append((P, Q))
    return result


def main() -> None:
    E = sp.symbols("E")
    for L in range(3, 6):
        for m in range(min(L - 1, 2)):
            channels = build_channels(L, m)
            P = sp.Matrix([[pair_[0] for pair_ in channels]])
            Q = sp.Matrix([[pair_[1] for pair_ in channels]])
            S = sp.Matrix.vstack(
                P,
                sp.Matrix([[-(sp.diff(value, x, 2) + sp.diff(value, x)) for value in P]]),
                sp.Matrix([[-sp.diff(value, x) for value in P]]),
            )
            Sigma = sp.Matrix.vstack(S, -y * Q)
            determinant = sp.expand(S.det())
            beta = sp.Matrix.hstack(y * Q * S.adjugate(), sp.Matrix([[determinant]]))
            assert sp.simplify(beta * Sigma) == sp.zeros(1, 3)

            expected_base = sp.Matrix([[1, 0, 0, 1]])
            normalized_base = sp.simplify(beta.subs({x: 0, y: 1}) / determinant.subs(x, 0))
            assert normalized_base == expected_base

            period = sp.Matrix([[y * E, 0, 0, 1]])
            remainder = sp.Matrix([[y * (E * pair_[0] - pair_[1]) for pair_ in channels]])
            assert sp.simplify(period * Sigma - remainder) == sp.zeros(1, 3)

            difference_top = (
                determinant * period[:, :3] - beta[:, :3]
            )
            assert sp.simplify(
                difference_top * S - determinant * remainder
            ) == sp.zeros(1, 3)

    print("Pade lift cokernel has the exact algebraic/period framing bridge: passed")


if __name__ == "__main__":
    main()
