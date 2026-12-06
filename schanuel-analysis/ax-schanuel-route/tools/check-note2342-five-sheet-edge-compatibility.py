"""Check global deck-edge compatibility of the five-sheet correction packet."""

import sympy as sp


def main():
    a, b, t = sp.symbols("a b T")
    # (weight, log(z), log(1-z)) after the real flattening choices of Note 2329.
    sheets = [
        (1, -b, a - b),          # z=1/3
        (-1, a - b, -b),         # z=2/3
        (2, -a, b - a),          # z=-1/2
        (-2, -a, -a),            # z=1/2
    ]
    correction = sp.expand(sum(sp.Rational(w, 2) * x * y for w, x, y in sheets))
    assert correction == -a * b

    shift_a = sp.expand(correction.subs(a, a + t) - correction)
    shift_b = sp.expand(correction.subs(b, b + t) - correction)
    mixed = sp.expand(
        correction.subs({a: a + t, b: b + t})
        - correction.subs(a, a + t)
        - correction.subs(b, b + t)
        + correction
    )
    assert shift_a == -t * b
    assert shift_b == -t * a
    assert mixed == -t**2

    eta3, eta2 = sp.symbols("eta_3 eta_2")
    assert shift_a.subs({a: 2 * eta3, b: 2 * eta2}) == -2 * t * eta2
    assert shift_b.subs({a: 2 * eta3, b: 2 * eta2}) == -2 * t * eta3
    assert correction.subs({a: 2 * eta3, b: 2 * eta2}) == -4 * eta3 * eta2

    print("non-cusp correction =", correction)
    print("Delta_a =", shift_a, "; Delta_b =", shift_b)
    print("Delta_a Delta_b =", mixed)
    print("cusp contribution required by the full flattened identity =", t**2)
    print("PASS: both edge amplitudes and the mixed Tate square match the Legendre square")


if __name__ == "__main__":
    main()
