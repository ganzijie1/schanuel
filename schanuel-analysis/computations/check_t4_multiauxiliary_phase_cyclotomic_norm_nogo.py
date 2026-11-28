from fractions import Fraction

import sympy as sp


def cyclotomic_readout_rank(prime: int, width: int) -> int:
    x = sp.symbols("x")
    phi = sp.cyclotomic_poly(prime, x, polys=True)
    degree = sp.degree(phi)
    columns = []
    for j in range(width):
        rem = sp.rem(sp.Poly((3 * x) ** j, x), phi)
        columns.append([rem.nth(i) for i in range(degree)])
    return sp.Matrix(degree, width, lambda i, j: columns[j][i]).rank()


def main() -> None:
    for prime in (5, 7, 11):
        degree = prime - 1
        for width in range(1, degree + 1):
            assert cyclotomic_readout_rank(prime, width) == width

    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    delta = Fraction(1, 1)

    branch_codim = t0 + u - delta
    disk_codim = 2 * u - delta
    ambient = t0 + t1
    assert branch_codim == Fraction(31, 20)
    assert disk_codim == Fraction(17, 10)
    assert max(branch_codim, disk_codim) < ambient

    survival_threshold = u - delta
    assert survival_threshold == Fraction(7, 20)

    # Any c that is large enough for dimension-forced survival violates the
    # strict ordinary-norm requirement c+delta<u.
    samples = [Fraction(36, 100), Fraction(1, 2), Fraction(3, 5)]
    for c in samples:
        assert delta + c > u
        assert not (delta + c < u)

    # A separate spectral block surviving the original disk needs b>1/2.
    block_threshold = 2 * u - delta - t0
    assert block_threshold == Fraction(1, 2)
    assert u < 2 * u - t0  # no delta+b can satisfy both ledgers

    print("T4_MULTIAUXILIARY_PHASE_CYCLOTOMIC_NORM_NOGO: PASS")
    print("BRANCH_CODIMENSION_EXPONENT:", branch_codim)
    print("DISK_CODIMENSION_EXPONENT:", disk_codim)
    print("READOUT_SURVIVAL_REQUIRES: delta+c>u")
    print("SUBCRITICAL_NORM_REQUIRES: delta+c<u")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
