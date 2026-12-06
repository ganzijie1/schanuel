import math

import sympy as sp


def affine_area(origin, first, second):
    return abs(
        (first[0] - origin[0]) * (second[1] - origin[1])
        - (first[1] - origin[1]) * (second[0] - origin[0])
    )


def main():
    prime = 3089
    new_point = (71, 92)
    old_first = (22, 72)
    old_second = (49, 20)

    for i, j in (new_point, old_first, old_second):
        assert (pow(2, i, prime) * pow(3, j, prime) - 1) % prime == 0

    area = affine_area(new_point, old_first, old_second)
    subgroup_order = math.lcm(
        int(sp.n_order(2, prime)),
        int(sp.n_order(3, prime)),
    )

    assert area == 3088
    assert subgroup_order == 3088
    assert area % subgroup_order == 0
    assert area % prime != 0
    assert prime - 1 == subgroup_order

    # A second checked residual prime has nontrivial coindex.
    prime = 167
    subgroup_order = math.lcm(
        int(sp.n_order(2, prime)),
        int(sp.n_order(3, prime)),
    )
    assert subgroup_order == 83
    assert (prime - 1) // subgroup_order == 2

    print("note 2394 checks passed")


if __name__ == "__main__":
    main()
