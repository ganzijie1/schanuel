import math

import sympy as sp


X = sp.symbols("X")


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        answer += 1
        number //= prime
    return answer


def radial_factors(size):
    answer = []
    points = (
        [(size, j) for j in range(1, size + 1)]
        + [(i, size) for i in range(1, size)]
    )
    for i, j in points:
        divisor = math.gcd(i, j)
        base = 2 ** (i // divisor) * 3 ** (j // divisor)
        answer.append(
            (i, j, int(sp.cyclotomic_poly(divisor, X).subs(X, base)))
        )
    return answer


def shell_factors(size):
    return (
        [2**size * 3**j - 1 for j in range(1, size + 1)]
        + [2**i * 3**size - 1 for i in range(1, size)]
    )


def vandermonde_packet(size):
    return math.prod(
        2**size - 2**index for index in range(1, size)
    ) * math.prod(
        3**size - 3**index for index in range(1, size)
    )


def main(limit=50):
    old_shells = [5]
    old_cells = [5]
    old_box = 5
    historical_vandermonde = 1
    budget = math.log(6) / 2
    maximum = (0.0, None)
    first_failure = None
    records = []
    largest_new_orientation = (0.0, None)
    largest_old_orientation = (0.0, None)
    largest_active_lift = (0.0, None, 1)
    active_lifts = []
    selected = {5, 6, 10, 15, 20, 30, 40, 50}

    for size in range(2, limit + 1):
        factors = radial_factors(size)
        primitive = math.prod(value for _, _, value in factors)
        historical_vandermonde = math.lcm(
            historical_vandermonde, vandermonde_packet(size)
        )

        if size >= 3:
            layer_lcm = 1
            for old_shell in old_shells:
                layer_lcm = math.lcm(
                    layer_lcm, math.gcd(primitive, old_shell)
                )

            exact = math.gcd(primitive, old_box)
            residual = exact // layer_lcm

            simple = 1
            for _, _, new_factor in factors:
                for old_factor in old_cells:
                    simple = math.lcm(
                        simple, math.gcd(new_factor, old_factor)
                    )

            assert layer_lcm % simple == 0
            repeated = (layer_lcm // simple) * residual
            new_values_only = [value for _, _, value in factors]
            new_repetition_content = primitive // math.lcm(
                *new_values_only
            )
            active_lift = repeated // math.gcd(
                repeated, new_repetition_content
            )
            active_lift_normalized = math.log(active_lift) / size**2
            if active_lift_normalized > largest_active_lift[0]:
                largest_active_lift = (
                    active_lift_normalized,
                    size,
                    active_lift,
                )
            if active_lift > 1:
                active_lifts.append((size, active_lift))
            oriented_new = 1
            oriented_old = 1
            for prime, exponent in sp.factorint(repeated).items():
                prime = int(prime)
                exponent = int(exponent)
                largest_new = max(
                    valuation(value, prime) for _, _, value in factors
                )
                largest_old = max(
                    valuation(value, prime) for value in old_cells
                )
                if largest_new <= largest_old:
                    oriented_new *= prime**exponent
                else:
                    oriented_old *= prime**exponent

            square = repeated * repeated
            correction = square // math.gcd(
                square, historical_vandermonde
            )
            normalized = (
                math.log(historical_vandermonde)
                + math.log(correction)
            ) / (2 * size**2)
            correction_normalized = math.log(correction) / size**2

            if normalized > maximum[0]:
                maximum = (normalized, size)
            if normalized >= budget and first_failure is None:
                first_failure = size
            row_arm = math.prod(
                2**size * 3**j - 1 for j in range(1, size)
            )
            column_arm = math.prod(
                2**i * 3**size - 1 for i in range(1, size)
            )
            kernel_small = math.gcd(row_arm, column_arm)
            old_missing_kernel = oriented_old // math.gcd(
                oriented_old, kernel_small
            )
            records.append(
                (
                    normalized,
                    size,
                    correction,
                    oriented_new,
                    oriented_old,
                    old_missing_kernel,
                )
            )
            new_normalized = math.log(oriented_new) / size**2
            old_normalized = math.log(oriented_old) / size**2
            if new_normalized > largest_new_orientation[0]:
                largest_new_orientation = (new_normalized, size)
            if old_normalized > largest_old_orientation[0]:
                largest_old_orientation = (old_normalized, size)

            if size in selected:
                factorization = sp.factorint(correction)
                largest_prime = max(map(int, factorization), default=1)
                print(
                    f"M={size:2d} bound={normalized:.9f} "
                    f"corr/M^2={correction_normalized:.9f} "
                    f"bits={correction.bit_length():4d} "
                    f"largest_p={largest_prime} "
                    f"new={math.log(oriented_new)/size**2:.6f} "
                    f"old={math.log(oriented_old)/size**2:.6f}"
                )

        cells = shell_factors(size)
        shell = math.prod(cells)
        old_shells.append(shell)
        old_cells.extend(cells)
        old_box *= shell

    print(f"budget={budget:.9f}")
    print(f"maximum={maximum[0]:.9f} at M={maximum[1]}")
    print(f"first failure={first_failure}")
    print(
        "largest oriented new="
        f"{largest_new_orientation[0]:.9f} "
        f"at M={largest_new_orientation[1]}"
    )
    print(
        "largest oriented old="
        f"{largest_old_orientation[0]:.9f} "
        f"at M={largest_old_orientation[1]}"
    )
    print(
        "largest active lift="
        f"{largest_active_lift[0]:.9f} "
        f"at M={largest_active_lift[1]} "
        f"Z={sp.factorint(largest_active_lift[2])}"
    )
    print("nontrivial active lifts:")
    cumulative_active_lift = 1
    largest_cumulative_lift = (0.0, None)
    for size, active_lift in active_lifts:
        cumulative_active_lift *= active_lift
        cumulative_normalized = math.log(cumulative_active_lift) / size**3
        if cumulative_normalized > largest_cumulative_lift[0]:
            largest_cumulative_lift = (cumulative_normalized, size)
        print(f"  M={size:2d} Z={sp.factorint(active_lift)}")
    print(
        "active-lift product at final event / M^3="
        f"{math.log(cumulative_active_lift)/active_lifts[-1][0]**3:.9f}; "
        f"eventwise max={largest_cumulative_lift[0]:.9f} "
        f"at M={largest_cumulative_lift[1]}"
    )
    print("nontrivial old-oriented packets:")
    for _, size, _, _, oriented_old, old_missing_kernel in records:
        if oriented_old > 1:
            factors = "*".join(
                f"{int(prime)}^{int(exponent)}"
                for prime, exponent in sp.factorint(oriented_old).items()
            )
            print(
                f"  M={size:2d} old/M^2="
                f"{math.log(oriented_old)/size**2:.9f} "
                f"O={factors} missing-k1={old_missing_kernel}"
            )
    print("top corrected bounds:")
    for (
        normalized,
        size,
        correction,
        oriented_new,
        oriented_old,
        _,
    ) in sorted(records, reverse=True)[:10]:
        factors = "*".join(
            f"{int(prime)}^{int(exponent)}"
            for prime, exponent in sp.factorint(correction).items()
        ) or "1"
        print(
            f"  M={size:2d} bound={normalized:.9f} Z={factors} "
            f"new={math.log(oriented_new)/size**2:.6f} "
            f"old={math.log(oriented_old)/size**2:.6f}"
        )


if __name__ == "__main__":
    main()
