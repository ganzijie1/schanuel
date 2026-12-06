# Endpoint Casimir determinant by Gorenstein transpose

## Linear-algebra lemma

Let (A:U\to V) be a square map between finite-dimensional vector spaces,
and let (J_U:U\to U^*), (J_V:V\to V^*) be perfect pairings. The transpose
map is represented, in paired bases, by

\[
A^\vee=J_U^{-1}A^tJ_V.
\]

Therefore

\[
\det(A^\vee)=
\det(J_U)^{-1}\det(A)\det(J_V).
\]

In particular, (A) is invertible if and only if (A^\vee) is invertible.

If the paired bases are obtained by reversing (N) ordered basis vectors,
the reversal matrix has sign

\[
\operatorname{sgn}(\mathrm{rev}_N)=(-1)^{N(N-1)/2}.
\]

For a tensor product of independent reversals, the total sign is the product
of the corresponding factors.

## Application to the Ferrers symbol

Let (A_D) be the translated Casimir--Ferrers matrix of Note 630 for an
interior block (D). The Hahn pairing of Note 637 is perfect and makes the
Casimir self-adjoint. The Gorenstein pairing of Notes 645--646 identifies the
top endpoint block with the transpose of the block (D_{L-2}). Hence the
top associated-graded Casimir matrix has the form

\[
A_{\mathrm{top}}
 =J_{\mathrm{row}}^{-1} A_{D_{L-2}}^t J_{\mathrm{col}},
\]

up to nonzero diagonal row/column units from the Appell normalization.

Since Note 630 proves

\[
\det A_{D_{L-2}}>0
\]

over the ordered real Casimir nodes, the top determinant is nonzero. Its sign
is the product of:

1. the positive interior Casimir determinant;
2. the signs of the row/column reversal permutations;
3. the signs of the explicit diagonal units.

For unit-normalized Hahn and Gorenstein bases, item 3 is positive and the
only sign is the displayed reversal sign. Thus column sorting does not create
an uncontrolled sign: it contributes the computable factor

\[
(-1)^{N(N-1)/2}
\]

for each reversed (N)-block.

## Consequence

The top endpoint Casimir/Ferrers symbol is nondegenerate whenever the interior
(b=L-2) symbol is nondegenerate. This closes the endpoint determinant and
sign problem at the associated-graded level. It does not assert that the
naive (P^{L+2}) centered-Stirling row is the correct lift; Note 647 proves
that it is not. The remaining comparison is the full filtered transpose,
including Appell normal ordering and vertex Koszul layer mixing.

## Status

`THEOREM`: nonvanishing and sign formula for the Gorenstein-transposed
Casimir/Ferrers endpoint symbol.

`TARGET`: realize this transposed symbol by the actual centered-Stirling
filtered chain map.
