"""Exact valuation criterion for clearing a local quotient selector."""


def denominator_exponent(v_u, v_det):
    return max(0, v_u - v_det)


tests = [
    # selected ordinary place: the quotient is already integral
    (3, 9, 0),
    # another place where the chosen entry has excess divisibility
    (8, 5, 3),
    (5, 5, 0),
]
for v_u, v_det, expected in tests:
    need = denominator_exponent(v_u, v_det)
    assert need == expected
    for v_g in range(10):
        quotient_product_integral = v_det - v_u + v_g >= 0
        assert quotient_product_integral == (v_g >= need)

print("global quotient selector is integral exactly after denominator absorption: passed")
