"""Checks the integer-lattice bounds for independent low-contact objects."""

from __future__ import annotations

from math import factorial, gcd, log
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-INDEPENDENT-LOW-CONTACT-INTEGER-FAMILY.md"


def jet_matrix(m: int, d: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < r
                else factorial(h) // factorial(h - r) * j ** (h - r)
                for j in range(m)
                for r in range(d)
            ]
            for h in range(order)
        ]
    )


def primitive(row: list[int]) -> list[int]:
    content = 0
    for value in row:
        content = gcd(content, abs(value))
    assert content > 0
    return [value // content for value in row]


def check_small_exact_lattices() -> None:
    for t in (2, 3):
        m = d = t * t
        dimension = m * d
        order = t**3
        rank = dimension - order
        matrix = jet_matrix(m, d, order)
        assert matrix.rank() == order

        # H=T*A^t; the zero HNF rows give a saturated integer kernel basis.
        hnf, transform = matrix.transpose().hnf(transform=True)
        assert hnf == transform * matrix.transpose()
        zero_rows = [
            i
            for i in range(dimension)
            if not any(hnf[i, j] for j in range(order))
        ]
        assert len(zero_rows) == rank
        vectors = [
            primitive([int(transform[i, j]) for j in range(dimension)])
            for i in zero_rows[:t]
        ]
        family = fmpz_mat(vectors)
        assert family.rank() == t
        assert matrix * family.transpose() == fmpz_mat(order, t)
        assert all(gcd(*[abs(value) for value in row]) == 1 for row in vectors)

        # Rank t guarantees a nonzero t by t marked-coordinate minor.
        family_hnf = family.hnf()
        assert family_hnf.rank() == t


def minkowski_log_bound(t: int) -> float:
    dimension = t**4
    order = t**3
    lattice_rank = dimension - order
    family_rank = t
    log_entry_bound = (order - 1) * log(order)
    log_covolume_bound = order * (log_entry_bound + 0.5 * log(dimension))
    log_ball_factor = 0.5 * lattice_rank * log(lattice_rank)
    return (log_covolume_bound + log_ball_factor) / (
        lattice_rank - family_rank + 1
    )


def check_asymptotic_bound() -> None:
    print("t Q N R logH_bound logH/N logH/(N2/Q)")
    prior_ratio = float("inf")
    for t in (4, 8, 16, 32, 64, 128, 256, 512):
        dimension = t**4
        order = t**3
        lattice_rank = dimension - order
        bound = minkowski_log_bound(t)
        ratio = bound / order
        capacity_scale = order * order / dimension
        assert ratio < prior_ratio
        prior_ratio = ratio
        assert lattice_rank > t
        print(
            t,
            dimension,
            order,
            lattice_rank,
            f"{bound:.9g}",
            f"{ratio:.9g}",
            f"{bound/capacity_scale:.9g}",
        )
    assert prior_ratio < 0.05


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "JET_MATRIX_ROW_RANK_N:                              PROVED",
        "KERNEL_LATTICE_RANK_Q_MINUS_N_AND_SATURATED:       PROVED",
        "L_INDEPENDENT_PRIMITIVE_INTEGER_OBJECTS:           PROVED",
        "NONZERO_MARKED_L_BY_L_MINOR:                       PROVED_EXISTENTIAL",
        "HEIGHT_O_N_IN_T_WINDOW:                            PROVED",
        "REQUESTED_O_N2_OVER_Q_PLUS_o_N:                    PROVED",
        "SHARP_HEIGHT_O_N2_OVER_Q:                          OPEN",
        "PREASSIGNED_UNIT_ANCHOR_FOR_EACH_OBJECT:           NOT_PROVED",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_small_exact_lattices()
    check_asymptotic_bound()
    check_report_contract()
    print("T4_H3_INDEPENDENT_LOW_CONTACT_INTEGER_FAMILY_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
