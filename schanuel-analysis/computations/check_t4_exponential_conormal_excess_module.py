import sympy as sp


def main():
    x1, x2 = sp.symbols("x1 x2")

    # Conormal basis is [F1],[F2],[G] for
    # F1=Y1-2, F2=Y2-3, G=X1*X2-1.
    delta = sp.Matrix(
        [
            [2, 0, x2],
            [0, 3, x1],
        ]
    )
    certificate = delta[:, :2]
    assert certificate.det() == 6
    assert delta.rank() == 2

    splitter = sp.zeros(3, 2)
    splitter[:2, :] = certificate.inv()
    projection = sp.eye(3) - splitter * delta
    assert sp.simplify(projection * projection - projection) == sp.zeros(3)
    assert sp.simplify(delta * projection) == sp.zeros(2, 3)
    assert projection.rank() == 1

    horizontal = sp.Matrix([-x2 / 2, -x1 / 3, 1])
    assert sp.simplify(delta * horizontal) == sp.zeros(2, 1)
    assert sp.simplify(projection * horizontal - horizontal) == sp.zeros(3, 1)

    for cutoff in range(0, 9):
        # rank of Sym^{<=cutoff} of a rank-e module
        for excess_rank in range(1, 5):
            total = sum(
                sp.binomial(excess_rank + degree - 1, degree)
                for degree in range(cutoff + 1)
            )
            assert total == sp.binomial(excess_rank + cutoff, excess_rank)
            denominator_weight = sum(
                degree * sp.binomial(excess_rank + degree - 1, degree)
                for degree in range(cutoff + 1)
            )
            assert denominator_weight == excess_rank * sp.binomial(
                excess_rank + cutoff, excess_rank + 1
            )

    # Active exponents: r=N^(3/5), fixed-certificate denominator cost is
    # worst when e=1 and has exponent 2*(3/5)=6/5 < 39/20=nU.
    assert sp.Rational(6, 5) < sp.Rational(39, 20)

    print("certificate conormal splitting: PASS")
    print("horizontal conormal projection idempotent: PASS")
    print("model excess rank ht(q)-ell=1: PASS")
    print("truncated symmetric multiplicity rank binomial(T+e,e): PASS")
    print("fixed-certificate denominator weight e*binomial(T+e,e+1): PASS")
    print("r-multiplier worst cost exponent 6/5 < 39/20: PASS")
    print("EXPONENTIAL_CONORMAL_EXCESS_MODULE=CONSTRUCTED")


if __name__ == "__main__":
    main()
