import math

import sympy as sp


X = sp.symbols("X")


def radial_primitive(size):
    answer = 1
    for j in range(1, size + 1):
        divisor = math.gcd(size, j)
        base = 2 ** (size // divisor) * 3 ** (j // divisor)
        answer *= int(sp.cyclotomic_poly(divisor, X).subs(X, base))
    for i in range(1, size):
        divisor = math.gcd(i, size)
        base = 2 ** (i // divisor) * 3 ** (size // divisor)
        answer *= int(sp.cyclotomic_poly(divisor, X).subs(X, base))
    return answer


def main():
    old_box = 1
    cross_threshold = (9 / math.pi**2 - 1 / 2) * math.log(6)
    largest_cross = 0.0

    for size in range(2, 41):
        row = math.prod(
            2**size * 3**j - 1 for j in range(1, size + 1)
        )
        column = math.prod(
            2**i * 3**size - 1 for i in range(1, size)
        )
        shell = row * column
        primitive = radial_primitive(size)
        assert shell % primitive == 0

        # Exact mean identity for w_j=phi(gcd(M,j))/gcd(M,j).
        mean = sum(
            sp.totient(math.gcd(size, j)) / math.gcd(size, j)
            for j in range(1, size + 1)
        ) / size
        euler_product = math.prod(
            1 - 1 / prime**2 for prime in sp.factorint(size)
        )
        assert abs(float(mean) - euler_product) < 1e-12
        assert euler_product > 6 / math.pi**2

        if size >= 3:
            cross = math.gcd(old_box, primitive)
            normalized_cross = math.log(cross) / size**2
            largest_cross = max(largest_cross, normalized_cross)
            assert normalized_cross < cross_threshold
            nonprimitive = shell // primitive
            print(
                f"M={size:2d} cross={normalized_cross:.9f} "
                f"nonprimitive={math.log(nonprimitive) / size**2:.9f}"
            )

        old_box *= shell

    print(f"largest checked cross constant={largest_cross:.9f}")
    print(f"sufficient cross threshold={cross_threshold:.9f}")
    print("note 2390 checks passed")


if __name__ == "__main__":
    main()
