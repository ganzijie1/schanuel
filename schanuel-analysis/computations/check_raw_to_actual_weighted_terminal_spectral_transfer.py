from fractions import Fraction
import random


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def matvec(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def inverse(a):
    n = len(a)
    aug = [list(map(Fraction, row)) + [Fraction(i == j) for j in range(n)]
           for i, row in enumerate(a)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if aug[i][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        p = aug[col][col]
        aug[col] = [v / p for v in aug[col]]
        for i in range(n):
            if i != col and aug[i][col]:
                q = aug[i][col]
                aug[i] = [x - q * y for x, y in zip(aug[i], aug[col])]
    return [row[n:] for row in aug]


def terminal_energy(d, g, e):
    # min x^T G x subject to D x=e equals e^T(D G^-1 D^T)^-1 e.
    middle = matmul(matmul(d, inverse(g)), transpose(d))
    z = matvec(inverse(middle), e)
    return sum(x * y for x, y in zip(e, z))


def quad(g, x):
    return sum(a * b for a, b in zip(x, matvec(g, x)))


def main():
    rng = random.Random(20261127)
    for _ in range(25):
        # Full-row-rank raw endpoint, positive diagonal raw metric.
        d = [[Fraction(1), Fraction(0), Fraction(rng.randint(-3, 3))],
             [Fraction(0), Fraction(1), Fraction(rng.randint(-3, 3))]]
        g = [[Fraction(rng.randint(1, 5)), 0, 0],
             [0, Fraction(rng.randint(1, 5)), 0],
             [0, 0, Fraction(rng.randint(1, 5))]]
        e = [Fraction(rng.randint(1, 3)), Fraction(rng.randint(1, 3))]

        # Nontrivial unimodular source and target changes.
        t = [[1, rng.randint(-2, 2), 0], [0, 1, rng.randint(-2, 2)], [0, 0, 1]]
        u = [[1, rng.randint(-2, 2)], [0, 1]]
        ti = inverse(t)
        d_act = matmul(matmul(u, d), ti)
        e_act = matvec(u, e)

        # Exact transported metric must preserve terminal energy.
        g_transport = matmul(matmul(transpose(ti), g), ti)
        mu_raw = terminal_energy(d, g, e)
        mu_transport = terminal_energy(d_act, g_transport, e_act)
        assert mu_transport == mu_raw

        # Scaling the transported metric realizes both sharp comparison ends.
        kappa = Fraction(rng.randint(2, 7))
        g_hi = [[kappa * v for v in row] for row in g_transport]
        g_lo = [[v / kappa for v in row] for row in g_transport]
        assert terminal_energy(d_act, g_hi, e_act) == kappa * mu_raw
        assert terminal_energy(d_act, g_lo, e_act) == mu_raw / kappa

        # Check the commuting square and metric identities on random vectors.
        x = [Fraction(rng.randint(-4, 4)) for _ in range(3)]
        assert matvec(d_act, matvec(t, x)) == matvec(u, matvec(d, x))
        tx = matvec(t, x)
        assert quad(g_transport, tx) == quad(g, x)

    report = open("RAW-TO-ACTUAL-WEIGHTED-TERMINAL-SPECTRAL-TRANSFER.md",
                  encoding="utf-8").read()
    required = [
        "RAW BOUND ALONE -> WeightedTerminalEstimate                 FALSE",
        "9/(2 kappa_N) <= mu_act,N <= 198 kappa_N",
        "RawActualTerminalComparison(N)",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Gate I / Schanuel                                           OPEN",
    ]
    for anchor in required:
        assert anchor in report, anchor
    print("RAW_TO_ACTUAL_WEIGHTED_TERMINAL_SPECTRAL_TRANSFER: PASS")


if __name__ == "__main__":
    main()
