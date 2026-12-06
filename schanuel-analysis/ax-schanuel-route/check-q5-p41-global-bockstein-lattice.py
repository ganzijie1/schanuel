"""Certify the Q=5, p=41 raw/Bockstein lattice factorization.

The raw K=48 evaluation matrix C factors exactly as C=P*D*B.  Here P is
unimodular, D has four entries 41, and B is the integral first-Bockstein
matrix.  The script also certifies the three relevant DVR quotient types.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
P = 41
N = 24
PERIOD = 20
MULTIPLIER = 8


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    base = load_module("division_rank", "check-primitive-eisenstein-division-rank.py")
    smith = load_module("higher_smith", "check-q5-higher-bockstein-smith.py")

    packets = [
        base.packet_polynomial(5, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]
    values = base.eisenstein_polynomials(92)
    raw = sp.Matrix(base.coefficient_matrix(
        packets[0] * packets[2], 48, N, values
    ))

    bockstein_rows = [list(raw.row(i)) for i in range(PERIOD)]
    for residue in range(N - PERIOD):
        divided = [
            sp.cancel((raw[residue + PERIOD, column]
                       - MULTIPLIER * raw[residue, column]) / P)
            for column in range(N)
        ]
        # Every divided row belongs to the localized integral packet lattice.
        for value in divided:
            denominator = int(sp.denom(value))
            assert denominator % P != 0
        bockstein_rows.append(divided)
    bockstein = sp.Matrix(bockstein_rows)

    diagonal = sp.diag(*([1] * PERIOD + [P] * (N - PERIOD)))
    pascal = sp.eye(N)
    for residue in range(N - PERIOD):
        pascal[PERIOD + residue, residue] = MULTIPLIER

    assert pascal.det() == 1
    assert raw == pascal * diagonal * bockstein

    raw_profile = smith.smith_valuations(raw.tolist(), P, 10)
    bockstein_profile = smith.smith_valuations(bockstein.tolist(), P, 10)
    comparison_profile = smith.smith_valuations(diagonal.tolist(), P, 10)

    assert raw_profile == [0] * 20 + [1] * 3 + [2]
    assert bockstein_profile == [0] * 23 + [1]
    assert comparison_profile == [0] * 20 + [1] * 4

    # The middle quotient is not the direct sum of the two successive
    # quotients: one forced p-class and the residual p-class glue to p^2.
    assert raw_profile != sorted(comparison_profile + [1])[-N:]
    assert sum(raw_profile) == sum(comparison_profile) + sum(bockstein_profile)

    print("exact identity: C = P D B")
    print(f"det(P) = {pascal.det()}")
    print(f"coker(T_raw -> T_B) = (Z_41/41)^4: {comparison_profile}")
    print(f"coker(B -> S)        = Z_41/41:     {bockstein_profile}")
    print(f"coker(C -> S)        = (Z_41/41)^3 + Z_41/41^2: {raw_profile}")
    print("lengths: 4 + 1 = 5; the extension is nonsplit.")


if __name__ == "__main__":
    main()
