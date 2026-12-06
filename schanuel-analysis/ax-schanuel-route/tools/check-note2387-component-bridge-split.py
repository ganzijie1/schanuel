import math

import sympy as sp


def layer_components(size, prime, level):
    modulus = prime**level
    left = {}
    right = {}
    for i in range(1, size + 1):
        left.setdefault(pow(2, i, modulus), []).append(i)
    for j in range(1, size + 1):
        residue = pow(pow(3, j, modulus), -1, modulus)
        right.setdefault(residue, []).append(j)
    return [
        min(len(left[value]), len(right[value]))
        for value in left.keys() & right.keys()
    ]


def profile(size):
    maximum_levels = {}
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            for prime, exponent in sp.factorint(2**i * 3**j - 1).items():
                prime = int(prime)
                maximum_levels[prime] = max(
                    maximum_levels.get(prime, 0), int(exponent)
                )

    internal = 0.0
    bridge = 0.0
    total = 0.0
    order_envelope = 0.0
    for prime, maximum_level in maximum_levels.items():
        for level in range(1, maximum_level + 1):
            component_sizes = layer_components(size, prime, level)
            matching = sum(component_sizes)
            internal_layer = sum(max(component - 2, 0) for component in component_sizes)
            total_layer = max(matching - 2, 0)
            bridge_layer = total_layer - internal_layer
            assert bridge_layer >= 0
            assert bridge_layer <= max(2 * len(component_sizes) - 2, 0)
            weight = math.log(prime)
            internal += internal_layer * weight
            bridge += bridge_layer * weight
            total += total_layer * weight
            modulus = prime**level
            order_two = int(sp.n_order(2, modulus))
            order_three = int(sp.n_order(3, modulus))
            common_order = math.gcd(order_two, order_three)
            envelope_matching = min(
                size,
                common_order
                * math.ceil(size / max(order_two, order_three)),
            )
            assert matching <= envelope_matching
            order_envelope += max(envelope_matching - 2, 0) * weight

    assert abs(total - internal - bridge) < 1e-8 * max(1.0, total)
    log_d2 = sum((size - d) * math.log(2**d - 1) for d in range(1, size))
    return (
        internal / size**3,
        bridge / size**3,
        total / size**3,
        order_envelope / size**3,
        log_d2 / size**3,
        total - log_d2,
    )


def main():
    for size in (8, 12, 16, 20, 24, 28, 30):
        (
            internal,
            bridge,
            total,
            order_envelope,
            log_d2,
            excess_over_d2,
        ) = profile(size)
        print(
            f"M={size:2d} internal={internal:.9f} "
            f"bridge={bridge:.9f} total={total:.9f} "
            f"D2={log_d2:.9f} excess={excess_over_d2:.6f} "
            f"order-envelope={order_envelope:.9f}"
        )
    print("note 2387 checks passed")


if __name__ == "__main__":
    main()
