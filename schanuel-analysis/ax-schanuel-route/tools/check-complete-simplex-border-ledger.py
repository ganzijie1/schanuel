import itertools
import math


def weak_compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first,) + tail


reports = []
for k in range(2, 6):
    for D in range(1, 9):
        interior = set()
        for degree in range(D + 1):
            interior.update(weak_compositions(degree, k))
        border = set(weak_compositions(D + 1, k))

        N = math.comb(D + k, k)
        B = math.comb(D + k, k - 1)
        assert len(interior) == N
        assert len(border) == B
        assert B * (D + 1) == k * N

        c = 3
        r = c * D
        exact_log_factorial_cost = B * math.lgamma(r + 1)
        linear_upper = c * k * D / (D + 1) * N * math.log(c * D)
        assert exact_log_factorial_cost <= linear_upper + 1e-9

        reports.append({"k": k, "D": D, "source": N, "border": B})

print({"cases": len(reports), "first": reports[:4], "last": reports[-4:]})
print("PASS: the complete simplex border has linear total factorial ledger")
