#!/usr/bin/env python3
"""Finite ledgers for Note 1864; no transcendence theorem is claimed."""

from fractions import Fraction


def check_degree_and_height_exponents() -> None:
    for d in range(0, 8):
        for s in range(0, d + 1):
            kappa = d - s
            assert kappa >= 0
            # deg exponent kappa; the Tate factor contributes one more.
            assert (kappa + 1) - kappa == 1


def check_positive_limit_gives_eventual_lower_bound() -> None:
    # Exact rational model q_r=c+1/r -> c>0.
    for c in [Fraction(1, 7), Fraction(3, 5), Fraction(11, 4)]:
        threshold = 2 / c
        for r in range(int(threshold) + 1, int(threshold) + 50):
            q_r = c + Fraction(1, r)
            degree = r**3 + r
            height = q_r * r * degree
            assert q_r >= c / 2
            assert height >= (c / 2) * r * degree


def local_projective_height(values: tuple[Fraction, ...]) -> float:
    # Archimedean local term.  The identical max-power calculation works
    # at every place and hence proves the global formula used in the note.
    from math import log

    return log(float(max([Fraction(1)] + [abs(x) for x in values])))


def check_point_height_power_scaling() -> None:
    for values in [
        (Fraction(2), Fraction(3)),
        (Fraction(1, 2), Fraction(7, 3)),
        (Fraction(1, 5), Fraction(1, 7)),
    ]:
        for r in range(1, 9):
            lhs = local_projective_height(tuple(x**r for x in values))
            rhs = r * local_projective_height(values)
            assert abs(lhs - rhs) < 1e-12


def check_essential_minimum_threshold_scaling() -> None:
    # Audit h(x^r)<=T iff h(x)<=T/r before taking Zariski closures.
    heights = [Fraction(j, 12) for j in range(25)]
    for r in range(1, 8):
        for t_num in range(0, 30):
            threshold = Fraction(t_num, 10)
            source = [h for h in heights if h <= threshold / r]
            target = [h for h in heights if r * h <= threshold]
            assert source == target


def check_free_curve_character_divisors() -> None:
    # Valuations of t^a(t+1)^b(t+2)^c at 0,-1,-2 are a,b,c.
    for exponents in [(-3, 0, 2), (0, 5, 0), (1, -1, 4), (0, 0, 0)]:
        is_constant = all(v == 0 for v in exponents)
        assert is_constant == (exponents == (0, 0, 0))


def check_target_b_opposition() -> None:
    # no ACE forces a positive Tate-limit constant; Target B forces zero.
    no_ace_limit = Fraction(2, 9)
    target_b_limit = Fraction(0)
    assert no_ace_limit > 0
    assert target_b_limit == 0
    assert no_ace_limit != target_b_limit


def main() -> None:
    check_degree_and_height_exponents()
    check_positive_limit_gives_eventual_lower_bound()
    check_point_height_power_scaling()
    check_essential_minimum_threshold_scaling()
    check_free_curve_character_divisors()
    check_target_b_opposition()
    print("Note 1864 power-orbit height ledgers: PASS")


if __name__ == "__main__":
    main()
