import math


def v_factorial(n, p):
    out = 0
    q = p
    while q <= n:
        out += n // q
        q *= p
    return out


def v_F(n, p):
    return sum(v_factorial(j, p) for j in range(1, n))


def log_F(n):
    return sum(math.lgamma(j + 1) for j in range(1, n))


def katz_slopes(r):
    return [i + v_factorial(i, 7) for i in range(r)]


def main():
    first_strict = None
    for r in range(2, 402, 2):
        k = r // 2
        v7_q = 6 * v_F(k, 7) + 2 * v_F(3 * k, 7) - 6 * v_F(2 * k, 7)
        assert v7_q >= 0
        slopes = katz_slopes(r)
        required = 2 * sum(slopes[-k:]) - sum(slopes)
        if v7_q < required and first_strict is None:
            first_strict = r
        if r >= 80:
            assert v7_q < required

    r = 2000
    k = r // 2
    log_q = 6 * log_F(k) + 2 * log_F(3 * k) - 6 * log_F(2 * k)
    slopes = katz_slopes(r)
    required = 2 * sum(slopes[-k:]) - sum(slopes)
    gap = required * math.log(7) - log_q
    expected = 7 * math.log(7) / 24 - 9 * math.log(3) / 4 + 3 * math.log(2)
    assert gap / (r * r) > 0.16
    assert abs(gap / (r * r) - expected) < 0.01
    print("universal balanced coefficient no-go: PASS")
    print("first checked strict rank:", first_strict)
    print("asymptotic gap per r^2:", gap / (r * r))


if __name__ == "__main__":
    main()

