"""Exact partition-ratio identities and low-memory high-precision calibration."""

from __future__ import annotations

import argparse
import itertools
from math import factorial
from pathlib import Path

import mpmath as mp
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-GROWING-CONFLUENCE-PARTITION-RATIO-AUDIT.md"


def exact_jet_matrix(s: int) -> sp.Matrix:
    n = s * s // 2
    return sp.Matrix(n, s * s, lambda h, index: (
        0 if h < index % s else
        factorial(h) // factorial(h-index % s)
        * (index // s) ** (h-index % s)
    ))


def exact_partition_checks() -> None:
    for s in range(2, 5):
        a = exact_jet_matrix(s)
        n = a.rows
        b = sp.Matrix([s**h for h in range(n)])
        gram = a * a.T
        kernel = sp.cancel((b.T * gram.inv() * b)[0])
        ratio = sp.cancel((gram + b*b.T).det() / gram.det() - 1)
        assert kernel == ratio

        # Cauchy--Binet is enumerated only where it remains tiny.
        if s <= 3:
            z0 = 0
            zext = 0
            z0_initial = 0
            zext_initial = 0

            def initial(selection: tuple[int, ...]) -> bool:
                orders = [[] for _ in range(s)]
                for index in selection:
                    orders[index // s].append(index % s)
                return all(values == list(range(len(values))) for values in orders)

            for selection in sp.utilities.iterables.combinations(range(a.cols), n):
                value = a[:, selection].det() ** 2
                z0 += value
                if initial(selection):
                    z0_initial += value
            augmented = a.row_join(b)
            external = augmented.cols - 1
            for old_selection in sp.utilities.iterables.combinations(range(a.cols), n-1):
                selection = tuple(old_selection) + (external,)
                value = augmented[:, selection].det() ** 2
                zext += value
                if initial(tuple(old_selection)):
                    zext_initial += value
            assert sp.cancel(zext/z0) == kernel
            print(
                f"s={s} initial fractions base={z0_initial}/{z0} "
                f"external={zext_initial}/{zext}"
            )


def initial_determinant_formula_checks() -> None:
    for s in range(2, 5):
        a = exact_jet_matrix(s)
        b = sp.Matrix([s**h for h in range(a.rows)])
        for multiplicities in itertools.product(range(s+1), repeat=s):
            total = sum(multiplicities)
            if total not in (a.rows, a.rows-1):
                continue
            columns = [j*s+r for j, m in enumerate(multiplicities) for r in range(m)]
            factorial_part = sp.prod(
                factorial(r)**2 for m in multiplicities for r in range(m)
            )
            pair_part = sp.prod(
                (j-i)**(2*multiplicities[i]*multiplicities[j])
                for i in range(s) for j in range(i+1, s)
            )
            predicted = factorial_part*pair_part
            if total == a.rows:
                actual = a[:, columns].det()**2
            else:
                actual = a[:, columns].row_join(b).det()**2
                predicted *= sp.prod(
                    (s-j)**(2*multiplicities[j]) for j in range(s)
                )
            assert actual == predicted


def scaled_moment_gram(s: int, digits: int) -> mp.matrix:
    """Build D G D with D_h=s^{-h} directly from integer power sums."""
    mp.mp.dps = digits
    n = s*s//2
    power_sums = [sum(pow(j, p) for j in range(s)) for p in range(2*n-1)]
    falling = [[0]*s for _ in range(n)]
    for h in range(n):
        falling[h][0] = 1
        for r in range(1, min(s, h+1)):
            falling[h][r] = falling[h][r-1]*(h-r+1)

    gram = mp.matrix(n)
    powers = [mp.power(s, -h) for h in range(n)]
    for h in range(n):
        for k in range(h+1):
            value = 0
            for r in range(min(h, k, s-1)+1):
                value += falling[h][r]*falling[k][r]*power_sums[h+k-2*r]
            scaled = mp.mpf(value)*powers[h]*powers[k]
            gram[h, k] = scaled
            gram[k, h] = scaled
    return gram


def kernel_exponent(s: int, digits: int) -> mp.mpf:
    gram = scaled_moment_gram(s, digits)
    endpoint = mp.matrix([mp.mpf(1)]*gram.rows)
    solution = mp.cholesky_solve(gram, endpoint)
    kernel = mp.fdot(endpoint, solution)
    assert kernel > 0
    return mp.log(mp.sqrt(kernel))/(s*s)


def numerical_checks(extended: bool) -> None:
    target = mp.mpf(3)/4*mp.log(3)-mp.log(2)
    expected = {
        8: mp.mpf("0.092836844079"),
        10: mp.mpf("0.105828478580"),
        12: mp.mpf("0.114327364566"),
    }
    rows = [8, 10, 12]
    if extended:
        rows += [13, 14, 15, 16, 17, 18, 19, 20]
    for s in rows:
        if s == 19:
            low_digits, high_digits = 500, 650
        elif s >= 20:
            low_digits, high_digits = 650, 800
        else:
            low_digits, high_digits = max(130, 12*s+40), max(170, 15*s+60)
        low = kernel_exponent(s, low_digits)
        high = kernel_exponent(s, high_digits)
        assert abs(low-high) < mp.mpf("1e-15")
        if s in expected:
            assert abs(high-expected[s]) < mp.mpf("5e-13")
        print(
            f"s={s:2d} kappa_s={mp.nstr(high, 18)} "
            f"Gstar-kappa={mp.nstr(target-high, 12)}"
        )


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "EXTERNAL_KERNEL_GRAM_DETERMINANT_RATIO:              PROVED",
        "EXTERNAL_KERNEL_CAUCHY_BINET_PARTITION_RATIO:        PROVED",
        "CONSTRAINED_GAS_CANDIDATE_KAPPA_EQUALS_GSTAR:        CONJECTURED",
        "FULL_CONFLUENT_MINOR_LDP_WITH_BOUNDARY_FREE_ENERGY:  OPEN",
        "KAPPA_STRICTLY_BELOW_GSTAR:                          NOT_PROVED",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    exact_partition_checks()
    initial_determinant_formula_checks()
    numerical_checks(args.extended)
    report_checks()
    print("PASS: growing-confluence partition-ratio audit")


if __name__ == "__main__":
    main()
