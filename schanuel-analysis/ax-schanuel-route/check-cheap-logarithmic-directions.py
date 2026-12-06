from math import inf


log_radius = 1.4763359659736186


def gap(rank: int) -> float:
    denominator_floor = 1.5 - 11 / (2 * rank * rank)
    ideal_threshold = (1 - 1 / rank) * log_radius
    return denominator_floor - ideal_threshold


assert gap(4) > 0
assert 1.5 - log_radius > 0

# The only critical point on the positive real axis is a maximum.
critical_rank = 11 / log_radius
assert critical_rank > 4
assert gap(round(critical_rank)) > gap(4)

minimum_checked = min((gap(rank), rank) for rank in range(4, 10001))
assert minimum_checked[0] > 0

print("gap at rank 4 =", gap(4))
print("critical rank =", critical_rank)
print("asymptotic gap =", 1.5 - log_radius)
print("smallest checked gap =", minimum_checked)
