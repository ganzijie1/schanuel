"""Finite audit of Note 1724.  This script proves no transcendence theorem."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Node:
    dependencies: tuple[str, ...]
    available: bool


def closure(nodes: dict[str, Node]) -> set[str]:
    reached: set[str] = set()
    changed = True
    while changed:
        changed = False
        for name, node in nodes.items():
            if node.available and all(dep in reached for dep in node.dependencies):
                if name not in reached:
                    reached.add(name)
                    changed = True
    return reached


# The hypothetical theorem includes chart selection/lift height, additive
# two-residual Bezout height, exact content, and uniform constants.  It is
# deliberately switched on here to audit only what would then follow.
nodes = {
    "lower_arity_induction": Node((), True),
    "minimal_isolation": Node(("lower_arity_induction",), True),
    "arithmetic_compression": Node(("minimal_isolation",), False),
    "algebraic_direction": Node(("arithmetic_compression",), False),
    "algebraic_character_exists": Node(("algebraic_direction",), False),
    "real_positive_anchor": Node((), True),  # an extra hypothesis
    "analytic_zero_removal": Node(("real_positive_anchor",), True),
    "real_hciz_edges": Node(("real_positive_anchor",), True),
    "active_set_multiplicity": Node(("real_positive_anchor",), True),
    "normalized_residual_ideal": Node(("real_positive_anchor",), True),
    "two_residual_full_height_theorem": Node(
        ("normalized_residual_ideal",), True
    ),
    "uniform_delta_ledger": Node(
        (
            "analytic_zero_removal",
            "real_hciz_edges",
            "active_set_multiplicity",
            "two_residual_full_height_theorem",
        ),
        True,
    ),
    "anchored_algebraic_independence": Node(("uniform_delta_ledger",), True),
    # These have genuinely additional inputs, represented as unavailable.
    "unanchored_rai2_bridge": Node(("anchored_algebraic_independence",), False),
    "full_rai2": Node(("unanchored_rai2_bridge",), True),
    "general_minimal_counterexample_excluded": Node(
        (
            "algebraic_direction",
            "algebraic_character_exists",
            "anchored_algebraic_independence",
        ),
        True,
    ),
    "all_arities_toric_reduction": Node(
        ("general_minimal_counterexample_excluded",), False
    ),
    "schanuel": Node(("all_arities_toric_reduction",), True),
}

reached = closure(nodes)
assert "anchored_algebraic_independence" in reached
assert "algebraic_direction" not in reached
assert "algebraic_character_exists" not in reached
assert "full_rai2" not in reached
assert "general_minimal_counterexample_excluded" not in reached
assert "schanuel" not in reached

# A finite leading-coefficient instance of the order delta -> S -> T.
# upper = (A/delta + C_edge*S*delta) T log T, lower = (S/2) T log T.
A = 3.0
C_edge = 2.0
delta = 1.0 / (16.0 * C_edge)
S = 1600
upper_coefficient = A / delta + C_edge * S * delta
zero_removal_coefficient = S / 2.0
assert 0.0 < delta < 1.0
assert upper_coefficient < zero_removal_coefficient

# Merely writing O_S(T log T) is insufficient: an allowed leading constant
# such as S^2 overwhelms the linear zero-removal coefficient.
uncontrolled_upper = upper_coefficient + S**2
assert uncontrolled_upper > zero_removal_coefficient

print("PASS: finite dependency and delta-S ledger audit")
print("REACHED:", ", ".join(sorted(reached)))
print("NOT REACHED: full RAI2, general minimal counterexample, Schanuel")
print("SCOPE: finite audit only; no height theorem or transcendence proof")
