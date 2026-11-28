"""Exact typed checks for the weight-three higher-height audit."""

import sympy as sp


def main() -> None:
    # Multiplicity of Q(i), i=0,1,2,3, in Q(0)+Q(1)^2+Q(3).
    dims = (1, 2, 0, 1)
    dual_twist_3_dims = tuple(reversed(dims))
    assert dual_twist_3_dims == (1, 0, 2, 1)
    assert dims != dual_twist_3_dims

    a, b = sp.symbols("a b", nonzero=True)
    q = sp.Matrix(
        [
            [0, 0, 0, a],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [b, 0, 0, 0],
        ]
    )
    assert q.rank() == 2

    # The label map lands in the two Q(1) coordinates.
    c = sp.Matrix(
        [
            [0, 0],
            [1, 0],
            [0, 1],
            [0, 0],
        ]
    )
    pullback = c.T * q * c
    assert pullback == sp.zeros(2)
    assert pullback.rank() == 0
    assert pullback.eigenvals() == {0: 2}

    # A Q(3)-valued perfect pairing requires d_i=d_(3-i).
    deficits = tuple(max(dims[3 - i] - dims[i], 0) for i in range(4))
    assert deficits == (0, 0, 2, 0)
    completed_dims = tuple(dims[i] + deficits[i] for i in range(4))
    assert completed_dims == (1, 2, 2, 1)
    assert completed_dims == tuple(reversed(completed_dims))

    # The degree-two free Lie piece on two labels has Witt dimension one,
    # insufficient to provide the two missing dual directions.
    free_lie_degree_two_dim = (2**2 - 2) // 2
    assert free_lie_degree_two_dim == 1
    assert free_lie_degree_two_dim < deficits[2]

    # Good-prime full-word multiplicities through depth three.
    word_multiplicities = tuple(2**weight for weight in range(4))
    assert word_multiplicities == (1, 2, 4, 8)

    print("T4_WEIGHT3_HIGHER_CYCLE_BIEXTENSION_TYPED: PASS")
    print("DIRECT_LABEL_PAIRING_RANK: 0")
    print("DIRECT_LABEL_LAMBDA_MIN: 0")
    print("MINIMAL_SELF_DUAL_COMPLETION: (1,2,2,1)")
    print("MISSING_Q2_DIRECTIONS: 2")
    print("RANK_TWO_ARITHMETIC_POLARIZATION: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
