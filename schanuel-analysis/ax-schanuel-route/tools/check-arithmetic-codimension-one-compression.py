"""Exact ledger checks for Note 1603.

This checks only the dimension implications and the finite-recurrence
combinatorics used in the reduction; it does not claim Schanuel.
"""

from collections import Counter


def check_parameter_tax(limit: int = 40) -> None:
    for n in range(1, limit + 1):
        for d in range(1, limit + 1):
            for r in range(0, limit + 1):
                family_cap = n - 1 + r
                ax_floor = n + d
                compatible = ax_floor <= family_cap
                assert compatible == (r >= d + 1)


def check_fixed_envelope_threshold(limit: int = 100) -> None:
    for n in range(1, limit + 1):
        ax_floor = n + 1
        assert not (ax_floor <= n)
        assert ax_floor <= n + 1


def check_nested_recurrence() -> None:
    # Finite Chow possibilities plus envelopes containing the first M
    # samples: one recurrent envelope at unbounded M contains every fixed
    # sample eventually.
    labels = [m % 3 for m in range(1, 301)]
    recurrent = Counter(labels).most_common(1)[0][0]
    indices = [m for m, label in enumerate(labels, start=1) if label == recurrent]
    assert len(indices) == 100
    for sample_index in range(1, 90):
        assert any(m >= sample_index for m in indices)


if __name__ == "__main__":
    check_parameter_tax()
    check_fixed_envelope_threshold()
    check_nested_recurrence()
    print("arithmetic codimension-one compression ledger: PASS")
