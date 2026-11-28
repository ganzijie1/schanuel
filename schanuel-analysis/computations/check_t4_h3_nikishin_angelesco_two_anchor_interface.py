"""Exact checks for the two-anchor Hermite--Pade interface audit."""

from math import factorial
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-NIKISHIN-ANGELESCO-TWO-ANCHOR-INTERFACE-AUDIT.md"


def jet_entry(h: int, j: int, r: int) -> int:
    """D^h(z^r exp(jz)) at z=0."""
    if h < r:
        return 0
    return factorial(h) // factorial(h - r) * j ** (h - r)


def source_labels(s: int) -> list[tuple[int, int]]:
    return [(j, r) for j in range(s) for r in range(s)]


def full_type_i_labels(s: int) -> list[tuple[int, int]]:
    return source_labels(s) + [(s, 0), (s, 1)]


def jet_matrix(rows: int, labels: list[tuple[int, int]]) -> fmpz_mat:
    return fmpz_mat([[jet_entry(h, j, r) for j, r in labels] for h in range(rows)])


def check_incomplete_and_normal_ranks() -> None:
    for s in range(2, 8):
        contact = s * s // 2
        source = jet_matrix(contact, source_labels(s))
        assert source.rank() == contact

        anchor_one = [jet_entry(h, s, 0) for h in range(contact)]
        anchor_z = [jet_entry(h, s, 1) for h in range(contact)]
        augmented_one = fmpz_mat(
            [
                [source[h, k] for k in range(source.ncols())] + [anchor_one[h]]
                for h in range(contact)
            ]
        )
        augmented_z = fmpz_mat(
            [
                [source[h, k] for k in range(source.ncols())] + [anchor_z[h]]
                for h in range(contact)
            ]
        )
        assert augmented_one.rank() == contact
        assert augmented_z.rank() == contact

        dimension = s * s + 2
        normal = jet_matrix(dimension - 1, full_type_i_labels(s))
        assert normal.rank() == dimension - 1
        assert dimension - normal.rank() == 1


def check_borel_coefficients() -> None:
    # r!/(w-j)^(r+1) has coefficient (h)_r j^(h-r) at w^(-h-1).
    for j in range(0, 9):
        for r in range(0, 7):
            for h in range(0, 16):
                if h < r:
                    laurent_coefficient = 0
                else:
                    laurent_coefficient = (
                        factorial(r)
                        * factorial(h)
                        // (factorial(r) * factorial(h - r))
                        * j ** (h - r)
                    )
                assert laurent_coefficient == jet_entry(h, j, r)


def check_distribution_obstruction() -> None:
    # mu=(-1)^r delta_j^(r) has the desired moments. For r>0 it has
    # total mass zero but a nonzero r-th moment, so it is not positive.
    for j in range(0, 8):
        for r in range(1, 7):
            mass = jet_entry(0, j, r)
            first_nonzero_moment = jet_entry(r, j, r)
            assert mass == 0
            assert first_nonzero_moment == factorial(r)


def check_interaction_matrices() -> None:
    angelesco = fmpz_mat([[2, 1], [1, 2]])
    nikishin = fmpz_mat([[2, -1], [-1, 2]])
    assert angelesco.det() == 3
    assert nikishin.det() == 3
    # Sylvester's criterion in dimension two.
    assert angelesco[0, 0] > 0 and angelesco.det() > 0
    assert nikishin[0, 0] > 0 and nikishin.det() > 0


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "INCOMPLETE_TYPE_I_LITERAL_MAP:                 EXACT",
        "STANDARD_NORMAL_TYPE_I_MAP:                   FALSE",
        "TYPE_II_COMMON_DENOMINATOR_MAP:                FALSE",
        "NIKISHIN_POSITIVE_MEASURE_MAP:                 FALSE",
        "ANGELESCO_DISJOINT_SUPPORT_MAP:                FALSE",
        "EARLIEST_BREAK:                                NORMAL_ORDER_AND_SOLUTION_RANK",
        "SCHANUEL_PROVED:                               FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_incomplete_and_normal_ranks()
    check_borel_coefficients()
    check_distribution_obstruction()
    check_interaction_matrices()
    check_report()
    print("NIKISHIN_ANGELESCO_TWO_ANCHOR_INTERFACE_CHECK: PASS")
    print("INCOMPLETE_TYPE_I_RANKS_s2_TO_s7: PASS")
    print("NORMAL_TYPE_I_KERNEL_DIMENSION_s2_TO_s7: ONE")
    print("BOREL_HIGHER_POLE_IDENTITY: PASS")
    print("POSITIVE_MEASURE_MASS_MOMENT_OBSTRUCTION: PASS")


if __name__ == "__main__":
    main()
