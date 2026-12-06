# Edge-moment extraction for the critical jet bound

## Highest-weight edge

In the exponential basis of Note 661, take the highest boundary weight

    i=L, j=0,   w=i-j=L.

For frequency nodes a,b and total frequency degree m=r+s, consider the row

    q=m,       n=L+r-s.

The zero-amplitude-loss term in its coefficient is

    alpha^s a^r b^s/(r! s!).

Indeed, choose r factors of `a z` and s factors of `b alpha/z` in
`(a z+b alpha/z)^m/m!`. This is the tensor monomial moment for the nodes a,b.

## Triangular contamination

Other contributions to the same row have one of two forms:

1. a positive amplitude loss from `(1+t)^(i+j)`, which lowers the exponential
   degree below m;
2. a lower boundary weight `w<L`, which increases the defect
   `delta=q+L-n`.

Thus, if rows are processed first by increasing total frequency degree m and
then by increasing defect delta, both contaminations are already known when
the edge moment above is reached. Subtracting them leaves the pure moment

    alpha^s a^r b^s/(r!s!).

The factorials and alpha powers are nonzero units in characteristic zero.

## Tensor-Vandermonde diagonal

For 0<=r,s<B, the moments form the tensor matrix

    (a^r b^s)_(a,b in {0,...,B-1})

whose determinant is the product of two ordinary Vandermonde determinants,
each raised to the B-th power. The nodes are distinct, so the diagonal block
is nonzero.

For the consecutive nodes 0,1,...,B-1, the ordinary Vandermonde is

    V_B = product_(0<=a<a'<B) (a'-a)
        = product_(d=1)^(B-1) d!.

With lexicographic tensor ordering, the moment determinant is

    det(a^r b^s) = V_B^(2B),

up to the explicitly known tensor permutation sign. It is positive before
the Gorenstein reversal is applied.

After the highest edge is eliminated, repeat the same procedure for the next
boundary weights

    w=L-1,L-2,...,-L.

The Gorenstein reflection supplies the lower half from the upper half, so the
number of new jet layers is L+1 rather than 2L+1. Each layer consumes at most
B total-frequency degrees. This is the source of the bound

    T=(L+1)B.

## Remaining bookkeeping

To turn this into a complete theorem, one must write the contamination
subtraction as an explicit induction and check the parity split at the
transition block `w=L-1`. The required diagonal is always a product of:

    (i) factorial units,
    (ii) powers of alpha,
    (iii) two Vandermonde determinants,
    (iv) the Gorenstein reversal sign.

No analytic estimate is involved once this induction is written.

## Status

`REDUCTION`: identifies the actual tensor-Vandermonde diagonal and the
double-induction order for the critical jet theorem.

`TARGET`: complete the contamination formulas and prove the induction for all
boundary weights, including the transition and reflected endpoint blocks.
