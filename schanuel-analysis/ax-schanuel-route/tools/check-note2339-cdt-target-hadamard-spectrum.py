"""Check the CDT Legendre--Hadamard spectrum at log(2) log(3).

This is a numerical/exact audit of the parameter specialization a=3, b=2.
It is not an irrationality proof.
"""

from fractions import Fraction
import mpmath as mp


def uv_exact(a: int, count: int):
    u = [Fraction(1), Fraction(a)]
    v = [Fraction(0), Fraction(1)]
    for n in range(1, count - 1):
        u.append((a * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((a * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def uv_mp(a: int, count: int):
    aa = mp.mpf(a)
    u = [mp.mpf(1), aa]
    v = [mp.mpf(0), mp.mpf(1)]
    for n in range(1, count - 1):
        u.append((aa * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((aa * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def main():
    # Exact first coefficients in the Apéry companion normalization
    # v_0=0, v_1=1, with the same Legendre recurrence as u_n.
    u3q, v3q = uv_exact(3, 12)
    u2q, v2q = uv_exact(2, 12)
    assert v3q[:4] == [0, 1, Fraction(9, 2), Fraction(131, 6)]
    assert v2q[:4] == [0, 1, 3, Fraction(28, 3)]

    mp.mp.dps = 180
    count = 91
    u3, v3 = uv_mp(3, count)
    u2, v2 = uv_mp(2, count)
    eta3 = mp.log(2) / 2
    eta2 = mp.log(3) / 2

    alpha3 = 3 + mp.sqrt(8)
    alpha2 = 2 + mp.sqrt(3)
    rho = alpha3 / alpha2
    singularities = [1 / (alpha3 * alpha2), alpha2 / alpha3, rho, alpha3 * alpha2]
    assert all(singularities[j] < singularities[j + 1] for j in range(3))
    assert rho > 1

    scaled = []
    roots = []
    for n in (20, 40, 80):
        e3 = v3[n] - eta3 * u3[n]
        e2 = v2[n] - eta2 * u2[n]
        c = v3[n] * v2[n] - eta3 * eta2 * u3[n] * u2[n]
        t_dominant = eta3 * u3[n] * e2
        t_reciprocal = eta2 * e3 * u2[n]
        t_small = e3 * e2
        reconstructed = t_dominant + t_reciprocal + t_small
        relative_error = abs(c - reconstructed) / max(abs(c), abs(reconstructed))
        assert relative_error < mp.mpf("1e-80")
        roots.append(abs(c) ** (mp.mpf(1) / n))
        scaled.append(n * c / rho**n)

    # Standard Legendre asymptotics predict c_n ~ C*rho^n/n.
    # These broad inequalities merely audit that numerical regime.
    assert roots[0] < roots[1] < roots[2] < rho
    assert mp.mpf("-0.11") < scaled[-1] < mp.mpf("-0.08")
    assert abs(scaled[-1] - scaled[-2]) < mp.mpf("0.002")

    print("eta_3 = log(2)/2; eta_2 = log(3)/2")
    print("alpha_3/alpha_2 =", mp.nstr(rho, 25))
    print("Hadamard singularities:", [mp.nstr(x, 18) for x in singularities])
    for n, root, scale in zip((20, 40, 80), roots, scaled):
        print(f"n={n}: |c_n|^(1/n)={mp.nstr(root, 18)}, n*c_n/rho^n={mp.nstr(scale, 14)}")
    print("PASS: target lands on the second Hadamard singularity, not a small-linear-form regime")


if __name__ == "__main__":
    main()
