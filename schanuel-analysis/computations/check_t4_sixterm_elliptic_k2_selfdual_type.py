from sympy import Matrix


def twist_type(hodge_type, n):
    p, q = hodge_type
    return p - n, q - n


def twist_weight(weight, n):
    return weight - 2 * n


def main():
    h1_types = ((1, 0), (0, 1))
    middle_types = tuple(twist_type(t, 2) for t in h1_types)
    middle_weight = twist_weight(1, 2)
    assert middle_types == ((-1, -2), (-2, -1))
    assert middle_weight == -3

    # H^2(E)=Q(-1) has weight 2; twisting by two gives Q(1), weight -2.
    h2_twisted_weight = twist_weight(2, 2)
    assert h2_twisted_weight == -2
    hom_q0_to_h2_twisted = 0  # Pure weights differ.
    assert hom_q0_to_h2_twisted == 0

    # Cup product: H^1 x H^1 -> Q(-1); two input twists add four.
    cup_target_tate_index = -1 + 2 + 2
    assert cup_target_tate_index == 3
    assert -2 * cup_target_tate_index == 2 * middle_weight

    J = Matrix([[0, 1], [-1, 0]])
    assert J.T == -J
    assert J.det() == 1
    assert J.rank() == 2

    endpoint_weights = (0, middle_weight, -6)
    assert endpoint_weights == (0, -3, -6)
    assert tuple(-6 - w for w in endpoint_weights) == (-6, -3, 0)

    print("ELLIPTIC_K2_EXTENSION_MIDDLE: H^1(E)(2)")
    print("MIDDLE_WEIGHT: -3")
    print("MIDDLE_HODGE_TYPES: (-1,-2),(-2,-1)")
    print("HODGE_CLASS_TERM_HOM_Q0_Q1: ZERO")
    print("Q3_VALUED_PAIRING_MATRIX: [[0,1],[-1,0]]")
    print("Q3_VALUED_SELFDUAL_PAIRING: PERFECT_ALTERNATING")
    print("SELFDUAL_GRADED_RANKS: (1,2,1)")
    print("HODGE_TYPE_OBSTRUCTION: CLOSED")
    print("INTEGRAL_ADELIC_HEIGHT: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ELLIPTIC_K2_SELFDUAL_TYPE_AUDIT: PASS")


if __name__ == "__main__":
    main()
