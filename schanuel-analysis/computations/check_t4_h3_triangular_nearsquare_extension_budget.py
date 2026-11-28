import math


def data(s):
    q = s * (s + 1) // 2
    n = s * s // 2
    d = q - n
    labels = []
    log_delta = []
    log_ratio = []
    for j in range(s):
        diagonal_base = sum((s - i) * math.log(j - i) for i in range(j))
        anchor_base = sum(
            (s - i) * math.log((s - i) / (j - i)) for i in range(j)
        )
        a = s - j
        for r in range(a):
            labels.append((j, r))
            log_delta.append(diagonal_base + math.lgamma(r + 1))
            log_ratio.append(
                anchor_base + r * math.log(a) - math.lgamma(r + 1)
            )
    return q, n, d, labels, log_delta, log_ratio


for s in range(2, 101):
    q, n, d, labels, _, _ = data(s)
    assert q == s * (s + 1) // 2
    assert d == (s + 1) // 2
    assert n / d == (s if s % 2 == 0 else s - 1)
    tail = labels[-d:]
    assert max(s - j for j, _ in tail) <= math.ceil(math.sqrt(2 * d)) + 1


# The normalized tail average tends to -1/4 after subtracting (1/2) log s.
tail_errors = []
ratio_constants = []
tail_ratio_constants = []
for s in (100, 200, 400, 800):
    _, _, d, _, log_delta, log_ratio = data(s)
    tail_average = sum(log_delta[-d:]) / d
    tail_errors.append(tail_average / (s * s) - 0.5 * math.log(s))
    ratio_constants.append(max(log_ratio) / (s * s))
    tail_ratio_constants.append(max(log_ratio[-d:]) / (s * s))

assert all(tail_errors[i] < tail_errors[i + 1] for i in range(len(tail_errors) - 1))
assert -0.34 < tail_errors[0] < -0.28
assert -0.29 < tail_errors[-1] < -0.25
assert all(ratio_constants[i] < ratio_constants[i + 1] for i in range(len(ratio_constants) - 1))
assert 0.49 < ratio_constants[0] < 0.51
assert 0.50 < ratio_constants[-1] < 0.51
assert all(
    tail_ratio_constants[i] > tail_ratio_constants[i + 1]
    for i in range(len(tail_ratio_constants) - 1)
)
assert tail_ratio_constants[-1] < 0.04


def rate(alpha):
    return 0.5 * (
        alpha * (1 - alpha)
        - (1 - alpha) ** 2 * math.log(1 - alpha)
        - alpha * (2 - alpha) * math.log(alpha)
    )


grid = [i / 1_000_000 for i in range(1, 1_000_000)]
imax = max(range(len(grid)), key=lambda i: rate(grid[i]))
alpha_star = grid[imax]
rate_star = rate(alpha_star)
assert abs(alpha_star - 0.361896257) < 2e-6
assert abs(rate_star - 0.508198846) < 2e-9

print("TRIANGULAR_NEARSQUARE_EXTENSION_BUDGET_CHECK: PASS")
print("TAIL_ERRORS:", [round(x, 9) for x in tail_errors])
print("ANCHOR_RATE_CONSTANTS:", [round(x, 9) for x in ratio_constants])
print("TAIL_ANCHOR_RATE_CONSTANTS:", [round(x, 9) for x in tail_ratio_constants])
print("RATE_MAX:", round(alpha_star, 9), round(rate_star, 9))
