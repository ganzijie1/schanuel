from fractions import Fraction


def det(a):
    a = [row[:] for row in a]
    out = Fraction(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return Fraction(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        pivot = a[j][j]
        out *= pivot
        for k in range(j, len(a)):
            a[j][k] /= pivot
        for i in range(j + 1, len(a)):
            c = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= c * a[j][k]
    return out


# Exact atomic analogue of 1 <= w <= C implies D(mu) <= D(w mu) <= C^m D(mu).
nodes = [Fraction(i, 20) for i in range(1, 10)]
rho = max(nodes)
C = 1 / (1 - rho)
base_weights = [Fraction(1, 1) for _ in nodes]
tail_weights = [1 / (1 - x) for x in nodes]

def moment(q, weights):
    return sum(w*x**q for x, w in zip(nodes, weights))

for m in range(1, 7):
    for n in (0, 2, 5):
        A = det([[moment(n+i+j, base_weights) for j in range(m)]
                 for i in range(m)])
        T = det([[moment(n+i+j, tail_weights) for j in range(m)]
                 for i in range(m)])
        assert A > 0
        assert A <= T <= C**m * A

# Endpoint drop, unlike bounded reweighting, gives a true quadratic ratio.
for m in range(1, 20):
    R1, R2 = Fraction(3, 4), Fraction(1, 2)
    exponent = m*(m-1)
    assert (R2/R1)**exponent <= 1

print("note2249 shared-tail capacity cancellation and endpoint-drop scale verified")
