# An ideal-valued Plücker packet removes the fixed-divisor choice

## Status

THEOREM for the ideal-valued saturation construction; REDUCTION for its use
in the intrinsic Fitting line.

## 1. The packet ideal

Let \(G_{k,\ell}\), \(k\ne\ell\), be the six algebraic Plücker determinants of
Note 842. Define the packet ideal

    I_L = ( G_(k,ell) : k != ell )

on the cofactor-etale chart. The packet is nonzero by the primitive
three-channel frame, but no single generator is required to be nonzero at
every finite place.

Let c_L be the vertical content: the largest product of fixed vertical prime
ideals dividing every coefficient of every G_(k,ell). Define the saturated
packet

    I_L^sat = c_L^(-1) I_L.

This removes only common vertical content. Horizontal zero divisors remain in
I_L^sat and are precisely the divisors that can feed the exceptional
intersection argument.

## 2. Cost of saturation

All six generators have degree O(L) and coefficient height O(L log L).
Therefore the logarithmic norm of c_L is at most O(L log L). This cost is
independent of the Frobenius depth T and is absorbed by the separated scale
T=L(log L)^2.

The construction is ideal-valued: it never chooses a scalar generator of
I_L^sat and therefore does not reinsert a product-formula-balanced
principalization of the Airy quotient.

## 3. Compatibility with the Fitting receiver

Tensor the saturated packet ideal with the intrinsic Airy quotient ideal

    Q_T = det(C^T) Fitt_1(C^T)^(-1).

The resulting ideal-valued section has:

1. finite order b_T+O(L log L) on the second Airy/Fitting layer;
2. archimedean quotient metric (T/2) log q+O(log T);
3. no scalar Smith selector; and
4. only O(L log L) fixed vertical/content cost.

At the local good fibre, the primitive Plücker coordinates of Note 914
identify the selected quotient with the second Fitting line. The remaining
global map must identify this ideal-valued tensor with the selected Hermite
minor, but no place-dependent generator choice is needed.

## 4. Exceptional-intersection interpretation

If every saturated packet generator vanished to the required order at the
selected algebraic grid point, the ideal I_L^sat would define a positive
contact component in the exponential graph. The Ax--Schanuel inequality then
forces that component into the forbidden defect-one circuit closure.

If some generator does not vanish, the product-formula argument applies to
that nonzero algebraic specialization. Thus the ideal-valued packet supports
the standard dichotomy without selecting a globally preferred Plücker
coordinate.

The finite exact checker
tools/check_plucker_vertical_content.py verifies nonzero packet content and
the saturation bookkeeping for small Pade levels.
