# Associated-graded symbol of the centered-Stirling matrix

## Exact entry formula

Fix rectangle degree L, frequency bound B=2L+1, and a nonzero center alpha.
The centered row labelled by (q,n) and the source column labelled by
(i,j,u,v) has contributions indexed by powers p,r with

    p >= u,  r >= v,  s = q-p-r >= 0,
    n = i-j+p-r.

Its coefficient is

    binom(i+j,s)
    u! S(p,u)/p!
    v! S(r,v)/r!
    alpha^(j+r),

where S is the Stirling number of the second kind.

## Theorem: leading Stirling symbol

Filter by the total Stirling excess

    epsilon = (p-u) + (r-v).

The Stirling matrices are unitriangular because

    S(u,u)=1,  S(p,u)=0 for p<u.

Therefore the epsilon=0 associated-graded entry is

    gr M_(q,n),(i,j,u,v)
      = binom(i+j, q-u-v) alpha^(j+v)

when

    0 <= q-u-v <= i+j,
    n = i-j+u-v,

and is zero otherwise.

### Proof

The smallest possible p and r are p=u and r=v. At this pair the two
Stirling factors are one, the exponent condition becomes
n=i-j+u-v, and s=q-u-v. Every other contribution has strictly larger
epsilon. Taking the epsilon=0 associated-graded part gives the displayed
formula. \(\square\)

## Factorization

Write

    w = i-j,       delta = u-v,
    d = i+j,       m = u+v.

Then the leading symbol is supported on

    n = w+delta,   q = m+s,   0 <= s <= d,

and its scalar entry is

    alpha^(j+v) binom(d,s).

Thus the symbol factors into:

1. a weight-conservation map (n=w+delta);
2. the boundary binomial map (s\mapsto\binom{d}{s});
3. the frequency translation unit (alpha^{j+v}).

The first factor is the total-weight condition of the finite sl2 model in
Note 650. The second is the coefficient map of `(1+t)^d`, hence the
associated-graded cone multiplication. The third is a nonzero diagonal unit
and does not affect rank or determinant sign after normalization.

## Consequences

1. The Appell/Stirling normalization is a filtered unitriangular change of
   rows. It cannot change the associated-graded rank.
2. The Casimir/Hahn transform acts on the weight-conservation factor, while
   the cone/Koszul differential acts on the binomial factor.
3. The remaining amplitude corrections are strictly positive filtration
   excess and therefore belong to the finite triangular lift, not to the
   leading determinant.

This proves the first half of the symbol-comparison target: the actual
centered-Stirling complex has the same leading weight/binomial symbol as the
quadratic-cone model. What remains is to identify the binomial factor with the
`ru` map after the cone quotient and to carry the finite excess corrections
through the Hahn/Gorenstein transpose.

## Status

`THEOREM`: explicit associated-graded centered-Stirling entry and factorization.

`REDUCTION`: reduces the global comparison to the binomial cone quotient plus
finite triangular excess corrections.

`TARGET`: prove strictness and identify the excess correction with the
normal-ordered Hahn operator.
