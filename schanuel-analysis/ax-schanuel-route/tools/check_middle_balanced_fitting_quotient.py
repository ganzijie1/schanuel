import itertools
import random
import sympy as sp


def minors(matrix, k):
    rows = list(itertools.combinations(range(matrix.rows), k))
    cols = list(itertools.combinations(range(matrix.cols), k))
    return [matrix.extract(I, J).det() for I in rows for J in cols]


def gcd_list(values):
    out = 0
    for value in values:
        out = sp.gcd(out, int(value))
    return abs(out)


def v_p(n, p):
    n = abs(int(n))
    out = 0
    while n and n % p == 0:
        out += 1
        n //= p
    return out


def main():
    rng = random.Random(988)
    for r in (2, 4, 6):
        k = r // 2
        slopes = sorted(rng.randint(0, 8) for _ in range(r))
        K = sp.diag(*[7 ** a for a in slopes])
        j = gcd_list(minors(K, k))
        assert v_p(j, 7) == sum(slopes[:k])
        q_degree = v_p(K.det(), 7) - 2 * v_p(j, 7)
        expected = 2 * sum(slopes[k:]) - sum(slopes)
        assert q_degree == expected

        for scalar in (2, 7, 11):
            scaled = scalar * K
            j_scaled = gcd_list(minors(scaled, k))
            # Compare the rational ideal coordinate det/J^2.
            assert sp.Rational(scaled.det(), j_scaled ** 2) == sp.Rational(K.det(), j ** 2)

        # Unimodular row and column operations preserve the determinantal ideal.
        U = sp.eye(r)
        V = sp.eye(r)
        for i in range(r - 1):
            U[i, i + 1] = rng.randint(-3, 3)
            V[i + 1, i] = rng.randint(-3, 3)
        moved = U * K * V
        assert gcd_list(minors(moved, k)) == j
        assert abs(int(moved.det())) == abs(int(K.det()))

    print("middle balanced Fitting quotient: PASS")


if __name__ == "__main__":
    main()

