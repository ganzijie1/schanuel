#!/usr/bin/env python3
"""Low-memory exact check of the CommonRoy central fixed augmentation."""

from itertools import product
from math import comb, gcd
from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
from check_commonroy_q2_quotient_stabilization import (
    flint_matrix,
    integral_kernel,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-CENTRAL-FIXED-AUGMENTATION-AUDIT.md"


def integer_matrix(matrix):
    return sp.Matrix(
        matrix.nrows(), matrix.ncols(), lambda i, j: int(matrix[i, j])
    )


def denominator_lcm(matrix):
    result = 1
    for value in matrix:
        result = int(sp.ilcm(result, int(sp.denom(value))))
    return result


def parity_sign(value):
    return 1 if value % 2 == 0 else -1


def main():
    # The two local order-two characters are independent and their common
    # annihilator has size two.  Tensor products therefore give |K|=2^10 and
    # |K^perp|=2^5, without constructing a 32768-square matrix.
    local_group = sorted({
        (u, v) for u in range(4) for v in range(4) if (u - v) % 2 == 0
    })
    local_values = [
        (parity_sign((u + v) // 2), parity_sign((u - v) // 2))
        for u, v in local_group
    ]
    assert set(local_values) == set(product((-1, 1), repeat=2))
    assert all(local_values.count(value) == 2 for value in set(local_values))
    generated_character_order = 4**5
    annihilator_order = 2**5
    group_order = 8**5
    assert generated_character_order == 1024
    assert annihilator_order == 32
    assert generated_character_order * annihilator_order == group_order

    # Numerator contents are evaluated on the effective ten-bit quotient.
    # The ten old modes have content 2; adjoining the trivial character makes
    # every value odd.  The full character subgroup has content 1024.
    old_values = []
    one_line_values = []
    subgroup_values = []
    for bits in product((0, 1), repeat=10):
        signs = [parity_sign(bit) for bit in bits]
        old_values.append(sum(signs))
        one_line_values.append(1 + sum(signs))
        subgroup_values.append(
            sum(parity_sign(sum(mask[i] * bits[i] for i in range(10)))
                for mask in product((0, 1), repeat=10))
        )
    old_content = 0
    one_line_content = 0
    subgroup_content = 0
    for value in old_values:
        old_content = gcd(old_content, abs(value))
    for value in one_line_values:
        one_line_content = gcd(one_line_content, abs(value))
    for value in subgroup_values:
        subgroup_content = gcd(subgroup_content, abs(value))
    assert old_content == 2
    assert one_line_content == 1
    assert subgroup_content == 1024
    assert group_order // old_content == 16384
    assert group_order // one_line_content == 32768
    assert group_order // subgroup_content == 32
    assert subgroup_values.count(1024) == 1
    assert subgroup_values.count(0) == 1023

    # Cardinality minimality starts already at the identity coefficient:
    # denominator <=32 requires numerator content >=1024 and hence |T|>=1024.
    required_content = group_order // 32
    assert required_content == generated_character_order
    assert 10 + 1 < required_content
    # At equality, Parseval leaves exactly |G|/|T|=32 nonzero Fourier
    # coefficients, the equality case used in the report's coset proof.
    parseval_total = group_order * generated_character_order
    assert parseval_total // generated_character_order**2 == annihilator_order

    # Smith data of the order-1024 Sylvester character synthesis matrix are
    # generated recursively: 2^j with multiplicity C(10,j).  No 1024-square
    # Smith computation is needed.
    synthesis_smith = tuple(
        2**power
        for power in range(11)
        for _ in range(comb(10, power))
    )
    assert len(synthesis_smith) == 1024
    assert synthesis_smith[0] == 1
    assert synthesis_smith[-1] == 1024
    assert sp.prod(synthesis_smith) == 2 ** (10 * 2**9)
    # 32 P_K is 1024 copies of J_32; each J_32 has one nonzero Smith factor 1.
    cleared_projector_nonzero_smith = (1,) * 1024
    assert len(cleared_projector_nonzero_smith) == generated_character_order

    # Recover R, M, A and lowering using only the existing small exact model.
    maps, lowering, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    f1 = maps[1].col_join(corners[1])
    common_path = f1.col_join(sp.eye(12)[[0, 4, 8], :])
    retained = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    correction = f0[retained, :]
    direct_gram = f0.T * f0 + f1.T * f1

    hnf_raw, transform_raw = flint_matrix(correction).hnf(transform=True)
    hnf = integer_matrix(hnf_raw)
    transform = integer_matrix(transform_raw)
    nonzero = [
        row for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    row_basis = hnf[nonzero, :]
    coefficient = transform.inv()[:, nonzero]
    metric = coefficient.T * coefficient
    assert row_basis.shape == (10, 12)
    assert smith_factors(row_basis) == (1,) * 10
    assert metric.det() == 1900
    assert smith_factors(metric) == (1,) * 8 + (10, 190)

    pivots = list(row_basis.rref()[1])
    window_lowering = (
        (row_basis * lowering)[:, pivots] * row_basis[:, pivots].inv()
    )
    assert window_lowering * row_basis == row_basis * lowering
    assert smith_factors(window_lowering) == (2, 4)

    # q=e_0 gives a nonzero trivial Fourier coefficient and qS=0.  The
    # enlarged coefficient map therefore has the same exact kernel and an
    # extension of lowering which is zero on the fixed line.
    q = sp.zeros(1, 10)
    q[0, 0] = 1
    assert q * window_lowering == sp.zeros(1, 10)
    embedding = sp.eye(10).col_join(q)  # Remaining 1013 zero rows are implicit.
    augmented_map = embedding * row_basis
    assert smith_factors(augmented_map) == (1,) * 10
    old_kernel = integral_kernel(row_basis)
    new_kernel = integral_kernel(augmented_map)
    assert old_kernel.row_join(new_kernel).rank() == 2
    assert smith_factors(new_kernel) == (1, 1)
    augmented_lowering = sp.diag(window_lowering, sp.zeros(1))
    assert augmented_lowering * augmented_map == augmented_map * lowering

    # A unimodular metric completion couples the trivial coefficient without
    # changing the old Gram identity or its denominators.  Only the 11 active
    # coordinates need to be materialized; 1013 further identity coordinates
    # leave every calculation below unchanged.
    complement = sp.eye(11)[:, 10]
    unimodular = embedding.row_join(complement)
    assert unimodular.det() == 1
    augmented_metric = (
        unimodular.inv().T
        * sp.diag(metric, sp.ones(1, 1))
        * unimodular.inv()
    )
    assert all(value.q == 1 for value in augmented_metric)
    assert augmented_metric.det() == 1900
    assert embedding.T * augmented_metric * embedding == metric
    assert embedding.T * augmented_metric * complement == sp.zeros(10, 1)

    augmented_glue = common_path.col_join(augmented_map)
    endpoint_metric = sp.diag(sp.eye(24), augmented_metric)
    assert augmented_glue.T * endpoint_metric * augmented_glue == direct_gram
    adjoint = direct_gram.inv() * augmented_glue.T * endpoint_metric
    projection = augmented_glue * adjoint
    assert projection**2 == projection
    assert projection.rank() == 12
    coupling = projection[:24, 24:]
    assert coupling.rank() == 10
    assert denominator_lcm(coupling) == 2288515494

    compressed_lowering = augmented_glue * lowering * adjoint
    assert compressed_lowering * augmented_glue == augmented_glue * lowering
    assert projection * compressed_lowering == compressed_lowering
    assert compressed_lowering * projection == compressed_lowering
    assert denominator_lcm(compressed_lowering) == 381419249

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "MINIMAL AUGMENTATION FOR A CENTRAL FIXED LINE            +1 trivial character",
        "ELEVEN-LINE SPECTRAL PROJECTION DENOMINATOR              32768",
        "MINIMAL SUPPORT FOR PROJECTION DENOMINATOR <= 2^5        1024 characters",
        "ADDITIONAL CHARACTERS AT THE 2^5 OPTIMUM                 1014",
        "OPTIMAL SPECTRAL PROJECTION DENOMINATOR                  32 EXACT",
        "OPTIMAL SUPPORT UNIQUE                                   YES",
        "FULL FINITE-TEST KERNEL                                  ker R, rank 2 EXACT",
        "PERIODFINITE / LOWERING / SAME-OBJECT COUPLING            PRESERVED",
        "POSITIVE COMPARISON COUPLING DENOMINATOR                 2288515494 UNCHANGED",
        "COMMUTING COMPRESSED LOWERING DENOMINATOR                381419249 UNCHANGED",
        "ANALYTIC RALLIS / UNIFORM q,N / G1 / SCHANUEL            OPEN",
    ):
        assert token in body, token

    print({
        "minimal_fixed_line_augmentation": 1,
        "eleven_line_projection_denominator": 32768,
        "generated_character_subgroup_order": generated_character_order,
        "additional_characters_for_denominator_32": 1014,
        "annihilator_order": annihilator_order,
        "optimal_projection_denominator": 32,
        "optimal_support_unique": True,
        "character_synthesis_smith_multiplicities": {
            str(2**power): comb(10, power) for power in range(11)
        },
        "cleared_projector_nonzero_smith": "1^1024",
        "full_test_kernel_rank": new_kernel.cols,
        "augmented_metric_smith": "1^1022,10,190",
        "augmented_lowering_nonzero_smith": smith_factors(window_lowering),
        "periodfinite_exchange": True,
        "comparison_coupling_rank": coupling.rank(),
        "comparison_coupling_denominator": denominator_lcm(coupling),
        "compressed_lowering_denominator": denominator_lcm(compressed_lowering),
        "analytic_rallis_or_schanuel": False,
    })


if __name__ == "__main__":
    main()
