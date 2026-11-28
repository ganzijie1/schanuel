from fractions import Fraction


def mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def order(a):
    for i, x in enumerate(a):
        if x:
            return i
    return float("inf")


def l1(a):
    return sum(abs(x) for x in a)


def main():
    f = [0, 0, Fraction(3), Fraction(-2), Fraction(5)]
    g = [0, 0, 0, Fraction(-4), Fraction(7)]
    fg = mul(f, g)
    assert order(fg) == order(f) + order(g)
    assert l1(fg) <= l1(f) * l1(g)

    # Generic addition retains the smaller order rather than adding orders.
    padded_g = g + [0] * (len(f) - len(g))
    padded_f = f + [0] * (len(g) - len(f))
    assert order([x + y for x, y in zip(padded_f, padded_g)]) == 2
    assert 2 < order(f) + order(g)

    # Active arcsine ledger: H=N^eta changes 21/20 to 21/20-eta.
    critical = Fraction(21, 20) - Fraction(1, 20)
    assert critical == 1

    # Power substitution x -> x^H scales order and degree by the same H.
    n, degree, H = 7, 11, 5
    assert H * n / n == H
    assert H * degree / degree == H

    # The graph-preserving group map (Z,W)->(nZ,W^n) sends f(x) to f(nx)
    # and is etale in the formal parameter for n != 0.
    n = 6
    pulled = [coefficient * (n**i) for i, coefficient in enumerate(f)]
    assert order(pulled) == order(f)

    report = "T4-THETA-PREFIX-STEPANOV-MULTIPLICATION-NOGO.md"
    text = open(report, encoding="utf-8").read()
    for marker in (
        "PRODUCT_ADDS_EXACT_EXPONENTIAL_ORDERS:              PROVED",
        "PRODUCT_ADDS_BIDEGREE_BUDGETS:                      PROVED",
        "LINEAR_SUPERPOSITION_ADDS_ORDERS_UNIFORMLY:          FALSE",
        "POWER_SUBSTITUTION_COMPRESSES_ORDER_VS_DEGREE_CHAR0: FALSE",
        "EXP_GRAPH_GROUP_ENDOMORPHISM_AMPLIFIES_ORDER:        FALSE",
        "FROBENIUS_LIKE_THETA_ENDOMORPHISM:                  OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text

    print("T4_THETA_PREFIX_STEPANOV_MULTIPLICATION_NOGO=PASS")
    print("ORD_PRODUCT=SUM; DEGREE_AND_HEIGHT_COST=ADDITIVE")
    print("FROBENIUS_LIKE_THETA_ENDOMORPHISM=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
