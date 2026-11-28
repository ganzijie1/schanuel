from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "CRC1-FINITE-FORWARD-CLOSURE-THEOREM.md"


def add_label(g, s):
    return tuple(a + b for a, b in zip(g, s))


def linf(v):
    return max(map(abs, v), default=0)


def main() -> None:
    # Four simultaneous directions in a bounded length-three total complex.
    supports = {
        3: {(1, 0), (0, 1), (-1, 0)},
        2: {(0, -2), (1, 1)},
        1: {(-2, 1), (0, 0)},
    }
    initial = {
        3: {(0, 0), (2, 1)},
        2: {(5, -1)},
        1: set(),
        0: {(9, 9)},
    }

    windows = {3: set(initial[3])}
    for i in (2, 1, 0):
        image = {
            add_label(g, s)
            for g in windows[i + 1]
            for s in supports[i + 1]
        }
        windows[i] = set(initial[i]) | image

    for i in (3, 2, 1):
        image = {
            add_label(g, s)
            for g in windows[i]
            for s in supports[i]
        }
        assert image <= windows[i - 1]

    total_halo = sum(max(map(linf, supports[i])) for i in (3, 2, 1))
    assert total_halo == 5

    # Every descendant of a top initial label obeys the Minkowski halo bound.
    frontier = set(initial[3])
    descendants = []
    for i in (3, 2, 1):
        frontier = {add_label(g, s) for g in frontier for s in supports[i]}
        descendants.append(frontier)
    for depth, layer in enumerate(descendants, start=1):
        bound = sum(max(map(linf, supports[i])) for i in range(3, 3 - depth, -1))
        for point in layer:
            assert min(linf(tuple(a - b for a, b in zip(point, root))) for root in initial[3]) <= bound

    text = DOC.read_text(encoding="utf-8")
    for anchor in (
        "FiniteForwardClosure theorem",
        "restricted modules `F_i[W_i]` form a based subcomplex",
        "adaptive simultaneous halo `O_p(h_N)`",
        "SATURATED-H0",
        "PRIMITIVE-CONSTANT",
        "ROY-HALO",
        "ADJACENT-BULK",
        "FINITE-OWNER",
        "does not imply BIR strictness",
    ):
        assert anchor in text, anchor

    print({
        "complex_length": 3,
        "support_directions": sum(map(len, supports.values())),
        "window_sizes": {i: len(windows[i]) for i in sorted(windows)},
        "halo_bound": total_halo,
        "finite_forward_closed": True,
        "crc1_closed": False,
        "completion_claim": False,
        "CRC1_FINITE_FORWARD_CLOSURE": "PASS",
    })


if __name__ == "__main__":
    main()
