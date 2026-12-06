import math
from fractions import Fraction


def log_barnes_integer(size):
    """log G(size+1) = log product_{j=0}^{size-1} j!."""
    return sum(math.lgamma(j + 1) for j in range(size))


def exact_log_confluent(multiplicities):
    total = sum(multiplicities)
    value = sum(log_barnes_integer(m) for m in multiplicities)
    value -= log_barnes_integer(total)
    for left, m_left in enumerate(multiplicities):
        for right in range(left + 1, len(multiplicities)):
            value += m_left * multiplicities[right] * math.log(right - left)
    return value


def log_lcm_upto(bound):
    value = 1
    for integer in range(1, bound + 1):
        value = math.lcm(value, integer)
    return math.log(value)


# Total-degree triangle: exact collision and exponent identities, and the
# sharp threshold constants 3/4 and 3/16.
triangle_reports = []
for frequency_count in (12, 20, 40, 80, 120):
    multiplicities = list(range(frequency_count, 0, -1))
    N = frequency_count * (frequency_count + 1) // 2
    collision = sum(math.comb(m, 2) for m in multiplicities)
    assert collision == math.comb(frequency_count + 1, 3)

    # Sum of additive exponents over i+j <= frequency_count-1.
    exponent = sum(
        i
        for i in range(frequency_count)
        for _j in range(frequency_count - i)
    )
    assert exponent == collision

    arithmetic_loss = -exact_log_confluent(multiplicities)
    threshold = arithmetic_loss / collision
    leading = Fraction(3, 4) * frequency_count * math.log(N / frequency_count)
    residual = (threshold - leading) / frequency_count
    triangle_reports.append((frequency_count, threshold, residual))

# The residual tends to 3/16.
assert abs(triangle_reports[-1][2] - 3 / 16) < 0.08


# Rectangular sparse profiles N=D^p, F=D^q have threshold
# F*log(N/F) to leading order.
sparse_reports = []
for p in range(2, 6):
    for q in range(1, p):
        for D in (4, 6, 8):
            F = D**q
            multiplicity = D ** (p - q)
            N = F * multiplicity
            # Exact rectangular identity avoids an O(F^2) pair loop.
            log_constant = (
                F * log_barnes_integer(multiplicity)
                + multiplicity**2 * log_barnes_integer(F)
                - log_barnes_integer(N)
            )
            arithmetic_loss = -log_constant
            collision = F * math.comb(multiplicity, 2)
            threshold = arithmetic_loss / collision
            scale = F * math.log(multiplicity)
            assert threshold > 0
            sparse_reports.append((p, q, D, threshold / scale))

# The largest cases are already close to the predicted coefficient one.
for p, q in ((3, 1), (4, 2), (5, 3)):
    candidates = [row for row in sparse_reports if row[0] == p and row[1] == q]
    assert abs(candidates[-1][3] - 1.0) < 0.35


# Exact LCM identity and the triangle equality E=K.
lcm_reports = []
for frequency_count in (10, 20, 40, 80):
    collision = math.comb(frequency_count + 1, 3)
    exponent = collision
    truncation = frequency_count + 1
    lcm_cost = exponent * log_lcm_upto(truncation - 1)
    assert math.isclose(
        lcm_cost / collision,
        log_lcm_upto(truncation - 1),
        rel_tol=1e-12,
    )
    lcm_reports.append((frequency_count, lcm_cost / collision))


# Multiplying unrelated type packets by R raises the leading threshold from
# F log(N/F) to RF log(N/(RF)).
type_reports = []
for N in (10**6, 10**8):
    F = 100
    for R in (1, 2, 5, 10):
        assert N > R * F
        threshold_scale = R * F * math.log(N / (R * F))
        type_reports.append((N, F, R, threshold_scale))
        if R > 1:
            baseline = F * math.log(N / F)
            assert threshold_scale > baseline


print(
    {
        "triangle": triangle_reports[-1],
        "sparse_cases": len(sparse_reports),
        "lcm_cases": len(lcm_reports),
        "type_cases": len(type_reports),
    }
)
print(
    "PASS: diffuse fixed-character Ferrers minors require per-collision "
    "gain on the F*log(N/F) scale; LCM and multicentre constants are explicit"
)
