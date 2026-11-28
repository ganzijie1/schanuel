"""Exact s=13 counterexample to the width-one endpoint-grade conjecture."""

from math import factorial, gcd, lcm
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-WIDTH-ONE-S13-GRADE-COUNTEREXAMPLE.md"
S = 13
N = S * S // 2
MODULUS = 7**10

# Centering is unnecessary: these are canonical residues modulo 7^10.
ELL = [
    0, 0, 0, 0, 0, 0, 0, 201768035, 40353607, 0, 242121642,
    121060821, 161414428, 210803586, 121520722, 136751277,
    143331187, 245068014, 169107697, 255361879, 101423499,
    195951945, 146153059, 105354642, 255962867, 75703596,
    67366822, 238315001, 100715435, 54728737, 4085220,
    130950967, 47863011, 99761795, 261174659, 240839400,
    241445056, 173464691, 180362307, 24906687, 194104700,
    194557888, 92981497, 119149520, 133751996, 227188696,
    9281090, 59332462, 129426311, 76337261, 49071120, 63144088,
    74945437, 48750394, 75030410, 53348232, 85816352, 51795473,
    78691544, 15392172, 76546138, 80421800, 65901498, 81841851,
    69444197, 49538964, 36488628, 87726356, 68095029, 69281113,
    5941402, 81749556, 83416005, 33812366, 81903066, 27435121,
    282475126, 282475210, 282475222, 282475220, 282475201,
    282475213, 1, 0,
]


def exp_column(j: int, r: int) -> list[int]:
    return [
        0 if h < r else factorial(h) // factorial(h - r) * j ** (h - r)
        for h in range(N)
    ]


def labels(bandwidth: int) -> list[tuple[int, int]]:
    return [
        (j, r)
        for j in range(S)
        for r in range(S)
        if j + r <= S + bandwidth
    ]


def hnf_quotient(bandwidth: int):
    labs = labels(bandwidth)
    hnf = fmpz_mat([exp_column(j, r) for j, r in labs]).hnf()
    basis = fmpz_mat([[hnf[i, j] for j in range(N)] for i in range(N)])
    endpoint = fmpz_mat(N, 1, [S**h for h in range(N)])
    coordinates = basis.transpose().solve(endpoint)
    grade = 1
    for i in range(N):
        grade = lcm(grade, int(coordinates[i, 0].denominator))
    return grade, basis, coordinates


def intersect_congruences(R: int, M: int, r: int, m: int):
    if m == 1:
        return R, M
    divisor = gcd(M, m)
    if (r - R) % divisor:
        return None
    reduced = m // divisor
    quotient = ((r - R) // divisor * pow(M // divisor, -1, reduced)) % reduced
    return (R + M * quotient) % (M * reduced), M * reduced


def one_column_multiplier(u, v):
    R, M = 0, 1
    for x, y in zip(u, v):
        scale = lcm(int(x.denominator), int(y.denominator))
        a, b = int(y * scale), int(x * scale)
        divisor = gcd(abs(a), scale)
        if b % divisor:
            return None
        modulus = scale // divisor
        if modulus == 1:
            continue
        residue = (b // divisor * pow((a // divisor) % modulus, -1, modulus)) % modulus
        answer = intersect_congruences(R, M, residue, modulus)
        if answer is None:
            return None
        R, M = answer
    return R, M


def check_certificate() -> None:
    assert len(ELL) == N
    for j, r in labels(0):
        column = exp_column(j, r)
        assert sum(x * y for x, y in zip(ELL, column)) % MODULUS == 0
    pairing = sum(ELL[h] * S**h for h in range(N)) % MODULUS
    assert pairing == 8 * 7**8
    assert MODULUS // gcd(MODULUS, pairing) == 49


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "WIDTH_ONE_GRADE_s13:                         49",
        "WIDTH_ONE_ALL_s_GRADE_ONE:                   FALSE",
        "MINIMUM_REPAIR_BANDWIDTH_s13:                2",
        "SINGLE_COLUMN_REPAIR_IN_SECOND_BAND_s13:     NONE",
        "FULL_SECOND_BAND_GRADE_s13:                  1",
        "SCHANUEL_PROVED:                             FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_certificate()

    grade, basis, coordinate_matrix = hnf_quotient(0)
    assert grade == 49
    assert all((49 * coordinate_matrix[i, 0]).denominator == 1 for i in range(N))

    u = [coordinate_matrix[i, 0] for i in range(N)]
    repairing = []
    for j in range(2, S):
        r = S + 1 - j
        column = fmpz_mat(N, 1, exp_column(j, r))
        coordinate = basis.transpose().solve(column)
        v = [coordinate[i, 0] for i in range(N)]
        if one_column_multiplier(u, v) is not None:
            repairing.append((j, r))
    assert repairing == []

    repaired_grade, _, _ = hnf_quotient(1)
    assert repaired_grade == 1
    check_report()

    print("WIDTH_ONE_S13_COUNTEREXAMPLE_CHECK: PASS")
    print("WIDTH_ONE_GRADE_s13: 49")
    print("MINIMUM_REPAIR_BANDWIDTH_s13: 2")
    print("SINGLE_SECOND_BAND_REPAIRS: NONE")


if __name__ == "__main__":
    main()
