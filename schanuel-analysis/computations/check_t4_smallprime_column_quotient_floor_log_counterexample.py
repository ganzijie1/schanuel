"""Exact HNF/SNF certificate against the floor-log column-quotient bound."""

from math import ceil, comb

from flint import fmpz_mat

from check_t4_smallprime_hasse_residual_reduction import (
    jet_matrix,
    local_determinantal_exponent,
    valuation,
)


def column_hnf_basis(matrix: fmpz_mat, rank: int) -> fmpz_mat:
    """Return a row basis for the column lattice of a full-row-rank matrix."""
    full_hnf = matrix.transpose().hnf()
    basis = fmpz_mat(
        [[full_hnf[row, column] for column in range(rank)] for row in range(rank)]
    )
    assert basis.det()
    return basis


def main() -> None:
    q, B, T, prime = 17, 7, 51, 2
    A = q - 1
    rank = T + 1
    assert q >= 2 * ceil(T / B)

    old_matrix = fmpz_mat(jet_matrix(A, B - 1, rank, ordinary=False))
    old_basis = column_hnf_basis(old_matrix, rank)
    new_columns = fmpz_mat(
        [
            [
                comb(degree, order) * B ** (degree - order)
                if order <= degree
                else 0
                for order in range(q)
            ]
            for degree in range(rank)
        ]
    )

    # If H has the old column-lattice basis as its rows, H^T X=V gives
    # exact coordinates of all new endpoint columns modulo that lattice.
    coordinates = old_basis.transpose().solve(new_columns)
    denominator_exponents = [
        valuation(int(coordinates[row, order].q), prime)
        for row in range(rank)
        for order in range(q)
    ]
    assert max(denominator_exponents) == 6
    maximizers = [
        (row, order)
        for row in range(rank)
        for order in range(q)
        if valuation(int(coordinates[row, order].q), prime) == 6
    ]
    assert maximizers == [(51, 16)]
    assert str(coordinates[51, 16]) == (
        "606676496589548256000363133276944166621/64"
    )

    # A second exact certificate uses the index change after adjoining just
    # the order-16 column at the new node.
    witness = [
        comb(degree, 16) * B ** (degree - 16) if degree >= 16 else 0
        for degree in range(rank)
    ]
    augmented_hnf = fmpz_mat(old_matrix.transpose().tolist() + [witness]).hnf()
    augmented_basis = fmpz_mat(
        [
            [augmented_hnf[row, column] for column in range(rank)]
            for row in range(rank)
        ]
    )
    old_determinant = abs(int(old_basis.det()))
    augmented_determinant = abs(int(augmented_basis.det()))
    assert valuation(old_determinant, prime) == 154
    assert valuation(augmented_determinant, prime) == 148
    assert old_determinant // augmented_determinant == 64

    floor_log = 5
    ceil_log = 6
    assert prime**floor_log <= T < prime ** (floor_log + 1)
    assert max(denominator_exponents) > floor_log
    assert max(denominator_exponents) == ceil_log

    # The adjacent target itself still holds.  These four exact Smith lengths
    # also show that the 2-primary quotient at rank 52 is cyclic of order 64:
    # its order valuation and exponent are both six.
    lengths = {
        (endpoint, local_rank): local_determinantal_exponent(
            A, endpoint, local_rank, prime, ordinary=False
        )
        for endpoint in (B - 1, B)
        for local_rank in (T, T + 1)
    }
    assert lengths == {
        (6, 51): 138,
        (6, 52): 154,
        (7, 51): 133,
        (7, 52): 148,
    }
    alpha_minus = lengths[6, 52] - lengths[6, 51]
    alpha_plus = lengths[7, 52] - lengths[7, 51]
    assert (alpha_minus, alpha_plus, alpha_minus - alpha_plus) == (16, 15, 1)
    baseline = 0  # v_2(floor(51/7)!/floor(51/8)!) = v_2(7!/6!).
    assert alpha_minus - alpha_plus <= baseline + ceil_log

    print("T4_SMALLPRIME_COLUMN_QUOTIENT_FLOOR_LOG_COUNTEREXAMPLE=PASS")
    print("PARAMETERS=(A=16,B=7,T=51,p=2,k=52)")
    print("COLUMN_QUOTIENT_2_PRIMARY_ORDER_EXPONENT=6")
    print("COLUMN_QUOTIENT_2_PRIMARY_GROUP=CYCLIC_ORDER_64")
    print("COLUMN_QUOTIENT_FLOOR_LOG_BOUND=FALSE")
    print("COLUMN_QUOTIENT_CEIL_LOG_BOUND_AT_CERTIFICATE=EQUALITY")
    print("HASSE_EXCHANGE_DATA=(alpha_minus=16,alpha_plus=15,gain=1,baseline=0)")
    print("HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND_AT_CERTIFICATE=TRUE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
