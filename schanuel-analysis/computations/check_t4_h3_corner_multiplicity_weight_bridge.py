"""Exact audit of the multiplicity-polynomial to corner-weight bridge."""

from __future__ import annotations

import sys
from fractions import Fraction
from math import factorial, log
from pathlib import Path

import sympy as sp
from flint import fmpq_mat, fmpz_mat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_h3_corner_explicit_multiplicity import multiplicities


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CORNER-MULTIPLICITY-WEIGHT-BRIDGE-AUDIT.md"


def jet_matrix(s: int) -> fmpz_mat:
    order = s * s // 2
    return fmpz_mat(
        [[0 if h < r else factorial(h) // factorial(h-r) * j ** (h-r)
          for j in range(s) for r in range(s)] for h in range(order)]
    )


def energy_and_solution(s: int):
    matrix = jet_matrix(s)
    inverse = (matrix * matrix.transpose()).inv()
    endpoint = fmpz_mat([[s**h] for h in range(matrix.nrows())])
    solution = matrix.transpose() * inverse * fmpq_mat(endpoint)
    energy = (endpoint.transpose() * inverse * fmpq_mat(endpoint))[0, 0]
    assert (solution.transpose() * solution)[0, 0] == energy
    return matrix, solution, energy


def log_rational(value) -> float:
    return log(int(value.numerator)) - log(int(value.denominator))


def check_energy_scale() -> None:
    expected = {
        4: 0.026394164914,
        5: 0.018908532785,
        6: 0.036215839935,
        7: 0.065918377660,
        8: 0.092836844079,
        9: 0.100323094431,
        10: 0.105828478580,
        11: 0.109413052546,
        12: 0.114327364566,
    }
    for s in range(4, 13):
        _matrix, _solution, energy = energy_and_solution(s)
        exponent = 0.5 * log_rational(energy) / (s * s)
        assert round(exponent, 12) == expected[s]
        if s == 9:
            # 611/500 > exp(1/5), certified below.
            assert energy * 500 ** (s * s) > 611 ** (s * s)
        print(f"s={s} log_norm_c/s2={exponent:.12f}")

    z = Fraction(111, 1111)  # (611/500-1)/(611/500+1)
    log_lower = 2 * sum(z ** (2*k+1) / (2*k+1) for k in range(8))
    assert log_lower > Fraction(1, 5)


def polynomial_and_jets(s: int):
    x = sp.symbols("x")
    polynomial = sp.Poly(1, x, domain=sp.ZZ)
    mult = multiplicities(s)
    for node, multiplicity in enumerate(mult):
        if multiplicity:
            polynomial *= sp.Poly((x-node) ** multiplicity, x, domain=sp.ZZ)
    jets = []
    for node in range(s):
        derivative = polynomial
        for _order in range(s):
            jets.append(int(derivative.eval(node)))
            derivative = derivative.diff()
    return polynomial, mult, jets


def check_exact_bridge() -> None:
    for s in range(6, 9):
        matrix, solution, energy = energy_and_solution(s)
        polynomial, mult, jets = polynomial_and_jets(s)
        assert polynomial.degree() == matrix.nrows() - 1
        assert sum(mult) == matrix.nrows() - 1
        endpoint_value = int(polynomial.eval(s))
        reproduced = sum(solution[index, 0] * jets[index] for index in range(s*s))
        assert reproduced == endpoint_value

        corner_index = s*s - 1
        corner_jet = jets[corner_index]
        weight = solution[corner_index, 0]
        ratio = fmpq_mat([[endpoint_value]])[0, 0] / corner_jet
        other = sum(
            solution[index, 0] * jets[index] / corner_jet
            for index in range(s*s) if index != corner_index
        )
        assert weight + other == ratio
        assert ratio > 0

        rho_sq = (
            fmpq_mat([[sum(
                jets[index] ** 2
                for index in range(s*s)
                if index != corner_index
            )]])[0, 0]
            / (corner_jet ** 2)
        )
        # Exact squared Cauchy--Schwarz bridge.
        assert other * other <= energy * rho_sq


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MULTIPLICITY_TO_WEIGHT_BRIDGE_IDENTITY:             PROVED",
        "MULTIPLICITY_ENDPOINT_RATIO_LOG_O_SLOGS:            PROVED",
        "MINIMUM_ENERGY_NORM_EXP_POINT_ONE_MINUS_EPS_S2:     FALSE_AS_FINITE_UNIFORM_BOUND",
        "CURRENT_POINT_ONE_GAP_CLOSES_WEIGHT_BRIDGE:         NOT_PROVED",
        "CENTRAL_BINOMIAL_ALL_S:                             OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_energy_scale()
    check_exact_bridge()
    check_report_contract()
    print("PASS: multiplicity-to-corner-weight bridge audit")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
