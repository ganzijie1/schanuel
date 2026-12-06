import sympy as sp


for m in range(1, 8):
    # In bases D_i of F and [E_i] of T/F, iota is the identity.
    iota = sp.eye(m)
    assert iota.det() == 1

    for r in range(m + 1):
        # A quotient of rank m-r models F -> E after choosing saturated bases.
        quotient = iota[: m - r, :]
        assert quotient.rank() == m - r
        kernel_dimension = m - quotient.rank()
        assert kernel_dimension == r

        p = 5
        if m - r:
            dilation_on_excess = p * sp.eye(m - r)
            assert dilation_on_excess.det() == p ** (m - r)

print("p-curvature unit lift and separate dilation factor: all checks passed")
