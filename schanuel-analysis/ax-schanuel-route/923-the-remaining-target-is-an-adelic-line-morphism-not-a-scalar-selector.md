# The remaining target is an adelic line morphism, not a scalar selector

## Status

THEOREM for the Arakelov reformulation; TARGET for constructing the morphism
from the Pade/Plucker packet.

## 1. The two ideal-valued lines

Let I_L^sat be the saturated Plucker packet ideal of Note 921 and let

    Q_T = det(C^T) Fitt_1(C^T)^(-1)

be the intrinsic high Fitting quotient of Note 848. Equip Q_T with its
quotient metric and I_L^sat with the Pade/Plucker metric.

The desired global object is an adelic line morphism

    phi_(L,T): (I_L^sat)^(-1) -> Q_T.                      (1.1)

This is equivalent to a nonsplit element of Q_T tensor I_L^sat, but it does
not choose a global principal generator.

## 2. Degree inequality

For a nonzero morphism of hermitian number-field lines

    phi: L1 -> L2

which is integral at every finite place, the Arakelov degree satisfies

    deg_hat(L2) - deg_hat(L1)
       >= - sum_sigma n_sigma log ||phi||_sigma.           (2.1)

This is the product formula applied to the image of a nonzero local
generator, followed by the infimum over archimedean norms.

For the present lines, the Airy quotient calculation gives

    deg_hat(Q_T) - deg_hat(I_L^sat)
       = (1/6) T log q - O(L log L) - O(log T).             (2.2)

If phi_(L,T) has Pade-small operator norm

    sum_sigma n_sigma log ||phi_(L,T)||_sigma
       <= -S_L + O(L log L),

then a strict contradiction follows once

    (1/6) T log q + S_L > O(L log L)+O(log T).               (2.3)

The separated choice T=L(log L)^2 makes this inequality strict under the
existing Pade-scale bounds.

## 3. Why this is the same-line condition

The cofactor wedge of Note 913 supplies the complex small norm. The
Hasse/Plucker map of Note 915 and the endpoint identity of Note 920 supply
the local frames. The missing statement is that these local maps glue to
the single morphism (1.1), with finite maps factoring through the nonsplit
companion receiver of Note 840.

Choosing a scalar generator of Q_T would replace (1.1) by a principalization
and restore the lost T/6, as in Note 905. The ideal-valued morphism is the
correct weaker target.

## 4. Final construction target

Construct a bordered integral complex whose determinant-line boundary map is
phi_(L,T), with:

1. finite localization equal to the primitive companion Yoneda block;
2. complex realization equal to the cofactor Plucker wedge;
3. transition matrices of height O(L log L); and
4. no scalar Smith generator at any place.

The degree inequality would then supply the strict product-formula and
exceptional-intersection surplus. The remaining work is an adelic chain-map
construction, not another local valuation calculation.
