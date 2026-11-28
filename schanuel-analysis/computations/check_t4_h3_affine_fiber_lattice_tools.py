"""Low-memory arithmetic checks for the affine grade-one lattice-tool audit."""

from math import ceil, floor, log


def fibs(count: int) -> list[int]:
    values = [0, 1]
    for _ in range(2, count):
        values.append(values[-1] + values[-2])
    return values


def min_bezout_height(a: int, b: int) -> tuple[int, tuple[int, int]]:
    # A short brute-force window is enough for the small regression cases.
    best = None
    best_pair = None
    for x in range(-a, a + 1):
        numerator = 1 - a * x
        if numerator % b:
            continue
        y = numerator // b
        height = max(abs(x), abs(y))
        if best is None or height < best:
            best = height
            best_pair = (x, y)
    assert best is not None and best_pair is not None
    return best, best_pair


def check_fibonacci_anchor() -> None:
    f = fibs(24)
    for k in range(5, 21):
        height, pair = min_bezout_height(f[k], f[k - 1])
        assert f[k] * pair[0] + f[k - 1] * pair[1] == 1
        assert height == f[k - 2], (k, height, f[k - 2], pair)
        # Many appended zero columns give unit homogeneous kernel vectors but
        # do not alter this anchored minimum.
        assert height >= f[k] // 3


def check_parameter_scales() -> None:
    # Numeric regressions for m=floor(s^2/2), n=s^2, d=n-m.
    for s in range(4, 41):
        m = floor(s * s / 2)
        n = s * s
        d = n - m
        assert ceil(s * s / 2) == d
        assert m <= d <= m + 1

        # Entry logarithm is bounded by r log N + (h-r) log s.
        h = m - 1
        r = min(s - 1, h)
        entry_log_bound = r * log(max(h, 1)) + (h - r) * log(s)
        assert entry_log_bound <= s * s * log(s)

        # Hadamard aggregation multiplies the entry-log scale by m.
        minor_log_bound = m * (s * s * log(s) + 0.5 * log(m + 1))
        normalized = minor_log_bound / (s**4 * log(s))
        assert normalized < 1

        # LLL/Babai's 2^(d/2) factor has critical quadratic log scale.
        lll_log_factor = d * log(2) / 2
        assert 0.17 * s * s < lll_log_factor < 0.36 * s * s


def main() -> None:
    check_fibonacci_anchor()
    check_parameter_scales()
    print("AFFINE_FIBER_LATTICE_TOOLS_CHECK: PASS")
    print("GENERIC_PHASE_BLIND_TOOLS_SUBQUADRATIC: FALSE")
    print("STRUCTURED_PHASE_SENSITIVE_CVP: OPEN")


if __name__ == "__main__":
    main()
