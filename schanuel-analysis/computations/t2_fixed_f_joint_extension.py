"""Joint colour leakage from the fixed-F four-dimensional adjoint bundle.

The audit is restricted to the ordinary regular bulk.  It works in the
constant Q+W+C2+C1+C3 flag, computes the exact colour generator, and forms
its exterior derivation without materializing any transfer products.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J


BLOCKS = {
    "Q": (0, 1),
    "W": (2, 3),
    "C2": (4, 5),
    "C1": (6, 7),
    "C3": (8, 9),
}
BLOCK_ORDER = tuple(BLOCKS)


def rational_order(value, variable):
    if value == 0:
        return -sp.oo
    numerator, denominator = sp.fraction(sp.cancel(value))
    return sp.degree(numerator, variable) - sp.degree(denominator, variable)


def exterior_derivation(matrix: sp.Matrix):
    pairs = list(combinations(range(matrix.rows), 2))
    identity = sp.eye(matrix.rows)
    derivation = sp.Matrix(
        len(pairs),
        len(pairs),
        lambda row, column: (
            matrix[pairs[row][0], pairs[column][0]]
            * identity[pairs[row][1], pairs[column][1]]
            + identity[pairs[row][0], pairs[column][0]]
            * matrix[pairs[row][1], pairs[column][1]]
            - matrix[pairs[row][0], pairs[column][1]]
            * identity[pairs[row][1], pairs[column][0]]
            - identity[pairs[row][0], pairs[column][1]]
            * matrix[pairs[row][1], pairs[column][0]]
        ),
    )
    return pairs, derivation


def sector_indices(pairs):
    coordinate_block = {
        coordinate: name
        for name, coordinates in BLOCKS.items()
        for coordinate in coordinates
    }
    sectors = {}
    for index, pair in enumerate(pairs):
        names = (coordinate_block[pair[0]], coordinate_block[pair[1]])
        key = tuple(sorted(names, key=BLOCK_ORDER.index))
        sectors.setdefault(key, []).append(index)
    return sectors


def audit() -> dict:
    e, _, _, section, _, _ = construct_section()
    flag = constant_flag_basis()
    frame = section.row_join(kernel_basis() * flag)
    generator = (
        frame.inv(method="DM") * sp.diag(*UPPER_COL_J) * frame
    ).applyfunc(sp.cancel)

    vector_blocks = {}
    for target_name, target_coordinates in BLOCKS.items():
        for source_name, source_coordinates in BLOCKS.items():
            block = generator.extract(target_coordinates, source_coordinates)
            if block == sp.zeros(2):
                continue
            orders = sorted({
                int(rational_order(value, e)) for value in block if value != 0
            })
            vector_blocks[(target_name, source_name)] = {
                "rank": block.rank(),
                "orders": tuple(orders),
            }

    pairs, exterior = exterior_derivation(generator)
    sectors = sector_indices(pairs)
    sample = exterior.subs(e, 10)
    sector_edges = {}
    for target, target_rows in sectors.items():
        for source, source_columns in sectors.items():
            block = exterior.extract(target_rows, source_columns)
            sample_block = sample.extract(target_rows, source_columns)
            rank = sample_block.rank()
            if rank == 0:
                assert block == sp.zeros(len(target_rows), len(source_columns))
                continue
            orders = sorted({
                int(rational_order(value, e)) for value in block if value != 0
            })
            sector_edges[(target, source)] = {
                "generic_rank_lower_bound": rank,
                "maximum_generator_order": max(orders),
                "maximum_joint_colour_step_order": max(orders) - 1,
            }

    terminal_sector = ("C1", "C3")
    terminal_indices = sectors[terminal_sector]
    terminal_self = exterior.extract(terminal_indices, terminal_indices)
    assert terminal_self == 5 * sp.eye(4)
    layers = [{terminal_sector}]
    closure = {terminal_sector}
    while True:
        new = {
            source
            for (target, source) in sector_edges
            if target in closure and source not in closure
        }
        if not new:
            break
        layers.append(new)
        closure.update(new)

    all_sectors = set(sectors)
    assert closure == all_sectors
    first_leakage = {
        source: {
            **sector_edges[(terminal_sector, source)],
            "exact_generic_rank": exterior.extract(
                sectors[terminal_sector], sectors[source]
            ).rank(),
        }
        for source in all_sectors
        if (terminal_sector, source) in sector_edges
        and source != terminal_sector
    }

    layer_ledger = []
    prior = set(layers[0])
    for depth, layer in enumerate(layers[1:], start=1):
        target_rows = sum((sectors[key] for key in prior), [])
        source_columns = sum((sectors[key] for key in layer), [])
        symbolic_block = exterior.extract(target_rows, source_columns)
        sample_block = sample.extract(target_rows, source_columns)
        orders = [
            int(rational_order(value, e))
            for value in symbolic_block if value != 0
        ]
        layer_ledger.append({
            "depth": depth,
            "new_sectors": tuple(sorted(layer)),
            "new_dimension": len(source_columns),
            "exact_generic_rank": symbolic_block.rank(),
            "maximum_generator_order": max(orders),
            "maximum_joint_colour_step_order": max(orders) - 1,
        })
        prior.update(layer)

    result = {
        "vector_block_data": vector_blocks,
        "terminal_sector": terminal_sector,
        "terminal_dimension": len(sectors[terminal_sector]),
        "terminal_associated_graded_generator": "5*I_4",
        "positive_colour_orientation_factor": "((j+1)/j)^20",
        "first_leakage": first_leakage,
        "backward_extension_layers": tuple(
            tuple(sorted(layer)) for layer in layers
        ),
        "closed_sector_count": len(closure),
        "closed_coordinate_dimension": sum(len(sectors[key]) for key in closure),
        "extension_layer_ledger": tuple(layer_ledger),
        "proper_finite_flag_sector_extension_closed": False,
        "rank_certificate_specialization": 10,
        "joint_step_order_rule": "generator e-order minus one for 1/j, e/j bounded",
        "claim_scope": "ordinary regular bulk only",
        "central_defect_or_all_B_claimed": False,
    }
    print(result)
    return result


if __name__ == "__main__":
    audit()
