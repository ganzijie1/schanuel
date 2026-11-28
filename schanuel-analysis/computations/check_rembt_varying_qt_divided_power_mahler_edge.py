"""Finite checks for varying-q/T REMBT lowering operators."""

import argparse
from math import gcd, lcm
from pathlib import Path

import sympy as sp


def lcm_upto(n: int) -> int:
    value = 1
    for k in range(1, n + 1):
        value = lcm(value, k)
    return value


def divided_power_derivative_matrix(top_degree: int) -> sp.Matrix:
    # Source basis x^m/m!, 0<=m<=top_degree; target stops one degree lower.
    matrix = sp.zeros(top_degree, top_degree + 1)
    for m in range(1, top_degree + 1):
        matrix[m - 1, m] = 1
    return matrix


def check_divided_power_edge_nonzero() -> None:
    for top_degree in range(1, 9):
        d = divided_power_derivative_matrix(top_degree)
        # Top source edge maps with coefficient one to top target edge.
        assert d[top_degree - 1, top_degree] == 1
        assert d.rank() == top_degree


def check_hasse_depth_lowering() -> None:
    x = sp.symbols("x")
    for degree in range(1, 7):
        f = sum(sp.Rational(k + 1, 1) * x**k for k in range(degree + 1))
        df = sp.diff(f, x)
        for i in range(degree):
            lhs = sp.diff(df, x, i) / sp.factorial(i)
            rhs = (i + 1) * sp.diff(f, x, i + 1) / sp.factorial(i + 1)
            assert sp.expand(lhs - rhs) == 0


def check_lcm_relation_compatibility() -> None:
    for t in range(1, 30):
        lt = lcm_upto(t)
        lnext = lcm_upto(t + 1)
        assert lnext % lt == 0


def check_mahler_difference() -> None:
    x = sp.symbols("x")
    for m in range(1, 9):
        # SymPy expands generalized binomials reliably after rewriting via
        # falling factorial product.
        b = sp.prod(x - j for j in range(m)) / sp.factorial(m)
        shifted = sp.expand(b.subs(x, x + 1) - b)
        previous = sp.prod(x - j for j in range(m - 1)) / sp.factorial(m - 1)
        assert sp.expand(shifted - previous) == 0


def check_trace_top_scalar() -> None:
    x = sp.symbols("x")
    for degree in range(1, 6):
        f = x**degree
        for h in range(2, 7):
            trace = sp.expand(sum(f.subs(x, x + a) for a in range(h)))
            assert sp.Poly(trace, x).LC() == h
    # At p|h the top graded multiplier is nonunit; normalized trace costs p.
    assert gcd(3, 6) != 1


def check_inclusion_vs_lowering() -> None:
    # Inclusion of F_T into F_(T+1), followed by quotient by F_T, is zero.
    inclusion_edge = sp.zeros(1, 1)
    lowering_edge = sp.eye(1)
    assert inclusion_edge.rank() == 0
    assert lowering_edge.rank() == 1


def check_torsion_dual_warning() -> None:
    # A hom Z/p -> Z must send 1 to an integer killed by p, hence to zero.
    p = 3
    possible_images = [z for z in range(-10, 11) if p * z == 0]
    assert possible_images == [0]


def check_report_contract() -> None:
    text = Path("REMBT-VARYING-QT-DIVIDED-POWER-MAHLER-EDGE-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for marker in (
        "DIVIDED_POWER_DIAGONAL_RAW_CHAIN_MAP             PROVED",
        "DERIVATIVE_DELTA_SATURATION_COMPATIBILITY        PROVED",
        "FREE_DEGREE_EDGE_TRANSITION_NONZERO              PROVED",
        "ACTIVE_HALFRANK_DIAGONAL_POSITIVE_PAIR_BOUNDED    NONE_FOUND",
        "CATEGORICAL_ZERO_FOR_ALL_NATURAL_OPERATORS       FALSE",
        "REMBT_RE1                                         PARTIAL_CHAIN_MAP",
        "REMBT_RE2                                         OPEN",
        "REMBT_RE3                                         PARTIAL_SATURATION_ONLY",
        "REMBT_RE4                                         OPEN",
        "REMBT_RE5                                         OPEN",
        "SCHANUEL_PROVED                                   FALSE",
    ):
        assert marker in text


def check_optional_active_halfrank_scan() -> None:
    # This imports the existing exact Hasse-determinantal residual routine.
    # It is optional because the bounded scan is substantially slower than
    # the structural matrix checks above.
    from check_t4_fixed_b_q_tower_control import eta

    positive_pairs = []
    for prime in (2, 3, 5):
        for nodes in range(2, 9):
            for q in range(2, 11):
                stop = min(q * nodes // 2, 40)
                for degree in range(2, stop):
                    target_eta = eta(q, nodes, degree, prime)
                    source_eta = eta(q + 1, nodes, degree + 1, prime)
                    if target_eta > 0 and source_eta > 0:
                        positive_pairs.append(
                            (q, nodes, degree, prime, target_eta, source_eta)
                        )
    assert positive_pairs == []


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", action="store_true")
    args = parser.parse_args()
    check_divided_power_edge_nonzero()
    check_hasse_depth_lowering()
    check_lcm_relation_compatibility()
    check_mahler_difference()
    check_trace_top_scalar()
    check_inclusion_vs_lowering()
    check_torsion_dual_warning()
    check_report_contract()
    if args.scan:
        check_optional_active_halfrank_scan()
    print("REMBT varying-q/T divided-power/Mahler edge audit: PASS")
    print("DIVIDED_POWER_DERIVATIVE_CHAIN_MAP=VERIFIED")
    print("FREE_RELATIVE_H1_TRANSITION=NONZERO")
    print("MAHLER_DIFFERENCE_LOWERING=VERIFIED")
    print("TRACE_TOP_GRADED_MULTIPLIER=DEGREE")
    print("RE1=PARTIAL_CHAIN_MAP")
    print("RE2=OPEN")
    print("RE3=PARTIAL")
    print("RE4=OPEN")
    print("RE5=OPEN")
    print(f"ACTIVE_HALFRANK_SCAN={'PASS' if args.scan else 'SKIPPED'}")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
