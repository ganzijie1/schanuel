"""Audit the formal-shell/Pi_n bijection and the QRSB/JNB flag gap."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load_actual():
    path = HERE / "check-actual-triangular-jet-modp.py"
    spec = importlib.util.spec_from_file_location("actual_jnb", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ACTUAL = load_actual()


def formal_shell(n: int) -> list[tuple[int, int]]:
    """Z^(n-k) Qhat^k, in decreasing radial order."""
    return [(n - k, k) for k in range(1, n + 1)]


def beta_label(n: int, position: int) -> tuple[int, int, int, int]:
    """Associated-graded label of shell position 1 <= position <= n."""
    c = (n + 3) // 2
    if position <= c:
        return (1, c - position + 1, 0, 0)
    arm = position - c
    v = (arm + 1) // 2
    a = 1 if arm % 2 else 0
    return (1, a, 0, v)


def rank_profile(matrix: sp.Matrix) -> list[int]:
    return [matrix[:, :width].rank() for width in range(1, matrix.cols + 1)]


def audit(maximum: int) -> None:
    previous = []
    for n in range(1, maximum + 1):
        shell = formal_shell(n)
        labels = [beta_label(n, position) for position in range(1, n + 1)]
        predicted = ACTUAL.predicted_source_pivots(n)
        assert labels == predicted[:n], (n, shell, labels, predicted[:n])
        assert len(set(labels)) == n

        # The two arm labels at level v have the same activation when each
        # is placed on its smallest honest cap m=a+2v.
        for _u, a, r, v in labels:
            assert r == 0
            if v:
                cap = a + 2 * v
                activation = cap - a + r + 2  # u=1
                assert activation == 2 * v + 2

        previous = predicted

    # A terminal prescribed Schur minor can be nonzero while the pivot word
    # jumps strictly earlier.  Both matrices have the identical selected
    # right-hand minor I_c and hence identical scalar Schur factors.
    c = 3
    zero = sp.zeros(c)
    identity = sp.eye(c)
    good = zero.row_join(identity)
    bad = identity.row_join(identity)
    selected = list(range(c, 2 * c))
    assert good[:, selected].det() == bad[:, selected].det() == 1
    assert rank_profile(good) == [0, 0, 0, 1, 2, 3]
    assert rank_profile(bad) == [1, 2, 3, 3, 3, 3]
    assert good.rref()[1] == tuple(selected)
    assert bad.rref()[1] == tuple(range(c))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=30)
    args = parser.parse_args()
    audit(args.maximum)
    print(f"formal shell/Pi_n bijection through n={args.maximum}: accepted")
    print("QRSB terminal minor does not determine the JNB pivot flag: accepted")
