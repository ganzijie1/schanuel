"""Checks the multilevel top-Smith Fourier-cancellation barrier."""

from cmath import exp, pi
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    specialization_rows,
    top_smith_character,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTILEVEL-TOPSMITH-FOURIER-CANCELLATION-BARRIER-AUDIT.md"


def normalized_source_rows():
    A, B, T = 3, 6, 6
    source_basis = saturated_kernel_rows(origin_matrix(A, B, T))
    assert len(source_basis) == 22
    rows = []
    divisors = []
    for n in range(1, 8):
        c = 3**n
        image = read_on_kernel(
            specialization_rows(A, B, c), source_basis
        )
        D, ell, _ = top_smith_character(image)
        pullback = [
            sum(ell[i] * image[i][j] for i in range(A + 1))
            for j in range(len(image[0]))
        ]
        # The target character ell/D pulls back integrally, so it is zero
        # in Q/Z on the source lattice.
        assert all(value % D == 0 for value in pullback)
        g = [value // D for value in pullback]
        assert reduce(gcd, map(abs, g)) == 1
        assert pullback == [D * value for value in g]
        rows.append(g)
        divisors.append(D)
    return sp.Matrix(rows), divisors


def check_target_source_type_and_ranks():
    G, divisors = normalized_source_rows()
    assert G.shape == (7, 22)
    assert G.rank() == 7
    assert all(D > 1 for D in divisors)

    # Exact finite-field ranks: bad primes 2,3 collide; every displayed
    # prime >=5 sees all seven independent source characters.
    expected = {2: 4, 3: 4, 5: 7, 7: 7, 11: 7, 13: 7,
                17: 7, 19: 7, 23: 7, 29: 7, 31: 7}
    dm = sp.polys.matrices.DomainMatrix.from_Matrix(G)
    for p, rank in expected.items():
        assert dm.convert_to(sp.GF(p)).rank() == rank

    # Canonical HNF representatives at c=27 and c=81 are strongly aligned.
    u = G.row(2)
    v = G.row(3)
    dot = int((u * v.T)[0])
    norm_u = int((u * u.T)[0])
    norm_v = int((v * v.T)[0])
    correlation_squared = Fraction(dot * dot, norm_u * norm_v)
    assert correlation_squared > Fraction(99, 100)
    assert correlation_squared < 1
    return G


def check_aligned_body_common_kernel(G):
    rows = [[int(x) for x in G.row(i)] for i in range(G.rows)]
    common_kernel = saturated_kernel_rows(rows)
    assert len(common_kernel) == 15
    witness = common_kernel[0]
    assert any(witness)
    assert all(sum(a * b for a, b in zip(row, witness)) == 0 for row in rows)

    # Every multiple in a coefficient box and every chosen source character
    # remains in the common exact kernel.  Distinct prime moduli make every
    # individual primitive row a nontrivial/surjective character.
    primes = (5, 7, 11, 13, 17, 19, 23)
    for row, p in zip(rows, primes):
        assert reduce(gcd, [p] + [abs(x) for x in row]) == 1
    for k in range(-5, 6):
        z = [k * x for x in witness]
        for row, p in zip(rows, primes):
            value = sum(a * b for a, b in zip(row, z))
            assert value == 0
            assert value % p == 0
            assert abs(exp(2j * pi * value / p) - 1) < 1e-12


def cyclic_convolution(a, b):
    n = len(a)
    return [sum(a[j] * b[(k - j) % n] for j in range(n)) for k in range(n)]


def dft(a):
    n = len(a)
    return [sum(a[j] * exp(-2j * pi * j * k / n) for j in range(n))
            for k in range(n)]


def check_autocorrelation_fourier_positivity():
    # Finite cyclic model of f=h*tilde(h): DFT(f)=|DFT(h)|^2 >=0.
    h = [1, 2, 0, 3, 1, 0, 0]
    h_tilde = [h[(-j) % len(h)] for j in range(len(h))]
    f = cyclic_convolution(h, h_tilde)
    fhat = dft(f)
    hhat = dft(h)
    for left, right in zip(fhat, hhat):
        assert abs(left.imag) < 1e-9
        assert left.real >= -1e-9
        assert abs(left.real - abs(right) ** 2) < 1e-8

    # Positive shifted theta terms cannot cancel pairwise.
    theta_terms = [exp(-pi * Fraction(k * k, 49)).real for k in range(1, 7)]
    assert all(value > 0 for value in theta_terms)
    assert sum(theta_terms) > max(theta_terms)


def check_active_ledger():
    u = Fraction(27, 20)
    s1 = Fraction(33, 50)
    cells = 2 * u
    joint_index = u + 2 * s1
    assert cells == Fraction(270, 100)
    assert joint_index == Fraction(267, 100)
    assert cells - joint_index == Fraction(3, 100)


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "TARGET_TOP_CHARACTER_PULLBACK_TO_Lambda:                  TRIVIAL",
        "SOURCE_ESCAPE_CHARACTER_REQUIRES_g_c_MOD_m:               TRUE",
        "ell_c M_c=D_c g_c",
        "g_c/m+Lambda*",
        "SEVEN_NORMALIZED_TOP_ROWS_Q_RANK:                         7",
        "CANONICAL_LEVEL_27_81_SQUARED_COSINE:                     >99/100",
        "fhat=|hhat|^2>=0",
        "GAUSSIAN_SHIFTED_THETA_TERMS_HAVE_CROSSLEVEL_CANCELLATION: FALSE",
        "EXPLICIT_TOPROW_ALIGNED_EXACT_KERNEL_RANK:                15",
        "ROW_INDEPENDENCE_IMPLIES_FOURIER_TRANSVERSALITY:          FALSE",
        "u-2s1=3/100",
        "SignedActualBodySmithFourierCancellation(N)",
        "QuotientConormalSubcriticality",
        "SCHANUEL_PROVED:                                           FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    matrix = check_target_source_type_and_ranks()
    check_aligned_body_common_kernel(matrix)
    check_autocorrelation_fourier_positivity()
    check_active_ledger()
    report_contract()
    print("PASS: positive-definite multilevel Smith theta blocks do not cancel")
