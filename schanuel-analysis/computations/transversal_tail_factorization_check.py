"""Checks the Hall/product characterization of the nested-tail ideal."""

from __future__ import annotations

from adjacent_ideal_modular_a2_scan import exponent_vectors


def in_nested_intersection(exponents: tuple[int, ...], n: int) -> bool:
    if sum(exponents) < 2 * n:
        return False
    for level in range(1, n):
        tail = sum(exponents[level:n]) + sum(exponents[n + level :])
        if tail < 2 * (n - level):
            return False
    return True


def slot_assignment_exists(exponents: tuple[int, ...], n: int) -> bool:
    """Greedily fill high-level slots; nested neighborhoods make this exact."""
    capacity = list(exponents)
    for slot_level in range(n - 1, -1, -1):
        for _ in range(2):
            candidates = [
                variable
                for block in range(slot_level, n)
                for variable in (block, n + block)
                if capacity[variable]
            ]
            if not candidates:
                return False
            # Preserve higher blocks when a lower admissible block is available.
            variable = min(candidates, key=lambda index: index % n)
            capacity[variable] -= 1
    return True


if __name__ == "__main__":
    for n in range(1, 6):
        checked = 0
        for degree in range(2 * n, 2 * n + 4):
            for exponents in exponent_vectors(2 * n, degree):
                assert in_nested_intersection(
                    exponents, n
                ) == slot_assignment_exists(exponents, n)
                checked += 1
        print(f"n={n} checked={checked}")
