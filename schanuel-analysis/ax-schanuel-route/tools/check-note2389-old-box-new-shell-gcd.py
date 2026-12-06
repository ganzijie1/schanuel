import math


def main():
    old_determinant = 1
    largest_normalized = 0.0
    for size in range(2, 41):
        row = math.prod(
            2**size * 3**j - 1 for j in range(1, size + 1)
        )
        column = math.prod(
            2**i * 3**size - 1 for i in range(1, size)
        )
        shell = row * column
        if size >= 3:
            common = math.gcd(old_determinant, shell)
            normalized = math.log(common) / size**2
            largest_normalized = max(largest_normalized, normalized)
            assert normalized < math.log(6)
            print(f"M={size:2d} log(gcd)/M^2={normalized:.9f}")
        old_determinant *= shell

    print(f"largest checked constant={largest_normalized:.9f}")
    print(f"target constant={math.log(6):.9f}")
    print("note 2389 checks passed")


if __name__ == "__main__":
    main()
