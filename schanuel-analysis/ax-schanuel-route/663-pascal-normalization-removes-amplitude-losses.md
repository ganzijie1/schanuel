# Pascal normalization removes the amplitude-loss terms

## The finite amplitude matrix

For boundary degree d, the amplitude factor is

    (1+t)^d = sum_(s=0)^d binom(d,s) t^s.

For a fixed upper bound D, form the matrix

    P_D = (binom(d,s))_(0<=s,d<=D),

with rows and columns ordered increasingly.

## Theorem

The matrix P_D is upper triangular with diagonal entries one. Hence

    det(P_D)=1.

Its inverse is the signed binomial matrix

    (P_D^(-1))_(s,d)=(-1)^(d-s) binom(d,s),

for s<=d.

### Proof

The binomial coefficient vanishes for s>d and equals one for s=d, so P_D
is unitriangular. The binomial inversion identity gives the stated inverse.
\(\square\)

## Application to the centered-Stirling blocks

In the exponential basis of Note 661, a fixed frequency pair (a,b) gives

    z^(i-j) (1+t)^(i+j) exp((a z+b alpha/z)t).

Within each fixed boundary-weight block, the possible values d=i+j are
ordered and the amplitude coefficients are exactly the columns of P_D. Apply
P_D^(-1) to the corresponding row coefficient functionals. This removes all
positive amplitude-loss terms and leaves the pure exponential moments

    z^(i-j) exp((a z+b alpha/z)t).

The transformation is unitriangular, so it preserves the determinant and its
sign. It also commutes with the tensor Vandermonde transformation in the
frequency nodes because the two act on different indices.

## Consequence for the defect induction

After Pascal normalization, the contamination in Note 662 has only one
source: lower boundary weights entering the same defect row. The amplitude
part no longer contributes a separate correction. The remaining induction is
therefore a pure weight/defect triangularization followed by the tensor
Vandermonde determinant.

## Status

`THEOREM`: exact Pascal unitriangular normalization and inverse.

`REDUCTION`: all amplitude-loss terms can be removed without changing the
Casimir/Ferrers determinant or its sign.

`TARGET`: prove the remaining lower-weight defect elimination and its
compatibility with the reflected endpoint block.
