"""Exact certificate against the ceiling-log endpoint quotient bound."""

from math import ceil, comb

from flint import fmpz_mat

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import (
    jet_matrix,
    local_determinantal_exponent,
    valuation,
)


def main() -> None:
    q, B, T, prime = 26, 6, 78, 2
    A = q - 1
    rank = T + 1
    assert q == 2 * ceil(T / B)

    old_matrix = fmpz_mat(jet_matrix(A, B - 1, rank, ordinary=False))
    old_basis = column_hnf_basis(old_matrix, rank)
    endpoint_columns = fmpz_mat(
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
    coordinates = old_basis.transpose().solve(endpoint_columns)
    denominator_exponents = [
        valuation(int(coordinates[row, order].q), prime)
        for row in range(rank)
        for order in range(q)
    ]
    assert max(denominator_exponents) == 8
    maximizers = [
        (row, order)
        for row in range(rank)
        for order in range(q)
        if valuation(int(coordinates[row, order].q), prime) == 8
    ]
    assert maximizers == [(78, 25)]
    assert str(coordinates[78, 25]) == (
        "47766249969995435388257390588187881809574336122391479193/256"
    )

    # Independent index certificate: adjoining only the offending endpoint
    # column enlarges the old lattice by exactly 2^8.
    witness = [
        comb(degree, 25) * B ** (degree - 25) if degree >= 25 else 0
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
    assert old_determinant // augmented_determinant == 256
    assert valuation(old_determinant, prime) == 339
    assert valuation(augmented_determinant, prime) == 331

    ceiling_log = 7
    assert prime ** (ceiling_log - 1) < T <= prime**ceiling_log
    assert max(denominator_exponents) == ceiling_log + 1

    # The stronger quotient shortcut fails, but the actual adjacent cyclic
    # kernel remains small and does not refute SaturatedLayerExchange.
    lengths = {
        (endpoint, local_rank): local_determinantal_exponent(
            A, endpoint, local_rank, prime, ordinary=False
        )
        for endpoint in (B - 1, B)
        for local_rank in (T, T + 1)
    }
    assert lengths == {
        (5, 78): 314,
        (5, 79): 339,
        (6, 78): 302,
        (6, 79): 325,
    }
    alpha_minus = lengths[5, 79] - lengths[5, 78]
    alpha_plus = lengths[6, 79] - lengths[6, 78]
    assert (alpha_minus, alpha_plus, alpha_minus - alpha_plus) == (25, 23, 2)
    baseline = 2  # v_2(floor(78/6)!/floor(78/7)!) = v_2(13!/11!).
    assert alpha_minus - alpha_plus <= baseline + ceiling_log

    print("T4_SMALLPRIME_COLUMN_QUOTIENT_CEIL_LOG_COUNTEREXAMPLE=PASS")
    print("PARAMETERS=(A=25,B=6,T=78,p=2,k=79)")
    print("ENDPOINT_ORDER_25_COLUMN_INDEX=256")
    print("COLUMN_QUOTIENT_2_PRIMARY_EXPONENT_AT_LEAST=8")
    print("CEIL_LOG_2_T=7")
    print("COLUMN_QUOTIENT_CEIL_LOG_BOUND=FALSE")
    print("HASSE_EXCHANGE_DATA=(alpha_minus=25,alpha_plus=23,gain=2,baseline=2)")
    print("HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND_AT_CERTIFICATE=TRUE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
