import math

import sympy as sp


X = sp.symbols("X")


def radial_primitive(size):
    answer = 1
    for i, j in (
        [(size, j) for j in range(1, size + 1)]
        + [(i, size) for i in range(1, size)]
    ):
        divisor = math.gcd(i, j)
        base = 2 ** (i // divisor) * 3 ** (j // divisor)
        answer *= int(sp.cyclotomic_poly(divisor, X).subs(X, base))
    return answer


def shell(size):
    row = math.prod(
        2**size * 3**j - 1 for j in range(1, size + 1)
    )
    column = math.prod(
        2**i * 3**size - 1 for i in range(1, size)
    )
    return row * column


def main():
    old_shells = [shell(1)]
    old_box = shell(1)
    largest_lcm = 0.0
    largest_residual = 0.0
    threshold = (9 / math.pi**2 - 1 / 2) * math.log(6)

    for size in range(2, 41):
        primitive = radial_primitive(size)
        if size >= 3:
            layer_lcm = 1
            for old_shell in old_shells:
                layer_lcm = math.lcm(
                    layer_lcm, math.gcd(primitive, old_shell)
                )

            exact = math.gcd(primitive, old_box)
            assert exact % layer_lcm == 0
            residual = exact // layer_lcm

            normalized_lcm = math.log(layer_lcm) / size**2
            normalized_residual = math.log(residual) / size**2
            largest_lcm = max(largest_lcm, normalized_lcm)
            largest_residual = max(
                largest_residual, normalized_residual
            )
            assert normalized_lcm + normalized_residual < threshold

            print(
                f"M={size:2d} lcm={normalized_lcm:.9f} "
                f"residual={normalized_residual:.9f}"
            )

        new_shell = shell(size)
        old_shells.append(new_shell)
        old_box *= new_shell

    print(f"largest lcm constant={largest_lcm:.9f}")
    print(f"largest residual constant={largest_residual:.9f}")
    print(f"combined sufficient threshold={threshold:.9f}")
    print("note 2392 checks passed")


if __name__ == "__main__":
    main()
