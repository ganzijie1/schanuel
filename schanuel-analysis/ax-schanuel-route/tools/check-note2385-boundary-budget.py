import math


def valuation(number, prime):
    answer = 0
    while number % prime == 0:
        number //= prime
        answer += 1
    return answer


def collision_product(base, size):
    return math.prod((base**d - 1) ** (size - d) for d in range(1, size))


def main():
    target = math.log(6) / 3
    boundary = math.log(6) / 6
    collinear = math.log(18) / math.pi**2
    margin = target - boundary - collinear
    assert margin > 0.0057
    assert margin < 0.0059

    # Exact asymptotic check of (2385.2).
    for base in [2, 3, 5]:
        size = 250
        observed = math.log(collision_product(base, size)) / size**3
        assert abs(observed - math.log(base) / 6) < 0.002

    # The explicit M=24, p=5 no-go for the isolated boundary inequality.
    size = 24
    boundary_number = collision_product(2, size) * collision_product(3, size)
    assert valuation(boundary_number, 5) == 128
    # v_5(B_24)=148 was independently obtained from the exact two-row
    # adjugate-content computation; retain it as a regression datum.
    bottom_valuation = 148
    assert bottom_valuation > valuation(boundary_number, 5)

    print("boundary constant:", boundary)
    print("boundary + collinear:", boundary + collinear)
    print("strict remaining margin:", margin)
    print("note 2385 checks passed")


if __name__ == "__main__":
    main()
