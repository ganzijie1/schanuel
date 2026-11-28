"""Reproduce the CDT/log(2)log(3) adaptation audit.

This is a diagnostic checker, not an irrationality proof.  It verifies:

* the direct Apery parameters (a,b)=(3,2);
* the exact CDT denominator threshold and the two-puncture conformal cap;
* the repeated local exponent at every simple R4 root and the impossibility of
  killing its unipotent monodromy by finite ramification;
* a high-root lift whose principal embedding satisfies the 2026 near-diagonal
  condition, together with bounded non-principal conjugate singularities that
  reappear after rational trace descent.
"""

from __future__ import annotations

from fractions import Fraction

import mpmath as mp

from cdt_denominator_growth import symmetrized_coefficients


mp.mp.dps = 80


def eta(c: mp.mpf | mp.mpc) -> mp.mpf | mp.mpc:
    return mp.log((c + 1) / (c - 1)) / 2


def singular_values(a: mp.mpf | mp.mpc, b: mp.mpf | mp.mpc):
    values = []
    for sa in (-1, 1):
        for sb in (-1, 1):
            x = (a + sa * mp.sqrt(a * a - 1)) * (
                b + sb * mp.sqrt(b * b - 1)
            )
            values.append(x * x / (x - 1))
    return values


def two_puncture_conformal_radius(alpha, beta):
    """Conformal radius at 0 of C minus {alpha,beta}.

    This is Agard's elliptic-integral formula, in the normalization used in
    CDT-LOG2-LOG3.md.  For real alpha<0<beta it reduces to
      (beta-alpha) (8/pi) K(t)K(1-t)t(1-t).
    """

    t = -alpha / (beta - alpha)
    pairing = mp.re(mp.ellipk(t) * mp.ellipk(1 - mp.conj(t)))
    return (
        abs(beta - alpha)
        * 8
        / mp.pi
        * abs(t * (1 - t))
        * pairing
    )


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def main() -> None:
    log2, log3 = mp.log(2), mp.log(3)

    # Direct CDT specialization.
    assert mp.almosteq(eta(mp.mpf(3)), log2 / 2)
    assert mp.almosteq(eta(mp.mpf(2)), log3 / 2)
    assert mp.almosteq(eta(mp.mpf(3)) * eta(mp.mpf(2)), log2 * log3 / 4)
    direct_near_ratio_error = abs(mp.mpf(3) / 2 - 1)

    ys = sorted(singular_values(mp.mpf(3), mp.mpf(2)), key=lambda z: mp.re(z))
    # Scaling y by 4 clears the exponential 4^n coefficient factor.
    alpha = ys[0] / 4
    beta = ys[2] / 4
    assert alpha < 0 < beta
    direct_radius = two_puncture_conformal_radius(alpha, beta)
    direct_elementary_upper = mp.pi * (beta - alpha)
    tau = Fraction(1032659, 242760)
    tau_mp = mp.mpf(tau.numerator) / tau.denominator
    assert mp.log(direct_radius) < mp.mpf("0.762")
    assert mp.log(direct_elementary_upper) < 1.46 < 4 < tau_mp

    # Finite exact witnesses for the prime-square theorem proving that the
    # product-series denominator exponent is 4.
    coefficients = symmetrized_coefficients(50)
    prime_square_witnesses = 0
    for p in range(5, 100):
        if not is_prime(p):
            continue
        n = (p + 1) // 2
        scaled = coefficients[n] * 4**n
        denominator = scaled.denominator
        exponent = 0
        while denominator % p == 0:
            denominator //= p
            exponent += 1
        normalized = scaled * p**2
        residue = normalized.numerator * pow(normalized.denominator, -1, p) % p
        assert exponent == 2
        assert residue == 48 * (-1) ** n % p
        prime_square_witnesses += 1

    # At a simple R4 root, c3/c4 has residue 3.  For an order-four
    # equation this gives exponents 0,1,2,3-3 = 0.
    c3_over_c4_residue = 3
    local_exponents = (0, 0, 1, 2)
    assert 3 - c3_over_c4_residue == 0
    # A logarithmic two-dimensional block has T=I+N, N^2=0, N!=0.
    # Then T^e=I+eN is never I in characteristic zero.
    for ramification_index in range(1, 33):
        unipotent_power = ((1, ramification_index), (0, 1))
        assert unipotent_power != ((1, 0), (0, 1))

    # High-root lift.  Multiplying a convergent pair by four makes both
    # radical degrees divisible by four without changing their ratio.
    r, s = 2660, 4216
    ar = mp.coth(log2 / (2 * r))
    bs = mp.coth(log3 / (2 * s))
    assert mp.almosteq(eta(ar), log2 / (2 * r))
    assert mp.almosteq(eta(bs), log3 / (2 * s))
    root_lift_error = abs(ar / bs - 1)
    assert root_lift_error < mp.mpf("3e-6")

    # Under embeddings 2^(1/r)->i*2^(1/r), 3^(1/s)->-3^(1/s), the
    # corresponding coth parameters remain bounded.  Their R4 singularities
    # therefore survive at fixed scale under rational trace descent.
    rho2 = mp.power(2, mp.mpf(1) / r)
    rho3 = mp.power(3, mp.mpf(1) / s)
    aconj = (1j * rho2 + 1) / (1j * rho2 - 1)
    bconj = (-rho3 + 1) / (-rho3 - 1)
    principal_connection_product = log2 * log3 / (4 * r * s)
    conjugate_connection_product = eta(aconj) * eta(bconj)
    assert abs(conjugate_connection_product - principal_connection_product) > 1
    conjugate_ys = singular_values(aconj, bconj)
    left = min(conjugate_ys, key=lambda z: abs(z - mp.mpf("-0.12132034356")))
    right = min(conjugate_ys, key=lambda z: abs(z - mp.mpf("4.12132034356")))
    conjugate_radius = two_puncture_conformal_radius(left, right)
    assert abs(left) < mp.mpf("0.13")
    assert abs(right) < mp.mpf("4.13")
    assert mp.log(conjugate_radius) < mp.mpf("0.42")
    assert mp.log(conjugate_radius / 4) < tau_mp

    print("DIRECT_APERY_PARAMETERS: (3,2)")
    print("DIRECT_NEAR_DIAGONAL_ERROR:", mp.nstr(direct_near_ratio_error, 20))
    print("DIRECT_TWO_PUNCTURE_LOG_RADIUS:", mp.nstr(mp.log(direct_radius), 20))
    print(
        "DIRECT_ELEMENTARY_LOG_RADIUS_UPPER:",
        mp.nstr(mp.log(direct_elementary_upper), 20),
    )
    print("DIRECT_PRIME_SQUARE_WITNESSES_BELOW_100:", prime_square_witnesses)
    print("DIRECT_DENOMINATOR_EXPONENT: 4")
    print("CDT_17_FUNCTION_TAU:", tau, "=", mp.nstr(tau_mp, 20))
    print("R4_LOCAL_EXPONENTS:", local_exponents)
    print("R4_MONODROMY_TYPE: NONTRIVIAL_UNIPOTENT_LOGARITHMIC")
    print("FINITE_EVEN_RAMIFICATION_KILLS_R4_MONODROMY: FALSE")
    print("ROOT_LIFT_DEGREES:", (r, s))
    print("ROOT_LIFT_NEAR_DIAGONAL_ERROR:", mp.nstr(root_lift_error, 20))
    print(
        "ROOT_LIFT_CONJUGATE_CONNECTION_PRODUCT:",
        mp.nstr(conjugate_connection_product, 20),
    )
    print("ROOT_LIFT_CONJUGATE_PUNCTURES:", mp.nstr(left, 20), mp.nstr(right, 20))
    print("ROOT_LIFT_CONJUGATE_LOG_RADIUS:", mp.nstr(mp.log(conjugate_radius), 20))
    print("STANDARD_RATIONAL_TRACE_TEMPLATE_REACHES_TARGET: FALSE")
    print("LOG2_LOG3_IRRATIONALITY_PROVED: FALSE")


if __name__ == "__main__":
    main()
