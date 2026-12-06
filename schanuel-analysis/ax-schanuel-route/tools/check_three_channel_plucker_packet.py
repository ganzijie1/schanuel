"""Exact checks for the algebraic small Plücker packet in Note 842."""

import sympy as sp

from check_three_channel_pade_frame import pair, rows, x


def order_at_zero(polynomial):
    poly = sp.Poly(sp.expand(polynomial), x)
    return min(monomial[0] for monomial, coefficient in poly.terms())


def shifted_derivative(polynomial, order: int):
    result = polynomial
    for _ in range(order):
        result = sp.diff(result, x) + result
    return sp.expand(result)


def main() -> None:
    for L in range(3, 9):
        for m in range(min(L - 1, 4)):
            N = 2 * L - m - 2
            s = N + 1
            us = [L - j for j in range(m + 3)]
            vs = [N - u for u in us]
            basis = [pair(u, v) for u, v in zip(us, vs)]
            matrix = sp.Matrix([
                [rows(u, N, m)[r] for u in us]
                for r in range(m + 3)
            ])

            channels = []
            for index in range(3):
                target = sp.zeros(m + 3, 1)
                target[index] = 1
                weights = matrix.inv() * target
                P = sp.expand(sum(w * pq[0] for w, pq in zip(weights, basis)))
                Q = sp.expand(sum(w * pq[1] for w, pq in zip(weights, basis)))
                channels.append((P, Q))

            A = [
                sp.Matrix([[sp.diff(P, x, k) for P, Q in channels]])
                for k in range(3)
            ]
            B = [
                sp.Matrix([[shifted_derivative(Q, k) for P, Q in channels]])
                for k in range(3)
            ]
            assert sp.Matrix.vstack(*B).subs(x, 0) == sp.eye(3)

            packet = []
            for k in range(3):
                for ell in range(3):
                    if k == ell:
                        continue
                    determinant = sp.expand(sp.Matrix.vstack(A[k], B[k], B[ell]).det())
                    packet.append((k, ell, determinant))

            nonzero = [(k, ell, value) for k, ell, value in packet if value != 0]
            assert nonzero
            assert min(order_at_zero(value) + k for k, ell, value in nonzero) == s

    print("three-channel algebraic Plucker packet is nonzero and Pade-small: passed")


if __name__ == "__main__":
    main()

