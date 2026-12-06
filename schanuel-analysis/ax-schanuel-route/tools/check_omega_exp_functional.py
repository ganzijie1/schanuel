"""Check a finite rational model of a pre-specialization functional witness.

The matrices are a Q-coordinate model of the finite arithmetic lattice.  This
does not construct the complex period functional; it verifies the linear
certificate once such coordinates are supplied.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

from sympy import Matrix


Rows = Sequence[Sequence[Fraction | int]]


@dataclass(frozen=True)
class OmegaExpWitness:
    # Rows are defect forms theta_a in a chosen Q-basis of Omega.
    theta: Rows
    # Columns are db_1,...,db_r,dc in the same basis.
    logarithmic_vectors: Rows
    # Rows are coordinates in a chosen Q-basis of the value space.
    functional: Rows
    required_rank: int
    # At an absolute Qbar-fibre with algebraic nonzero exponential values,
    # horizontality kills every logarithmic differential direction.
    absolute_qbar_algebraic_fibre: bool = False


def _matrix(rows: Rows) -> Matrix:
    return Matrix([[Fraction(x) for x in row] for row in rows])


def quotient_log_rank(theta: Matrix, vectors: Matrix) -> int:
    """Maximum linear rank of logarithmic vectors modulo defect forms."""
    return Matrix.vstack(theta, vectors.T).rank() - theta.rank()


def validate(witness: OmegaExpWitness) -> list[str]:
    errors: list[str] = []
    theta = _matrix(witness.theta)
    vectors = _matrix(witness.logarithmic_vectors)
    functional = _matrix(witness.functional)

    if theta.cols != vectors.rows:
        errors.append("theta/vector basis dimensions disagree")
    if functional.cols != theta.cols:
        errors.append("functional/domain dimensions disagree")
    if witness.required_rank < 0:
        errors.append("required rank must be nonnegative")
    if witness.absolute_qbar_algebraic_fibre and witness.required_rank > 0:
        errors.append(
            "positive logarithmic rank is impossible at an absolute Qbar "
            "fibre with algebraic exponential values"
        )
    if errors:
        return errors

    available_rank = quotient_log_rank(theta, vectors)
    if available_rank < witness.required_rank:
        errors.append(
            f"Omega_exp quotient rank {available_rank} is below "
            f"required rank {witness.required_rank}"
        )

    if functional * theta.T != Matrix.zeros(functional.rows, theta.rows):
        errors.append("functional does not annihilate all theta defect forms")

    outputs = functional * vectors
    if outputs.rank() < witness.required_rank:
        errors.append(
            f"functional output rank {outputs.rank()} is below "
            f"required rank {witness.required_rank}"
        )
    return errors


if __name__ == "__main__":
    complete = OmegaExpWitness(
        theta=((1, 0, 0),),
        logarithmic_vectors=((0, 0), (1, 0), (0, 1)),
        functional=((0, 1, 0), (0, 0, 1)),
        required_rank=2,
    )
    incomplete = OmegaExpWitness(
        theta=((1, 0),),
        logarithmic_vectors=((1, 0), (0, 1)),
        functional=((1, 0),),
        required_rank=2,
        absolute_qbar_algebraic_fibre=True,
    )
    assert validate(complete) == []
    assert validate(incomplete)
    print("complete Omega_exp witness: accepted")
    print("incomplete Omega_exp witness errors:", validate(incomplete))
