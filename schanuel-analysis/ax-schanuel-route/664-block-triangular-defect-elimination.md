# Block-triangular elimination of lower boundary weights

## Abstract matrix form

Let the finite rows and columns be grouped by a defect index delta. Suppose
the matrix has the support property

    M_(delta,delta') = 0 whenever delta' < delta,

and write M_(delta,delta) for its diagonal blocks. If every diagonal block is
square and invertible, then M is invertible and

    det(M)=product_delta det(M_(delta,delta)).

This is ordinary finite block Gaussian elimination.

## Application to the boundary symbol

After the Pascal normalization of Note 663, a row of defect delta can receive
only from source weights w>=L-delta. Order source weights decreasingly and
rows by increasing delta. The resulting matrix has the support property above.

The diagonal block at the first appearance of a weight w contains the pure
frequency moments extracted in Note 662. Its determinant is the nonzero tensor
Vandermonde product, multiplied by factorial and alpha units. Therefore all
lower-weight contamination can be eliminated successively without changing
the determinant product.

The transition weight w=L-1 is the first block where the two parity strings
meet. Its block is the identity/isomorphism case of the truncated ru map in
Note 645; the endpoint w=-L is obtained by the Gorenstein transpose of Notes
646 and 648.

## Consequence

Once the diagonal moment blocks are matched to the actual centered-Stirling
rows, the finite critical jet matrix is nondegenerate. The high exponential
tails of Note 657 occur only above the chosen diagonal filtration and are
removed by the same block elimination; they cannot alter the product of
diagonal determinants.

## Status

`THEOREM`: finite block-triangular elimination and determinant factorization.

`REDUCTION`: the sharp finite unisolvence theorem reduces to verifying the
diagonal moment blocks and the single parity transition block.

`TARGET`: complete the explicit identification of the transition block with
the centered-Stirling cone/Koszul map and attach the branch-labelled
arithmetic certificate.
