"""Exact checks for the boundary--Airy Padé frame in Note 841."""

from math import factorial

import sympy as sp


x, y, E = sp.symbols("x y E")


def falling(n: int, k: int):
    return sp.factorial(n) / sp.factorial(n - k)


def coefficient(u: int, N: int, k: int):
    if k > u:
        return sp.Integer(0)
    return sp.cancel(falling(u, k) / falling(N, k))


def pair(u: int, v: int):
    N = u + v
    P = sp.expand(sum(
        coefficient(u, N, k) * x**k / factorial(k)
        for k in range(u + 1)
    ))
    Q = sp.expand(sum(
        coefficient(v, N, k) * (-x)**k / factorial(k)
        for k in range(v + 1)
    ))
    return P, Q


def rows(u: int, N: int, m: int):
    result = [sp.Integer(1), coefficient(u, N, 1), coefficient(u, N, 2)]
    for r in range(m):
        result.append(sp.cancel(
            -coefficient(u, N, r + 3)
            - 2 * coefficient(u, N, r + 2)
            - coefficient(u, N, r + 1)
            + r * coefficient(u, N, r)
        ))
    return result


def main() -> None:
    for L in range(3, 9):
        for m in range(min(L - 1, 4)):
            N = 2 * L - m - 2
            us = [L - j for j in range(m + 3)]
            vs = [N - u for u in us]
            basis = [pair(u, v) for u, v in zip(us, vs)]
            M = sp.Matrix([
                [rows(u, N, m)[r] for u in us]
                for r in range(m + 3)
            ])

            leading = [sp.Integer(1), 1 / falling(N, 1), 1 / falling(N, 2)]
            leading += [-1 / falling(N, d) for d in range(3, m + 3)]
            vandermonde = sp.prod(
                us[j] - us[i]
                for i in range(m + 3)
                for j in range(i + 1, m + 3)
            )
            assert sp.cancel(M.det() - sp.prod(leading) * vandermonde) == 0

            channels = []
            for index in range(3):
                target = sp.zeros(m + 3, 1)
                target[index] = 1
                weights = M.inv() * target
                P = sp.expand(sum(w * pq[0] for w, pq in zip(weights, basis)))
                Q = sp.expand(sum(w * pq[1] for w, pq in zip(weights, basis)))
                channels.append((P, Q))

                defect = sp.expand(
                    -sp.diff(P, x, 3)
                    - 2 * sp.diff(P, x, 2)
                    + (x - 1) * sp.diff(P, x)
                )
                for r in range(m):
                    assert sp.diff(defect, x, r).subs(x, 0) == 0

            frame_columns = []
            for P, _ in channels:
                a0 = P.subs(x, 0)
                a1 = sp.diff(P, x).subs(x, 0)
                a2 = sp.diff(P, x, 2).subs(x, 0)
                frame_columns.append(sp.Matrix([a0, -(a2 + a1), -a1]))
            frame = sp.Matrix.hstack(*frame_columns)
            assert frame == sp.Matrix([[1, 0, 0], [0, -1, -1], [0, -1, 0]])
            assert frame.det() == -1

            P0, Q0 = channels[0]
            nu = sp.expand(P0 - y * Q0)
            assert nu.subs({x: 0, y: 1}) == 0
            assert sp.diff(nu, x).subs({x: 0, y: 1}) == 1
            assert sp.diff(nu, y).subs({x: 0, y: 1}) == -1
            mu = y * E - 1
            period = y * E * P0 - y * Q0
            assert sp.expand(period - (nu + P0 * mu)) == 0

    print("three-channel Pade boundary--Airy frame and residual identity: passed")


if __name__ == "__main__":
    main()

