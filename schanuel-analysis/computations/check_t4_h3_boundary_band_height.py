"""Low-memory exact audit of width-one and sublinear boundary-band height."""

from fractions import Fraction
from math import comb, factorial, log

from flint import fmpq, fmpz_mat


def stirling_table(nmax: int, kmax: int) -> list[list[int]]:
    table = [[0] * (kmax + 1) for _ in range(nmax)]
    table[0][0] = 1
    for n in range(1, nmax):
        for k in range(1, min(n, kmax) + 1):
            table[n][k] = table[n - 1][k - 1] + k * table[n - 1][k]
    return table


def derivative_column(
    nrows: int, k: int, r: int, stirling: list[list[int]]
) -> list[int]:
    return [
        0
        if h < r
        else factorial(h) // factorial(h - r) * factorial(k) * stirling[h - r][k]
        for h in range(nrows)
    ]


def nearest_integer(value: fmpq) -> int:
    numerator = int(value.numerator)
    denominator = int(value.denominator)
    if numerator >= 0:
        return (numerator + denominator // 2) // denominator
    return -((-numerator + denominator // 2) // denominator)


def boundary_band_data(s: int):
    nrows = s * s // 2
    stirling = stirling_table(nrows, s)
    labels = [
        (k, r)
        for k in range(s)
        for r in range(s)
        if k + r <= s
    ]
    rows = [derivative_column(nrows, k, r, stirling) for k, r in labels]
    transpose = fmpz_mat(rows)
    hnf, transform = transpose.hnf(transform=True)
    basis = fmpz_mat(
        [[hnf[i, j] for j in range(nrows)] for i in range(nrows)]
    )
    anchor = fmpz_mat(
        nrows, 1, [factorial(s) * stirling[h][s] for h in range(nrows)]
    )
    coordinates = basis.transpose().solve(anchor)
    assert all(coordinates[i, 0].denominator == 1 for i in range(nrows))
    integral = fmpz_mat(nrows, 1, [int(coordinates[i, 0]) for i in range(nrows)])
    count = len(labels)
    particular = fmpz_mat(
        [[transform[i, j] for j in range(count)] for i in range(nrows)]
    ).transpose() * integral
    kernel = fmpz_mat(
        [
            [transform[nrows + i, j] for j in range(count)]
            for i in range(count - nrows)
        ]
    ).lll()
    return labels, rows, anchor, particular, kernel


def reduce_affine(particular: fmpz_mat, kernel: fmpz_mat) -> fmpz_mat:
    vector = fmpz_mat(particular)
    if kernel.nrows() == 0:
        return vector
    gram = kernel * kernel.transpose()
    center = gram.solve(-(kernel * vector))
    shift = fmpz_mat(
        kernel.nrows(), 1, [nearest_integer(center[i, 0]) for i in range(kernel.nrows())]
    )
    vector += kernel.transpose() * shift
    for _ in range(30):
        changed = False
        for i in range(kernel.nrows()):
            dot = sum(
                int(kernel[i, j]) * int(vector[j, 0]) for j in range(kernel.ncols())
            )
            norm = sum(int(kernel[i, j]) ** 2 for j in range(kernel.ncols()))
            quotient = nearest_integer(fmpq(-dot, norm))
            if quotient:
                for j in range(kernel.ncols()):
                    vector[j, 0] += quotient * kernel[i, j]
                changed = True
        if not changed:
            break
    return vector


def carrier_multiplicities(s: int) -> list[int]:
    """Multiplicities in the exponential-jet form of the carrier plus anchor."""
    return [s] + [s - j + 1 for j in range(1, s)] + [1]


def check_integral_normal_forms(s: int) -> None:
    monomial_labels = [
        (k, r)
        for k in range(s)
        for r in range(s)
        if k + r <= s
    ] + [(s, 0)]
    exponential_labels = set()
    for k, r in monomial_labels:
        exponential_labels.update((j, r) for j in range(k + 1))
    expected = {
        (j, r)
        for j in range(s + 1)
        for r in range(s)
        if j + r <= s
    }
    assert exponential_labels == expected
    assert [sum(j == node for j, _ in expected) for node in range(s + 1)] == (
        carrier_multiplicities(s)
    )

    # y(y-z)^(s-1): coefficient of z^(s-k)y^k for 1 <= k <= s.
    coefficients = {
        k: (-1) ** (s - k) * comb(s - 1, k - 1) for k in range(1, s + 1)
    }
    assert coefficients[s] == 1
    assert max(abs(value) for value in coefficients.values()) <= 2 ** (s - 1)


def multiply_truncated(left, right, degree):
    out = [Fraction(0) for _ in range(degree + 1)]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j <= degree:
                out[i + j] += a * b
    return out


def maximal_packet(s: int):
    """Partial-fraction maximal-contact packet, normalized at node s."""
    multiplicities = carrier_multiplicities(s)
    partial = {}
    for i, mi in enumerate(multiplicities):
        series = [Fraction(1)] + [Fraction(0)] * (mi - 1)
        for j, mj in enumerate(multiplicities):
            if i == j:
                continue
            gap = i - j
            factor = [
                Fraction((-1) ** n * comb(mj + n - 1, n), gap ** (mj + n))
                for n in range(mi)
            ]
            series = multiply_truncated(series, factor, mi - 1)
        for n, value in enumerate(series):
            pole_order = mi - n
            partial[i, pole_order] = value
    anchor = partial[s, 1]
    coefficients = {
        (i, pole_order - 1): value / anchor / factorial(pole_order - 1)
        for (i, pole_order), value in partial.items()
    }
    return multiplicities, coefficients


def verify_maximal_packet(s: int) -> None:
    multiplicities, coefficients = maximal_packet(s)
    dimension = sum(multiplicities)
    assert coefficients[s, 0] == 1
    top = abs(coefficients[0, multiplicities[0] - 1])
    assert abs(log(float(top)) - low_node_top_coefficient_log(s)) < 1e-12
    for h in range(dimension - 1):
        moment = Fraction(0)
        for (node, power), coefficient in coefficients.items():
            if h >= power:
                moment += (
                    coefficient
                    * (factorial(h) // factorial(h - power))
                    * node ** (h - power)
                )
        assert moment == 0


def low_node_top_coefficient_log(s: int, node: int = 0) -> float:
    multiplicities = carrier_multiplicities(s)
    value = -log(factorial(multiplicities[node] - 1))
    for j, multiplicity in enumerate(multiplicities[:-1]):
        value += multiplicity * log(s - j)
        if j != node:
            value -= multiplicity * log(abs(node - j))
    value -= log(s - node)
    return value


def multiply_by_linear_power(poly: list[int], root: int, power: int) -> list[int]:
    for _ in range(power):
        out = [0] * (len(poly) + 1)
        for degree, coefficient in enumerate(poly):
            out[degree] -= root * coefficient
            out[degree + 1] += coefficient
        poly = out
    return poly


def dual_polynomial(s: int) -> list[int]:
    poly = [1]
    poly = multiply_by_linear_power(poly, 1, s // 2)
    for node in range(2, s):
        poly = multiply_by_linear_power(poly, node, s - node + 1)
    return poly


def derivative_value(poly: list[int], order: int, point: int) -> int:
    value = 0
    for degree in range(order, len(poly)):
        falling = factorial(degree) // factorial(degree - order)
        value += poly[degree] * falling * point ** (degree - order)
    return value


def jet_values(poly: list[int], point: int, count: int) -> list[int]:
    work = list(poly)
    values = []
    for _ in range(count):
        value = 0
        for coefficient in reversed(work):
            value = value * point + coefficient
        values.append(value)
        work = [degree * work[degree] for degree in range(1, len(work))]
    return values


def check_dual_height_bound(s: int) -> float:
    poly = dual_polynomial(s)
    target = s * s // 2
    assert len(poly) - 1 == target - 1
    multiplicities = carrier_multiplicities(s)
    if s <= 12:
        for node in range(2, s):
            for order in range(multiplicities[node]):
                assert derivative_value(poly, order, node) == 0
    anchor_value = abs(jet_values(poly, s, 1)[0])
    boundary = max(abs(value) for node in (0, 1) for value in jet_values(poly, node, s))
    assert anchor_value > 0 and boundary > 0
    return log(anchor_value) - log(2 * s) - log(boundary)


def bandwidth_dual_polynomial(s: int, width: int):
    target = s * s // 2
    multiplicities = [min(s, s + width - node) for node in range(s)]
    high_degree = sum(multiplicities[width + 1 :])
    remainder = target - 1 - high_degree
    assert remainder >= 0
    poly = [0] * remainder + [1]
    for node in range(width + 1, s):
        poly = multiply_by_linear_power(poly, node, multiplicities[node])
    assert len(poly) - 1 == target - 1
    return poly, multiplicities, remainder


def check_bandwidth_dual(s: int, width: int, check_zeros: bool = False) -> float:
    poly, multiplicities, remainder = bandwidth_dual_polynomial(s, width)
    if check_zeros:
        for node in range(width + 1, s):
            jets = jet_values(poly, node, multiplicities[node])
            assert all(value == 0 for value in jets)
    anchor_value = abs(jet_values(poly, s, 1)[0])
    active = [
        abs(value)
        for node in range(width + 1)
        for value in jet_values(poly, node, s)
    ]
    boundary = max(active)
    assert anchor_value > 0 and boundary > 0
    assert remainder == s * s // 2 - 1 - (
        s * (s - 1) - width * (width + 1)
    ) // 2
    return log(anchor_value) - log(s * (width + 1)) - log(boundary)


EXPECTED = {
    # Filled from the deterministic exact computation below; these are
    # attainable upper bounds, not claims of shortest affine vectors.
    2: (1, 0),
    3: (1, 1),
    4: (12, 10),
    5: (153, 16),
    6: (17748, 23),
    7: (3446100, 31),
    8: (27480402900, 40),
    9: (64136503210320, 52),
}


print("s columns nullity height logH/s^2 support")
for s in range(2, 10):
    labels, rows, anchor, particular, kernel = boundary_band_data(s)
    vector = reduce_affine(particular, kernel)
    matrix = fmpz_mat(rows).transpose()
    assert matrix * vector == anchor
    height = max([1] + [abs(int(vector[i, 0])) for i in range(vector.nrows())])
    support = sum(int(vector[i, 0]) != 0 for i in range(vector.nrows()))
    if EXPECTED:
        assert (height, support) == EXPECTED[s]
    ratio = 0.0 if height == 1 else log(height) / (s * s)
    print(s, len(labels), kernel.nrows(), height, f"{ratio:.9f}", support)

print("BOUNDARY_BAND_HEIGHT_CHECK: PASS")

for s in range(2, 13):
    check_integral_normal_forms(s)

for s in range(2, 6):
    verify_maximal_packet(s)

ratios = [low_node_top_coefficient_log(s) / (s * s) for s in (20, 50, 100, 200)]
assert ratios[-1] > 0.45
assert all(left < right for left, right in zip(ratios, ratios[1:]))
print("MAXIMAL_PACKET_LOW_NODE_LOG_RATIO:", *(f"{x:.9f}" for x in ratios))
print("MAXIMAL_CONFLUENT_PACKET_CHECK: PASS")

dual_ratios = [check_dual_height_bound(s) / (s * s) for s in (20, 30, 40, 50)]
assert all(left < right for left, right in zip(dual_ratios, dual_ratios[1:]))
print("DUAL_INTEGER_HEIGHT_LOWER_RATIO:", *(f"{x:.9f}" for x in dual_ratios))
print("BOUNDARY_BAND_DUAL_HEIGHT_OBSTRUCTION_CHECK: PASS")

for s, width in ((8, 2), (10, 2), (12, 3)):
    check_bandwidth_dual(s, width, check_zeros=True)
sublinear = [check_bandwidth_dual(s, int(s ** 0.5)) / (s * s) for s in (20, 30, 40)]
assert all(left < right for left, right in zip(sublinear, sublinear[1:]))
print("SQRT_BAND_DUAL_LOWER_RATIO:", *(f"{x:.9f}" for x in sublinear))
print("SUBLINEAR_BAND_DUAL_OBSTRUCTION_CHECK: PASS")
