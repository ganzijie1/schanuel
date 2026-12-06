#!/usr/bin/env python3
"""Exact Bezout certificate for the D=21 seventh Pascal column.

The expensive construction is shared with the exact Pascal-boundary audit.
All determinant identities below are over ZZ, not merely modulo 23.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import gcd
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


det = load("determinantal_prefix", "check-determinantal-singularity-prefix.py")
scan = load("central_resonance_scan", "scan-central-pascal-resonances.py")


def exact_matrix() -> fmpz_mat:
    D = 21
    h = det.pas.deep.scan.ceil_two_thirds(D) + 1
    T = det.pas.deep.scan.tau(D) - h
    labels, rational = det.pas.deep.an.top_matrix(D, h, None)
    primitive, _ = det.pas.deep.rees.primitive_matrix(rational, D, T)
    transformed = primitive * det.pas.pascal_frame(labels)
    return det.submatrix(transformed, list(range(5)), list(range(7)))


def maximal_minor(matrix: fmpz_mat, columns: tuple[int, ...]) -> int:
    return int(det.submatrix(matrix, list(range(matrix.nrows())), list(columns)).det())


def cofactor_covector(matrix: fmpz_mat, columns: tuple[int, ...]) -> list[int]:
    """lambda_I with lambda_I^t c = det[c_I,c]."""
    block = det.submatrix(matrix, list(range(5)), list(columns))
    answer = []
    for i in range(5):
        rows = [j for j in range(5) if j != i]
        cofactor = int(det.submatrix(block, rows, list(range(4))).det())
        answer.append((-1) ** (i + 4) * cofactor)
    for j in range(4):
        assert sum(answer[i] * int(block[i, j]) for i in range(5)) == 0
    return answer


def valuation(n: int, p: int) -> int:
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def d21_integer_bezout_audit() -> None:
    matrix = exact_matrix()
    minors = {C: maximal_minor(matrix, C) for C in combinations(range(7), 5)}
    g6 = gcd(*(abs(v) for C, v in minors.items() if 6 not in C))
    g7 = gcd(*(abs(v) for v in minors.values()))

    expected_g7 = (
        2**62 * 3**43 * 5**16 * 7**37 * 11**22
        * 13**37 * 17**5 * 19**5
    )
    assert g7 == expected_g7
    assert g6 == g7 * (2**4 * 7 * 11 * 23)
    assert valuation(g6, 23) == 1 and valuation(g7, 23) == 0

    # Both minors contain the seventh column.  After division by the full
    # determinantal divisor they are already coprime, so no old 5-minor is
    # needed in the Bezout certificate.
    I0 = (0, 3, 4, 5)
    I1 = (1, 2, 4, 5)
    a = minors[I0 + (6,)] // g7
    b = minors[I1 + (6,)] // g7
    expected_a = int(
        "1023562766346945473840358238943182163862127510912467019053627875288080895594304826332674003054601267486397088939666397245091362391789681574689359328534743930596648477642234941245795776518804847587053132154927987749508699709311611369798621560006075864525707768047408082928115089082101619228767872849742856728440089875873664217335371478758023083314234580765328411471467917529489932525087116798675612340096661680242606978941637186084"
    )
    expected_b = int(
        "895942984384162353074372917769812831419367979419459244815104079540067433820082336082584593863007912615560506071940418558511979636494376943277161834575260088482949282535656263653805148082018606742200366581463374647843396071917915322004530104848752600755232173779937853683792702651376815209520197534165991241849168327637242126395242871644495173520748745630872333660244875903877562480327311953653060648695360876008112149118240974675"
    )
    assert (a, b) == (expected_a, expected_b)
    assert gcd(a, b) == 1

    x = -int(
        "171574712010581250975766741231115419162893183521577115038270564563159924575693192177901170535739580723737712547376869051665181126337617961790656759105325941724838037839311191288619023411881303467468738011653503049100189395342014878301567143797971834144629397300156493006974760391391282045486494814387017908443677967082857347609894597746201168540385801572588010859381565168148250771315970783461313719837934426839621402042314632211"
    )
    y = int(
        "196014132508045607837370358252149717726880404360598320544722466859666492719957356007536012068794898079166366285017179056238852403950114089484172532857652421780812040939833376540949958746887499177117674143029289276913553229384750167351194062519914762165961668886510773445476932863056417595313180802934926608422959640220454233452413563524835609329450877412419439098162944831032389963906684098063807099471687463411069476088316530687"
    )
    assert x * a + y * b == 1
    assert x * minors[I0 + (6,)] + y * minors[I1 + (6,)] == g7

    # Cofactor compression: the two large determinants are just two scalar
    # observations lambda_I^t c_7.
    c7 = [int(matrix[i, 6]) for i in range(5)]
    lam0 = cofactor_covector(matrix, I0)
    lam1 = cofactor_covector(matrix, I1)
    assert sum(lam0[i] * c7[i] for i in range(5)) == minors[I0 + (6,)]
    assert sum(lam1[i] * c7[i] for i in range(5)) == minors[I1 + (6,)]

    relation = [14, 10, 13, 1, 0]
    for j in range(6):
        assert sum(relation[i] * int(matrix[i, j]) for i in range(5)) % 23 == 0
    assert sum(relation[i] * c7[i] for i in range(5)) % 23 == 7


def finite_resonance_pattern_audit() -> None:
    # Completeness of this list among all 1036 pairs with D<=40 is checked
    # by scan-central-pascal-resonances.py.  Here we compare every exceptional
    # case and verify that the two excess-two cases have incompatible root
    # behaviour, ruling out the proposed universal (Z-(T+1)) mechanism.
    expected = {
        (6, 7): (1, 0, 0),
        (9, 23): (1, 0, 1),
        (12, 23): (1, 0, 0),
        (12, 29): (1, 2, 1),
        (21, 23): (2, 1, 1),
        (21, 109): (1, 0, 0),
        (24, 37): (1, 0, 1),
        (24, 73): (1, 0, 1),
        (27, 37): (1, 0, 0),
        (27, 59): (1, 0, 2),
        (32, 73): (1, 0, 2),
        (33, 73): (1, 0, 3),
        (37, 59): (1, 0, 0),
        (40, 73): (2, 0, 0),
    }
    for case, wanted in expected.items():
        record = scan.audit_case(*case)
        excess = record["excess"]
        root_order = record["root_multiplicities"][0]
        linear_factor_count = len(record["linear_factors"][0])
        assert (excess, root_order, linear_factor_count) == wanted

        matrix, _, _, _ = scan.primitive_pascal_block(*case)
        lam = record["kernels"][0]
        pairings = [
            sum(lam[i] * int(matrix[i, j]) for i in range(matrix.nrows()))
            % case[1]
            for j in range(matrix.ncols())
        ]
        assert pairings[: record["width"] - 1] == [0] * (record["width"] - 1)
        assert pairings[record["width"] - 1] != 0

    assert expected[(21, 23)][0] == expected[(40, 73)][0] == 2
    assert expected[(21, 23)][1] == 1
    assert expected[(40, 73)][1] == 0


def main() -> None:
    d21_integer_bezout_audit()
    finite_resonance_pattern_audit()
    print("PASS: two seventh-column minors give an exact integer Bezout certificate")
    print("PASS: the D=21 factor 23 is absent from the seven-column divisor")
    print("PASS: all 14 D<=40 resonances obey observability, but no T+1 root rule")


if __name__ == "__main__":
    main()
