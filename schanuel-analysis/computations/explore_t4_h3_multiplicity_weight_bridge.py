"""Exact-size diagnostics for the proposed multiplicity-polynomial weight bridge.

This is exploratory: it measures the minimum-norm endpoint evaluation
functional and the explicit polynomial's main term.  It proves no asymptotic
bound and deliberately prints that status.
"""

from math import factorial, lgamma, log

from flint import fmpq_mat

from check_t4_h3_coordinate_projector_phase_scan import (
    jet_matrix,
    log_positive_rational,
)
from check_t4_h3_corner_explicit_multiplicity import multiplicities


def record(s: int):
    A = jet_matrix(s)
    N = A.nrows()
    b = fmpq_mat([[s**h] for h in range(N)])
    Ginv = fmpq_mat(A * A.transpose()).inv()
    eval_norm_sq = (b.transpose() * Ginv * b)[0, 0]

    mult = multiplicities(s)
    endpoint = s - 1
    log_main = sum(m * log(s - j) for j, m in enumerate(mult) if m)
    log_main -= lgamma(s)
    log_main -= sum(
        m * log(endpoint - j)
        for j, m in enumerate(mult)
        if m and j != endpoint
    )
    return (
        0.5 * log_positive_rational(eval_norm_sq) / (s * s),
        log_main / (s * s),
    )


def main():
    print("s log_eval_norm/s^2 log_explicit_main/s^2")
    for s in range(6, 13):
        norm_exp, main_exp = record(s)
        print(s, f"{norm_exp:.9f}", f"{main_exp:.9f}")
    print("EXPLORATORY_ONLY: no asymptotic weight bound proved")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
