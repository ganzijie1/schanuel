# The quotient Padé matrix has a conjectural polynomial sign-regular chamber

Status: THEOREM for the all-rank formal order and leading sign of every
minor; the polynomial-width all-rank chamber is closed by Note 978.

Let `P_r(x)` be the quotient remainder matrix of Note 975. The middle
Newton exterior target of Note 976 requires Schubert minors of `P_r`, not
only its full determinant.

## 1. All-rank formal all-minor law

For row and column subsets `I,J` of equal size `k`, one has

    ord_(x=0) det P_r[I,J]
      =sum_(i in I)(2r-i)+binom(k,2),                    (1.1)

and

    sign(leading coefficient)=(-1)^k.                   (1.2)

In particular no minor is the zero polynomial. The extra `binom(k,2)` is
the confluent tail cost: the first row layer has rank one, and each
successive independent layer costs one additional power of `x`.

### Proof

Put `n=2r` and write the quotient column as `q=r+j`. The infinite
translation/multiplication identity has zero `(i,q)` entry for `i<q`.
Subtracting the finite truncation therefore gives the formal tail identity

    P_(i,j)(x)
      =-sum_(ell>=0) x^(n+ell-i)/(n+ell-i)!
          L_(r+j)^(r+ell-j)(x),                          (1.3)

where `L_b^a` is the generalized Laguerre polynomial. Apply Cauchy--Binet
to a `k` by `k` minor. The summation indices form a `k`-subset
`Lambda={ell_1<...<ell_k}` and the first factor contributes
`x^(sum_(i in I)(n-i)+sum Lambda)`. The unique subset of least sum is

    Lambda_0={0,...,k-1}.                                (1.4)

At `x=0`, its two coefficient determinants are

    det(1/(n+ell-i)!)_(i in I, ell in Lambda_0),
    det(binomial(n+ell,r+j))_(ell in Lambda_0,j in J).   (1.5)

Both are strictly positive in the displayed increasing orders. The first
is a generalized falling-factorial Vandermonde after column factorials are
removed; the second is a strict Pascal minor, since every row index is
larger than every column index. The outer minus sign in (1.3) occurs once
per selected row. Equations (1.1)--(1.2) follow.

After Neville elimination, the associated pivot matrix has the explicit
entries

    C_(m,j)=-m!/((r+m-j)!(r+j)!),       0<=m,j<r.        (1.6)

After removing the row sign, this matrix is a factorial Toeplitz kernel. Its
minors are positive; equivalently they are skew-Schur specializations of
the Pólya-frequency sequence `(1/n!)`. It is the complete Neville pivot
form of the leading Cauchy--Binet calculation above.

## 2. Polynomial chamber target

The computations support the stronger statement

    (-1)^k det P_r[I,J](x)>0
    for every I,J and 0<x<=1/(2r).                      (2.1)

This has been checked exactly for every minor through `r=7`. The scale in
(2.1) is decisive: choosing the rational displacement `x=1/(2r)` costs
only `O(log r)` height, so all rank-`r` channel transitions remain
`O(r log r)=o(r^2)`. A merely existential chamber of size
`exp(-O(r^2 log r))` would be quantitatively useless.

Note 978 proves the sufficient, deliberately smaller common chamber

    0<x<1/(2048r^14).                                    (2.2)

Thus the all-rank polynomial-width target is closed. The sharper bound
(2.1) remains an optional optimization, not a proof dependency.

## 3. Relation to earlier Ferrers theorems

Note 807 proves arbitrary ordinary Hermite multiplicity shapes with
consecutive polynomial degrees. That theorem controls its sign exactly but
does not automatically imply (2.1), because `P_r` is obtained after the
full denominator-flag quotient and its Schubert columns are transformed
Padé channels. Conversely, TARGET QUOTIENT-PADE SIGN REGULARITY is stronger
than the particular middle-tail minors needed in Note 976 and would cover
all relevant Ferrers/Schubert shapes at once.

Combined with Notes 975--976, (2.1) would provide the missing complex
nondegeneracy for the normalized middle exterior Katz flag. The remaining
work after that would be the explicit Evertse--Ferretti weight inequality
and the final Ax--Schanuel exceptional-subspace identification.

The checker `tools/check_quotient_pade_sign_regular_chamber.py` verifies the
formal order/sign law through rank four and every rational minor at
`x=1/(2r)` through rank seven.
