import math


def agm(left, right):
    while abs(left - right) > 1e-16 * abs(left):
        left, right = (left + right) / 2, math.sqrt(left * right)
    return left


def elliptic_k(parameter):
    return math.pi / (2 * agm(1, math.sqrt(1 - parameter)))


def main():
    a_minus = 3 - math.sqrt(8)
    b_plus = 2 + math.sqrt(3)
    x = a_minus * b_plus
    obstacle = -(x * x / (x - 1))
    length = obstacle + 4
    parameter = obstacle / length

    univalent_radius = 16 * obstacle / length
    cover_radius = (
        length
        * 8
        * parameter
        * (1 - parameter)
        * elliptic_k(parameter)
        * elliptic_k(1 - parameter)
        / math.pi
    )

    odd_rate = 1032659 / 242760
    target_rate = odd_rate + math.log(4)

    print("negative obstacle:", obstacle)
    print("cross-ratio parameter:", parameter)
    print("univalent radius:", univalent_radius)
    print("universal-cover radius upper bound:", cover_radius)
    print("log cover radius:", math.log(cover_radius))
    print("published optimized denominator rate:", odd_rate)
    print("target rate after exact parity cost:", target_rate)

    if not math.log(cover_radius) < odd_rate < target_rate:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
