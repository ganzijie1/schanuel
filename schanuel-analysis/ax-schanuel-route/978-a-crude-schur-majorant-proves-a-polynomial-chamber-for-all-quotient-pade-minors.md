# A crude Schur majorant proves a polynomial chamber for all quotient Padé minors

Status: THEOREM in every rank. This closes the polynomial-width target of
Note 977; the exponent twelve is deliberately nonsharp.

Let `I,J` be row and column subsets of size `k` and normalize the minor from
Note 977 as

    det P_r[I,J](x)
      =(-1)^k c_(I,J) x^m Q_(I,J)(x),
    c_(I,J)>0,  Q_(I,J)(0)=1,                            (1.1)

where

    m=sum_(i in I)(2r-i)+binom(k,2).                     (1.2)

## 1. Excess expansion

Use the tail factorization (1.3) of Note 977 and expand every generalized
Laguerre polynomial. Relative to the unique leading tail subset
`{0,...,k-1}`, a term of relative degree `nu` consists of:

1. a strictly increasing tail subset whose total index excess is `d`;
2. Laguerre Taylor degrees of total size `nu-d`;
3. a distribution of those increments among at most `k<=r` rows and
   columns.

The normalized factorial determinant and Pascal determinant are confluent
bialternants. Increasing their total index by `d` replaces the leading
Vandermonde by a Schur quotient of degree `d`. All evaluation indices that
can occur in a nonzero coefficient satisfy

    0<=index<=4r^2,                                      (1.3)

because `Q_(I,J)` has degree at most `2r^2`. The elementary tableau bound

    s_lambda(1,x_2,...,x_k)
      <=(k max(1,x_2,...,x_k))^|lambda|                 (1.4)

and the fact that every nonzero integer node gap has magnitude at least one
give, for each total excess `nu`, the following deliberately coarse bounds:

    factorial-minor ratio <=(4r^3)^(2nu),
    Pascal/Laguerre-minor ratio <=(4r^3)^(2nu).          (1.5)

Taylor factorials only decrease these estimates.

The number of weak increment distributions and tail choices is at most

    (2r)^(2nu).                                          (1.6)

Combining (1.5)--(1.6), and enlarging the constant to cover `r=1`, yields

    |[x^nu]Q_(I,J)(x)| <=(1024 r^14)^nu.                (1.7)

This is the same repeated-node Schur estimate used in Note 760, now on the
one-tail Laguerre factorization rather than the two-series cusp matrix. No
sign assumption on the higher coefficients is used.

## 2. Uniform chamber

If

    |x|<1/(2048 r^14),                                   (2.1)

then the geometric majorant gives

    |Q_(I,J)(x)-1|
      <=sum_(nu>=1)(1024r^14|x|)^nu<1.                  (2.2)

Therefore every minor is nonzero in the disk (2.1). For positive real `x`
its sign is its leading sign:

    (-1)^k det P_r[I,J](x)>0.                            (2.3)

The same disk works simultaneously for every `k,I,J`.

## 3. Arithmetic cost

Choose, for example,

    x_r=1/(4096r^14).                                    (3.1)

Then

    h(x_r)=14log r+O(1).                                 (3.2)

The raw determinant-scale specialization cost is quadratic times (3.2),
not merely `O(r log r)`.  It is a rational scaling contribution and must be
cancelled place by place by the product formula, as in Note 965.  After
that exact cancellation, the transition/form-height threshold contributed
by one rank-`r` flag is `O(r log r)=o(r^2)`.  Thus this theorem preserves the
middle Newton surplus only inside the normalized adelic/parametric-height
ledger; it is not a free archimedean gain. The much sharper experimental
chamber `x<=1/(2r)` is no longer needed for the proof route.

This theorem supplies nonvanishing and the ordered sign for every
Ferrers/Schubert minor required by the middle exterior Katz--Padé
comparison. What remains is the normalized adelic weight inequality, not
another interpolation determinant.

The checker `tools/check_crude_quotient_pade_schur_chamber.py` verifies the
exact normalized coefficients, the majorant, and the chamber sign in all
minors through rank six. These finite checks support but are not used in
the Schur bound above.
