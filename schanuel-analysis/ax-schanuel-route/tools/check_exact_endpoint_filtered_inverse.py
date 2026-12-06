from fractions import Fraction
from random import Random


def det(a):
    a = [list(map(Fraction, row)) for row in a]
    n = len(a)
    out = Fraction(1)
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out = -out
        p = a[i][i]
        out *= p
        for j in range(i + 1, n):
            c = a[j][i] / p
            for k in range(i + 1, n):
                a[j][k] -= c * a[i][k]
    return out


def mmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def eye(n):
    return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def endpoint_matrix(T, q, coeff):
    # Rows m=T,...,T+q-1; columns n=T-q,...,T-1.
    return [[-coeff.get(m - n, lambda _: 0)(n)
             if 1 <= m - n <= q else Fraction(0)
             for n in range(T - q, T)]
            for m in range(T, T + q)]


def check_endpoint():
    rng = Random(995)
    for q in range(1, 8):
        for T in range(q, q + 9):
            coeff = {}
            for j in range(1, q + 1):
                a, b = rng.randint(-7, 7), rng.randint(-7, 7)
                coeff[j] = lambda n, a=a, b=b: Fraction(a * n + b)
            # Force nonzero top pivots in this sample.
            if any(coeff[q](n) == 0 for n in range(T - q, T)):
                coeff[q] = lambda n, q=q: Fraction(n + q + 1)
            bmat = endpoint_matrix(T, q, coeff)
            predicted = Fraction((-1) ** q)
            for n in range(T - q, T):
                predicted *= coeff[q](n)
            assert det(bmat) == predicted


def check_filtered_inverse():
    rng = Random(996)
    for d in range(1, 10):
        # C is strictly lower triangular, so C^d=0.
        c = [[Fraction(rng.randint(-4, 4)) if i > j else Fraction(0)
              for j in range(d)] for i in range(d)]
        ident = eye(d)
        b = madd(ident, c)
        power = eye(d)
        inv = [[Fraction(0) for _ in range(d)] for _ in range(d)]
        for k in range(d):
            sign = Fraction(-1 if k % 2 else 1)
            inv = madd(inv, [[sign * x for x in row] for row in power])
            power = mmul(power, c)
        assert power == [[Fraction(0) for _ in range(d)] for _ in range(d)]
        assert mmul(b, inv) == ident
        assert mmul(inv, b) == ident


if __name__ == "__main__":
    check_endpoint()
    check_filtered_inverse()
    print("PASS: exact endpoint determinant and filtered inverse identities")

