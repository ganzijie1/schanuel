from math import comb


def source_dimension(m, degree):
    return (degree + 1) ** m * (2 * degree + 1) ** m


def rank_upper_bound(m, r, degree, centers, jets, hilbert_constant=1):
    multiindices = comb(jets + m - 1, m)
    hilbert_sum = sum((k * degree + 1) ** r for k in range(1, centers + 1))
    return hilbert_constant * multiindices * hilbert_sum


for m in (2, 3, 4):
    r = m - 1
    ratios = []
    for centers in (4, 8, 16):
        degree = centers ** (m + 1)
        # A conservative small constant keeps the model rank bound below source.
        jets = max(1, int(0.1 * degree ** (1 + 1 / m) / centers))
        source = source_dimension(m, degree)
        constraints = rank_upper_bound(m, r, degree, centers, jets)
        assert constraints < source
        ratios.append(jets / degree)
    assert ratios[0] < ratios[1] < ratios[2]

print("defect-one multicenter kernel scaling: all checks passed")
