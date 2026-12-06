"""Audit the second-boundary scalar obstruction for the CDT target."""

import mpmath as mp
import sympy as sp


def uv(a: int, count: int):
    aa = mp.mpf(a)
    u = [mp.mpf(1), aa]
    v = [mp.mpf(0), mp.mpf(1)]
    for n in range(1, count - 1):
        u.append((aa * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((aa * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def main():
    x = sp.symbols("x")
    rho = (3 + 2 * sp.sqrt(2)) / (2 + sp.sqrt(3))
    polynomial = sp.Poly(sp.minimal_polynomial(rho, x), x)
    expected = sp.Poly(x**4 - 24 * x**3 + 50 * x**2 - 24 * x + 1, x)
    assert polynomial == expected
    assert polynomial.is_irreducible

    conjugates = sorted(float(root) for root in sp.nroots(polynomial.as_expr()))
    expected_conjugates = sorted(
        float(sp.N((3 + s2 * 2 * sp.sqrt(2)) * (2 + s3 * sp.sqrt(3)), 40))
        for s2 in (-1, 1)
        for s3 in (-1, 1)
    )
    assert max(abs(a - b) for a, b in zip(conjugates, expected_conjugates)) < 1e-12

    mp.mp.dps = 180
    u3, v3 = uv(3, 91)
    u2, v2 = uv(2, 91)
    eta3 = mp.log(2) / 2
    eta2 = mp.log(3) / 2

    errors = []
    subordinate = []
    for n in (20, 40, 80):
        e3 = v3[n] - eta3 * u3[n]
        e2 = v2[n] - eta2 * u2[n]
        p_b = u3[n] * e2
        p_a = e3 * u2[n]
        p_ab = v3[n] * v2[n] - eta3 * eta2 * u3[n] * u2[n]
        errors.append(abs(p_ab / p_b - eta3))
        subordinate.append(abs(p_a / p_b))

    assert errors[2] < errors[1] < errors[0]
    assert errors[2] < mp.mpf("1e-30")
    assert subordinate[2] < mp.mpf("1e-30")

    print("minimal polynomial:", polynomial.as_expr())
    print("four conjugate boundary roots:", [f"{z:.15g}" for z in conjugates])
    for n, err, sub in zip((20, 40, 80), errors, subordinate):
        print(f"n={n}: |Pab/Pb-eta3|={mp.nstr(err, 8)}, |Pa/Pb|={mp.nstr(sub, 8)}")
    print("PASS: the second boundary amplitude is eta_3 and a Q-scalar filter sees all four conjugates")


if __name__ == "__main__":
    main()
