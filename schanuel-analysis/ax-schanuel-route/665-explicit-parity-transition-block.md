# Explicit determinant of the parity transition block

## The truncated multiplication map

At the transition weight, use the map from Note 645

    mu_(L-1): V_(L-1) -> (A_L)_(L+1),   f |-> ru f,

where

    A_L=K[r,u]/(r^(L+1),u^(L+1)).

Order the source basis as

    r^i u^(L-1-i),    i=0,...,L-1,

and the target basis as

    r^j u^(L+1-j),    j=1,...,L.

## Theorem

In these bases, mu_(L-1) is the identity matrix. Consequently

    det(mu_(L-1))=1.

### Proof

Multiplication gives

    ru * r^i u^(L-1-i) = r^(i+1)u^(L-i),

which is exactly the target basis vector with j=i+1. Every source and target
monomial occurs once, so the matrix is the identity. \(\square\)

If the target basis is ordered in reverse, the determinant is the reversal
sign

    (-1)^(L(L-1)/2).

No Casimir eigenvalue can vanish in this block: it is an isomorphism before
any eigenvalue evaluation. The frequency tensor-Vandermonde factor simply
multiplies this determinant by its already computed nonzero determinant.

## Consequence for the centered-Stirling comparison

The parity transition in Note 664 has no independent rank defect. After the
Pascal normalization and frequency moment transform, its cone symbol is this
identity block. The only remaining issue is to verify that the transported
centered-Stirling rows use the same ordered bases; any different order is
accounted for by the explicit reversal sign above.

## Status

`THEOREM`: explicit transition-block determinant and sign.

`REDUCTION`: the finite unisolvence determinant now reduces to the tensor
Vandermonde blocks and the reflected endpoint, with no unknown transition
minor.
