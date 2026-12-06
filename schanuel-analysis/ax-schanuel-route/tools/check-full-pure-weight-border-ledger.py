import math


def log_height_sum(height, number_of_terms):
    """Elementary logarithmic height bound for a sum."""
    return height + math.log(max(1, number_of_terms))


rows = []
for n in range(1, 6):
    k = n + 1
    for D in range(2, 31):
        N = math.comb(D + k, k)
        B = math.comb(D + k, k - 1)
        assert B * (D + 1) == k * N

        # Model the required extra hypothesis h_prim = O(D log D).
        h_prim = 3.0 * D * math.log(D + 1)
        family_height = B * log_height_sum(h_prim, B)

        # One shared B x B determinant: h(det) <= B(h_entry + log B).
        shared_det_height = B * (h_prim + math.log(B))
        assert math.isclose(family_height, shared_det_height)

        # Both are O(N log D), with a constant depending only on n.
        source_scale = N * math.log(D + 1)
        ratio = shared_det_height / source_scale
        assert ratio <= 4.0 * k

        # A fixed n-equation reduction pays log B, not B*h_prim, per row.
        coefficient_height = math.log(B + 1)
        selected_generator_height = log_height_sum(
            h_prim + coefficient_height, B
        )
        assert selected_generator_height < 2.0 * h_prim + 3.0 * math.log(B + 1)

        # Repeating a border-sized determinant once per border item adds B.
        repeated_det_height = B * shared_det_height
        assert math.isclose(repeated_det_height / shared_det_height, float(B))

        rows.append((n, D, N, B, ratio))


# z(z-a) always has a simple zero at zero, while an isolating radius is < |a|.
for exponent in (10, 50, 200, 1000):
    a = math.exp(-exponent) if exponent < 710 else 0.0
    radius_exponent = exponent + math.log(2.0)  # rho = exp(-exponent)/2
    assert radius_exponent > exponent
    if a:
        rho = a / 2.0
        assert 0.0 < rho < a


# For N z^2-z, rho=1/(2N) has exponent log(2N), comparable to height log N.
for integer_coefficient in (2, 10, 10**3, 10**9):
    coefficient_height = math.log(integer_coefficient)
    radius_exponent = math.log(2 * integer_coefficient)
    assert math.isclose(radius_exponent - coefficient_height, math.log(2.0))


print(
    {
        "cases": len(rows),
        "max_single_det_over_N_logD": max(row[4] for row in rows),
        "last": rows[-1],
    }
)
print(
    "PASS: one shared determinant stays O(N_D log D), repeated aggregation "
    "adds B_D, and the isolation radius is a separate input"
)
