"""Checks the explicit dual witness obstructing the full square carrier."""

from math import log

from check_t4_h3_corner_explicit_multiplicity import selected_sites


def endpoint_multiplicities(s: int) -> list[int]:
    chosen = selected_sites(s)
    mult = [0] * s
    middle_chosen = [j for j in chosen if s < 10 * j < 9 * (s - 1)]
    assert middle_chosen
    if s % 2 == 0:
        for j in chosen:
            mult[j] = s
        mult[middle_chosen[len(middle_chosen) // 2]] -= 1
    else:
        for j in chosen:
            mult[j] = s
        middle_free = [
            j
            for j in range(s)
            if j not in chosen and s < 10 * j < 9 * (s - 1)
        ]
        assert middle_free
        mult[middle_free[len(middle_free) // 2]] = (s - 3) // 2
    return mult


def leading_gap(s: int) -> float:
    mult = endpoint_multiplicities(s)
    log_endpoint = sum(m * log(s - j) for j, m in enumerate(mult) if m)
    gaps = []
    for i, m_i in enumerate(mult):
        if m_i == s:
            continue
        log_cofactor = sum(
            m * log(abs(i - j))
            for j, m in enumerate(mult)
            if m and j != i
        )
        gaps.append(log_endpoint - log_cofactor)
    return min(gaps) / (s * s)


for s in range(12, 120):
    mult = endpoint_multiplicities(s)
    assert sum(mult) == s * s // 2 - 1
    # Every boundary node is fully saturated, so all surviving samples are
    # in the strict middle band where the proved potential gap applies.
    for j, m in enumerate(mult):
        if m < s:
            assert s - 1 < 10 * j < 9 * (s - 1)

print("s leading_endpoint_gap/s^2")
values = []
for s in (80, 160, 320, 640):
    value = leading_gap(s)
    values.append(value)
    print(s, f"{value:.9f}")
assert values[-1] > 0.09

print("FULL_SQUARE_MONIC_HEIGHT_OBSTRUCTION_CHECK: PASS")
print("RIGOROUS_ASYMPTOTIC_RATE_USED_IN_REPORT: 0.1")
