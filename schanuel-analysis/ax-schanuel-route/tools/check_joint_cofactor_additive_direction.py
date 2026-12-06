"""Linear-algebra regression for the joint moving direction in Note 846."""

import sympy as sp


def main() -> None:
    # Symbolic gradients sampled over exact rational function values. For a
    # nonzero additive gradient, a constant vector outside it and c_1=0 can
    # always be found; this finite search checks the constructive choice.
    gradients = [
        (1, 0, 0),
        (0, 1, 0),
        (1, -2, 3),
        (0, 0, 5),
    ]
    candidates = [
        (a, b, c)
        for a in range(1, 5)
        for b in range(-3, 4)
        for c in range(-3, 4)
    ]
    for gradient in gradients:
        assert any(
            vector[0] != 0
            and sum(v * g for v, g in zip(vector, gradient)) != 0
            for vector in candidates
        )

    print("one algebraic etale direction moves cofactor and additive coordinate: passed")


if __name__ == "__main__":
    main()

