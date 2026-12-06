# The cofactor and companion endpoint share one overlap cocycle

## Status

THEOREM for the overlap transformation; REDUCTION for global descent of the
bordered complex.

## 1. Cofactor-line transformation

On an overlap of two etale frames, write the ambient and source changes as

    Sigma' = H Sigma G,

with H and G invertible integral matrices after the fixed divisor twist.
The cofactor-row formula gives

    beta' = det(H) det(G) beta H^(-1).                      (1.1)

If the ambient boundary coordinate is transformed by
\(\lambda'=\lambda H^{-1}\), then the quotient-line transition is the single
unit

    u_(ij) = det(H_(ij)) det(G_(ij)).                      (1.2)

The Plucker packet transforms by the same determinant factor, so its
ideal-valued version is independent of the chosen frame.

## 2. Cocycle and height

On triple overlaps, determinants multiply:

    u_(ij) u_(jk) = u_(ik).                                (2.1)

Thus the quotient lines and their Plucker packet glue without choosing a
global scalar generator. The transition functions are fixed-L algebraic
functions; after the declared fixed divisor is removed, their height is
O(L log L) and they contain no Frobenius-depth T.

The exact cofactor-row transformation is checked in
tools/check_cofactor_descent_formula.py.

## 3. Companion endpoint compatibility

In the normalized framed companion, the boundary basis vector and the
upper-right Yoneda column transform by the same boundary unit u_(ij). Hence

    [ 1  1  0 ]  ->  u_(ij) [ 1  1  0 ]

after the corresponding quotient trivialization. The unit Yoneda class is
unchanged as an extension class; only its coordinate changes.

Consequently the pullback module of Note 925 has the same overlap cocycle as
the algebraic cofactor cokernel. The finite companion return block C^T is
unchanged up to the fixed left/right gauges induced by these transitions.

## 4. Global descent consequence

The local pullbacks of Note 925 therefore glue to one adelic bordered
complex, provided the fixed divisor twist is included in the coefficient
line. Its complex realization is the ideal-valued Plucker packet, and its
finite realization is the intrinsic companion quotient. The transition
height is O(L log L), independent of T.

The remaining quantitative input is only the Padé small-jet estimate on the
selected grid and the final Ax--Schanuel exceptional-intersection
dichotomy. No additional categorical same-line obstruction remains after
(1.1)--(2.1).
