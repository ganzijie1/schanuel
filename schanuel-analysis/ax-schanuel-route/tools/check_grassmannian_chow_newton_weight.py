from fractions import Fraction
from itertools import combinations


def v_factorial(n, p):
    out = 0
    q = p
    while q <= n:
        out += n // q
        q *= p
    return out


def check_rank(r, enumerate_subsets=True):
    k = r // 2
    slopes = [i + v_factorial(i, 7) for i in range(r)]
    mean_by_symmetry = Fraction(k * sum(slopes), r)
    C = sum(slopes[-k:])
    m = sum(slopes[:k])
    if enumerate_subsets:
        weights = [sum(slopes[i] for i in J) for J in combinations(range(r), k)]
        assert max(weights) == C and min(weights) == m
        mean_by_subsets = Fraction(sum(weights), len(weights))
        assert mean_by_subsets == mean_by_symmetry
    S = Fraction(C) - mean_by_symmetry
    chow_ratio = S / (C - m)

    shifted = [a + 17 for a in slopes]
    C2, m2 = sum(shifted[-k:]), sum(shifted[:k])
    S2 = Fraction(C2) - Fraction(k * sum(shifted), r)
    assert C2 - m2 == C - m
    assert S2 == S
    assert S2 / (C2 - m2) == chow_ratio
    return chow_ratio


def main():
    ratios = []
    for r in range(4, 21):
        ratio = check_rank(r)
        assert 0 < ratio < 1
        ratios.append((r, ratio))
    assert abs(float(check_rank(400, enumerate_subsets=False)) - 0.5) < 0.01
    print("grassmannian Chow/Newton identities: PASS")
    print("sample ratios:", [(r, str(q)) for r, q in ratios[-5:]])


if __name__ == "__main__":
    main()
