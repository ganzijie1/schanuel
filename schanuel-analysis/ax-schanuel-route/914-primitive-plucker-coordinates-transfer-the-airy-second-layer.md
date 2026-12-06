# Primitive Plücker coordinates transfer the Airy second layer

## Status

THEOREM for the local exterior-power statement; REDUCTION for the
cofactor/Farey use; TARGET for the global selected-line identification.

## 1. Primitive three-channel frame

Let R be an integral local ring and let B in GL_3(R) be the three-channel
Pade boundary/Airy frame. The explicit frame in Note 841 has det(B)=-1.
Therefore its vector of 2 by 2 Plucker coordinates is primitive:

    sum_(I,J, |I|=|J|=2) R det(B_(I,J)) = R.             (1.1)

Indeed, reducing modulo the maximal ideal leaves a rank-three matrix, so at
least one 2 by 2 minor is a unit. Equivalently, the complementary minors are
entries of B^(-t), and a unimodular inverse cannot have all entries in the
maximal ideal.

Thus the cofactor wedge from Note 913 is not merely generically nonzero: at
the chosen good fibre it has a primitive Plucker representative.

## 2. Airy Smith transfer

After the fixed horizontal gauge, write the local Airy return in Smith form

    F_T ~ diag(1, pi^(a_T), pi^(b_T)),
    a_T=T/3+O(1),  b_T=2T/3+O(1).                       (2.1)

Taking the second exterior power gives

    wedge^2 F_T ~ diag(pi^(a_T), pi^(b_T), pi^(a_T+b_T)), (2.2)

up to the order of the three Plucker coordinates. The boundary--first-Airy
wedge sees the a_T layer, the boundary--second-Airy wedge sees the b_T layer,
and the pure Airy wedge sees the sum a_T+b_T.

Because the input Plucker vector is primitive, this operation does not
introduce an unrecorded scalar content: every local valuation is one of the
three displayed slopes plus the fixed frame constant.

## 3. Same-line interpretation

The algebraic wedge G_ij=P_i nu_j-P_j nu_i from Note 913 is exactly a
coordinate of this exterior-power packet. The cofactor Hasse splitter of Note
775 supplies the two independent channel coordinates before applying
wedge^2 F_T. Hence the selected second Fitting quotient can be represented
by a primitive Plucker coordinate, provided the Farey/Kummer chain map
preserves the same ordered pair of channels.

This separates two issues that were previously conflated:

1. local primitivity already follows from det(B)=+-1 and (2.2);
2. global same-line compatibility still requires the chain map from the
   Farey carrier to this particular Plucker coordinate.

## 4. Column-order sign

If the ordered channel basis is changed by a permutation sigma, the Plucker
coordinate changes by

    sgn(sigma restricted to I) sgn(sigma restricted to J).

The magnitude and valuation are unchanged. Therefore the sign convention can
be fixed once by the grouped order (boundary, first Airy, second Airy), and
all later Farey blocks must use that order. No sign ambiguity can turn a
primitive minor into zero.

The exact checker tools/check_plucker_primitive_airysmith.py verifies the
model slopes and the primitive inverse-transpose criterion.

## 5. Remaining global statement

The remaining theorem is now a concrete commutative square of exterior-power
modules:

    Farey two-channel lattice  -->  wedge^2(Pade/Airy frame)
             |                            |
             v                            v
    Hermite selected line      -->  Airy second-Fitting line.

The top and right arrows are primitive by Notes 775 and 841 and the present
lemma. Proving that the lower composite is the actual selected Hermite minor
would complete the finite-place identification needed by the exceptional
intersection argument.
