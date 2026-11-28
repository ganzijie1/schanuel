"""Low-memory audits for selected polynomial right inverses.

This imports the exact linearization already used by the project and scans
small parameters one target at a time, avoiding symbolic maximal minors.
"""

from math import ceil

from distributed_selector_right_inverse import minimum_degree


def scan(A, B, K, extra_blocks=4, maximum_degree=10):
    state_dimension = (A + 1) * (B + 1)
    first_square = ceil(state_dimension / K)
    print(
        {
            "scan": (A, B, K),
            "state_dimension": state_dimension,
            "first_square_L": first_square,
        },
        flush=True,
    )
    for L in range(first_square, first_square + extra_blocks + 1):
        worst = -1
        failed = False
        for color in range(B + 1):
            for derivative in range(A + 1):
                try:
                    degree = minimum_degree(
                        A,
                        B,
                        L,
                        K,
                        color,
                        derivative,
                        maximum=maximum_degree,
                    )
                except ArithmeticError:
                    failed = True
                    break
                worst = max(worst, degree)
            if failed:
                break
        print(
            {
                "A": A,
                "B": B,
                "K": K,
                "L": L,
                "worst_minimum_degree": None if failed else worst,
            },
            flush=True,
        )


def constant_factor_scan(maximum_A=5, maximum_B=6):
    """Test the candidate L=2(B+1), K=A+1 degree bound.

    Only the highest spectral/derivative coordinate is tested here.  The
    exhaustive all-target scans above are deliberately kept small.
    """
    for A in range(1, maximum_A + 1):
        for B in range(1, maximum_B + 1):
            degree = minimum_degree(
                A,
                B,
                2 * (B + 1),
                A + 1,
                B,
                A,
                maximum=A,
            )
            print(
                {
                    "constant_factor": (A, B),
                    "degree": degree,
                    "candidate_bound": A // 2,
                },
                flush=True,
            )


if __name__ == "__main__":
    for parameters in ((1, 1, 2), (2, 1, 3), (2, 2, 3), (3, 1, 4), (3, 2, 4)):
        scan(*parameters)
    constant_factor_scan()
