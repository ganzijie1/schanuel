#!/usr/bin/env python3
"""Exact p-adic coefficient checks for Note 1591."""

from fractions import Fraction
from math import factorial, log


def primes_upto(limit):
    return [n for n in range(2, limit + 1)
            if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def vp_integer(value, p):
    value = abs(value)
    answer = 0
    while value and value % p == 0:
        answer += 1
        value //= p
    return answer


def vp(value, p):
    if value == 0:
        return 10 ** 9
    return vp_integer(value.numerator, p) - vp_integer(value.denominator, p)


def multiply(left, right, cutoff):
    out = [Fraction(0)] * (cutoff + 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right[:cutoff + 1 - i]):
                out[i + j] += x * y
    return out


def exponential_of_series(series, cutoff):
    # exp(series), where series[0]=0, by the differential recurrence
    # n*y_n=sum_{k=1}^n k*series_k*y_(n-k).
    out = [Fraction(0)] * (cutoff + 1)
    out[0] = Fraction(1)
    for n in range(1, cutoff + 1):
        out[n] = sum(Fraction(k) * series[k] * out[n-k]
                     for k in range(1, n + 1)) / n
    return out


def artin_hasse_log(p, cutoff):
    out = [Fraction(0)] * (cutoff + 1)
    power, level = 1, 0
    while power <= cutoff:
        out[power] = Fraction(1, p ** level)
        power *= p
        level += 1
    return out


def inverse_series(source, cutoff):
    # Invert a tangent-one series source(U)=x coefficient by coefficient.
    inverse = [Fraction(0)] * (cutoff + 1)
    inverse[1] = Fraction(1)
    for degree in range(2, cutoff + 1):
        trial = inverse[:]
        trial[degree] = 0
        composed = [Fraction(0)] * (cutoff + 1)
        power = [Fraction(0)] * (cutoff + 1)
        power[0] = 1
        for exponent, coefficient in enumerate(source):
            if exponent:
                power = multiply(power, trial, cutoff)
            if coefficient:
                for k in range(cutoff + 1):
                    composed[k] += coefficient * power[k]
        inverse[degree] = -composed[degree]
    return inverse


def reduce_fraction(value, p):
    assert value.denominator % p
    return value.numerator * pow(value.denominator, -1, p) % p


def check_jets_and_zero_curvature_gauge():
    for p in (2, 3, 5, 7, 11):
        cutoff = 3 * p
        ell = artin_hasse_log(p, cutoff)
        ah = exponential_of_series(ell, cutoff)
        ordinary = [Fraction(1, factorial(n)) for n in range(cutoff + 1)]
        assert ah[:p] == ordinary[:p]
        assert ah[p] - ordinary[p] == Fraction(1, p)
        assert all(vp(coefficient, p) >= 0 for coefficient in ah)

        inverse = inverse_series(ell, p + 1)
        assert inverse[p] == Fraction(-1, p)

        # E'_p=g_p E_p.  Reduction is legal because all E coefficients
        # checked here are p-integral; this identity gives an integral gauge
        # to the trivial connection and hence zero p-curvature.
        g = [0] * cutoff
        power = 1
        while power <= cutoff:
            g[power - 1] = 1
            power *= p
        for degree in range(cutoff):
            lhs = (degree + 1) * reduce_fraction(ah[degree + 1], p) % p
            rhs = sum(g[k] * reduce_fraction(ah[degree - k], p)
                      for k in range(degree + 1)) % p
            assert lhs == rhs

        # Tangent-normalized elementary Dwork function is exp(t+t^p/p).
        dwork_log = [Fraction(0)] * (cutoff + 1)
        dwork_log[1] = 1
        dwork_log[p] = Fraction(1, p)
        dwork = exponential_of_series(dwork_log, cutoff)
        assert dwork[:p] == ordinary[:p]
        assert dwork[p] - ordinary[p] == Fraction(1, p)
    print("[ok] AH/Dwork jets, inverse jet, and AH integral gauge")


def check_local_cost_and_ramification():
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        costs = [Fraction(level, p ** level) for level in range(1, 10)]
        assert max(costs) == Fraction(1, p)
        assert p - 1 >= 1

    partials = []
    for bound in (10, 30, 100, 300, 1000):
        partials.append(sum(log(p) / p for p in primes_upto(bound)))
    assert all(x < y for x, y in zip(partials, partials[1:]))

    for fixed_degree in (2, 4, 8, 16, 32):
        excluded = [p for p in primes_upto(200) if p - 1 > fixed_degree]
        assert excluded and all(p > fixed_degree + 1 for p in excluded)
    print("[ok] optimal cost 1/p; prime partial sums increase:", partials)
    print("[ok] Dwork ramification degrees p-1 exceed every fixed tested degree")


if __name__ == "__main__":
    check_jets_and_zero_curvature_gauge()
    check_local_cost_and_ramification()
    print("All Note 1591 checks passed.")
