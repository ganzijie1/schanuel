"""Exact column-level split for the open intertwining in Note 1788."""

import sympy as s


y, b, q = s.symbols("y b q")


def theta(expression):
    return s.expand(b * s.diff(expression, b))


def shifted_theta(expression, shift, power):
    answer = expression
    for _ in range(power):
        answer = s.expand(shift * answer + theta(answer))
    return answer


def cardinal(m, h):
    return s.prod((y - j) / (h - j) for j in range(m + 1) if j != h)


if __name__ == "__main__":
    for m in range(2, 10):
        S = s.expand(sum(cardinal(m, h) * b**h for h in range(m + 1)))

        # Negative-binomial interpolation remainder below the grid.
        for ss in range(1, m + 3):
            sampled = s.expand(S.subs(y, -ss))
            tail = sum(s.binomial(m + j, m) * b**j for j in range(ss))
            error = b**(-ss) * (1 - b)**(m + 1) * tail
            assert s.cancel(b**(-ss) - sampled - error) == 0

            # Closed cardinal values and their logarithmic derivatives.
            for h in range(m + 1):
                value = ((-1)**h * s.rf(ss, m + 1)
                         / ((ss + h) * s.factorial(h) * s.factorial(m - h)))
                assert s.simplify(cardinal(m, h).subs(y, -ss) - value) == 0
                harmonic = -sum(s.Rational(1, ss + j)
                                for j in range(m + 1) if j != h)
                derivative = s.diff(cardinal(m, h), y).subs(y, -ss)
                assert s.simplify(derivative - value * harmonic) == 0

        # R_q(a)_nu=(q+theta)^nu S(a-q).  Differentiate at q=d while
        # remembering that y=a-q.  This is the exact ordinary/normalization
        # split used for both overlap columns.
        d = m - 2
        for jj in (0, 1):
            for nu in range(m):
                direct = sum(
                    cardinal(m, h).subs(y, jj) * b**h * (d + h)**nu
                    for h in range(m + 1)
                )
                assert s.expand(direct - b**jj * (d + jj)**nu) == 0

                ordinary = shifted_theta(s.diff(S, y).subs(y, jj), d, nu)
                normalization = (nu * shifted_theta(S.subs(y, jj), d, nu - 1)
                                 if nu else 0)
                split = s.expand(normalization - ordinary)

                # Direct differentiation of sum l_h(a-q)b^h(q+h)^nu.
                direct_derivative = sum(
                    (-s.diff(cardinal(m, h), y).subs(y, jj)
                     * b**h * (d + h)**nu
                     + (nu * cardinal(m, h).subs(y, jj) * b**h
                        * (d + h)**(nu - 1) if nu else 0))
                    for h in range(m + 1)
                )
                assert s.expand(split - direct_derivative) == 0

    # Determinantal row-translation identity.  Exact rational packets are
    # enough to audit the multilinear algebra; the proof is trace(N)=0.
    for m in range(2, 7):
        qq = s.Rational(2, 3)
        bb = s.Rational(5, 2)
        uu = s.Rational(7, 3)
        zz = s.Rational(11, 5)

        def moment(value):
            return s.Matrix([value**nu for nu in range(m)])

        nodes = [q + h for h in range(m + 1)]
        lagrange = [s.prod((s.Symbol("w") - nodes[j]) / (nodes[h] - nodes[j])
                           for j in range(m + 1) if j != h)
                    for h in range(m + 1)]
        w = s.Symbol("w")
        moving = sum((bb**h * lagrange[h] * moment(q + h)
                      for h in range(m + 1)), s.zeros(m, 1))
        columns = [bb**a * moment(a) - uu * moving.subs(w, a)
                   for a in range(1, m)]
        derivatives = [s.diff(column, q).subs(q, qq) for column in columns]
        columns = [column.subs(q, qq) for column in columns]
        N = s.zeros(m)
        for nu in range(1, m):
            N[nu, nu - 1] = nu
        deltas = [derivatives[a] - N * columns[a] for a in range(m - 1)]
        last = moment(zz)
        direct = sum(
            s.Matrix.hstack(*(columns[:a] + [derivatives[a]]
                              + columns[a + 1:] + [last])).det()
            for a in range(m - 1)
        )
        ordinary = sum(
            s.Matrix.hstack(*(columns[:a] + [deltas[a]]
                              + columns[a + 1:] + [last])).det()
            for a in range(m - 1)
        )
        translated_last = s.Matrix.hstack(*(columns + [N * last])).det()
        assert s.simplify(direct - ordinary + translated_last) == 0

    print("PASS: remainder, overlap split, and determinant translation identity")
