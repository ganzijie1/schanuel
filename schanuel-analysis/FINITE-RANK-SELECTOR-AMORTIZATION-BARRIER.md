# Finite-rank branch-selector amortization barrier

## Setup

Let the hypothetical algebraic relation have degree

```text
d=deg_V G,
```

and split the curve algebra at the chosen complex point into branches
`v_0=y,v_1,...,v_(d-1)`.  Write `h_s` for the eigenvalue on branch `s` of
the Pade selector

```text
H_n=3B_n(C_G)-A_n(C_G),
```

so that `h_0` is small because `exp(y)=3`.  For any number of curve elements
`q_1,...,q_M`, consider the most general commuting mixed determinant supplied
by this finite algebra:

```text
Phi(T_1,...,T_M)
 = det(H_n+sum_i T_i M_(q_i))
 = product_(s=0)^(d-1)
     (h_s+sum_i T_i q_i(v_s)).                 (1)
```

The values `q_i(v_0)=q_i(y)` may all be Roy-small.

## Rank-one selected-branch lemma

Every monomial summand in every coefficient of `(1)` contains exactly one
factor chosen from

```text
{h_0,q_1(y),...,q_M(y)}.                       (2)
```

It cannot contain two such factors.

Indeed, the factor indexed by the selected branch `s=0` in `(1)` is linear
and occurs exactly once.  Expanding it chooses either `h_0` or one of the
terms `T_i q_i(y)`.  All remaining factors come from conjugate branches.

Consequently, if

```text
max(|h_0|,|q_1(y)|,...,|q_M(y)|) <= exp(-L),
```

then adding more variables `T_i` gives at most one factor `exp(-L)` in each
summand.  It increases the number of coefficients and the combinatorial
prefactor, but does not turn the analytic gain into `exp(-M L)`.

This is independent of the polynomial basis used for the companion matrix.
It is a statement about the rank-one selected factor in the split algebra.

## Why standard amplifications do not amortize the selector

### Direct sums and products

Taking `k` block copies replaces `Phi` by a product of `k` determinants.
It can produce `k` selected small factors, but it also repeats the selector
polynomials and denominator clearing `k` times.  For the diagonal exponential
Pade pair, both quantities scale as

```text
analytic gain:        k n log n,
integral height cost: k n log n.
```

Thus block repetition preserves the budget-neutral ratio.

### Tensor and symmetric powers

A representation in which the selected branch occurs with multiplicity
`mu` can contain at most `mu` selected small factors in a split monomial.
The entries of that representation are polynomial expressions of degree at
least `mu` in the original selector data.  Their elementary denominator and
height bounds therefore also grow at least linearly in `mu`.  Without a new
common-denominator theorem, this is the same tensor-denominator obstruction
already isolated elsewhere in the workspace.

### Jet prolongations

Prolonging in the base variable can create several selected generalized
eigenvectors, but the determinant then contains the corresponding derivatives
of the same Pade remainder.  A confluent determinant of length `mu` multiplies
both the small-remainder contribution and its integral normalization by
`mu`, up to factorial terms.  Confluence supplies multiplicity, not free
selector accuracy.

## Consequence for the current proof route

The mixed adjugate construction in `EXPONENTIAL-BRANCH-SELECTOR.md` is a valid
nonzero arithmetic object, but a fixed-degree algebraic norm cannot amortize
one branch selector across an unbounded Roy family.  The obstruction is more
specific than a poor estimate: the selected split factor has fixed rank one.

A closing construction must therefore change at least one structural input:

1. obtain a global interpolation identity in which many Roy jets contribute
   small factors before taking the fixed-degree curve norm;
2. prove a genuinely shared-denominator theorem whose cost is sublinear in
   the selected-branch multiplicity;
3. replace finite-rank branch selection by an infinite-dimensional
   determinant with a trace-class or slope estimate that pays normalization
   only once;
4. produce a maximum-type arithmetic lower bound for a simultaneous ideal,
   avoiding multiplication of degree and height altogether.

Merely adding more `q_i`, taking powers, or applying exterior algebra to the
same degree-`d` companion representation cannot close `D1-EAAC`.

## Status

This is a no-go result for a construction class, not a proof of Schanuel's
conjecture.  It removes the apparent possibility that the selector cost can
be amortized just by placing all Roy-small curve elements in one multivariate
determinant.
