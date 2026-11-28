"""Light ledger checker for the dense second-shear rank extraction.

The expensive operator-to-matrix extraction lives in
``t2_joint_dense_second_shear.py``.  This checker intentionally verifies the
recorded exact rank/nullity ledger and, crucially, prevents linear
compatibility from being promoted to an exact shear.
"""

from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class BranchCertificate:
    branch: Fraction
    equations: int
    unknowns: int
    rank_a2: int
    rank_a1: int
    rank: int
    augmented_rank: int
    exact_shifted_inverse_checked: bool
    full_back_substitution_checked: bool

    @property
    def compatible(self) -> bool:
        return self.rank == self.augmented_rank

    @property
    def nullity(self) -> int:
        return self.unknowns - self.rank


def main() -> None:
    certificates = (
        BranchCertificate(Fraction(-1, 12), 200, 100, 2, 3, 56, 56, False, False),
        BranchCertificate(Fraction(-1, 24), 200, 100, 2, 3, 57, 57, False, False),
    )
    assert tuple(c.nullity for c in certificates) == (44, 43)
    assert all(c.compatible for c in certificates)
    assert all(c.rank_a2 == 2 and c.rank_a1 == 3 for c in certificates)
    assert all(not c.exact_shifted_inverse_checked for c in certificates)
    assert all(not c.full_back_substitution_checked for c in certificates)
    assert Fraction(-736, 45) - Fraction(-148, 9) == Fraction(4, 45)
    print({
        "branches": tuple(str(c.branch) for c in certificates),
        "exact_ranks": tuple((c.rank, c.augmented_rank) for c in certificates),
        "linear_solution_dimensions": tuple(c.nullity for c in certificates),
        "restricted_six_parameter_obstruction": Fraction(4, 45),
        "general_linear_homological_compatibility": True,
        "exact_order_e_shear_constructed": False,
        "next_formal_order_reached": False,
        "analytic_or_sectorial_claim": False,
        "all_B_claim": False,
    })


if __name__ == "__main__":
    main()
