# OpenAI catalog and separated-weight audit for the Kummer tensor gap

## 1. Target

Put

```text
x = log 2,   y = log 3.
```

The present hard test is to exclude a nonzero polynomial relation
`P(x,y)=0`.  The first unresolved numerical consequence is already

```text
xy not in Q.
```

The motivic computation is not the missing part: the Kummer motives of `2`
and `3` have the expected independent weight-one extension coordinates.  The
missing implication is from that formal/motivic independence to injectivity of
the numerical period map on their tensor algebra.

## 2. Audit of the OpenAI mathematics catalog

The official catalog dated 26 October 2026 contains 373 result families in
721 manuscripts.  A search of the catalog for period, motive, Hodge,
transcendence, logarithm, and algebraic-cycle results leaves four potentially
relevant families.

### 2.1 Deligne--Drinfeld

The paper proves that the rational Grothendieck--Teichmuller Lie algebra is
free on one generator in each odd weight `3,5,7,...`.  Its proof is a theorem
about the formal Lie algebra cut out by the pentagon and symmetry equations.
It uses Brown's faithful motivic action as an input, but it contains no
injectivity theorem for the complex numerical period map.

There are two independent mismatches with the Kummer target:

1. `log 2` and `log 3` are weight-one extension periods over `Z[1/6]`, whereas
   the displayed Deligne--Drinfeld generators begin in weight three;
2. freeness of a motivic or associator Lie algebra controls formal relations,
   not the kernel of evaluation of motivic periods in `C`.

Thus this theorem may refine the motivic coaction but does not prove that a
hypothetical numerical ideal `I={P:P(x,y)=0}` is stable under that coaction.

### 2.2 Rational Hodge conjecture for CM abelian varieties and Milne

These results concern pure cohomology of CM abelian varieties, Hodge classes,
and their realization by algebraic cycles.  The Kummer motive

```text
[Z -> G_m],   1 |-> 2  (or 3)
```

is a mixed toric 1-motive with nontrivial extension data and no abelian part.
Even a complete description of pure Hodge classes does not imply that its
extension period, or a tensor product of extension periods, has no accidental
complex-number relation.  The missing assertion is a period-genericity
statement, strictly stronger than algebraicity of Hodge classes.

### 2.3 Abelian Zilber--Pink

The catalog theorem controls atypical algebraic intersections inside abelian
varieties.  The point `(2,3)` is algebraic in `G_m^2`, but `(x,y)` is a choice
of transcendental uniformizing coordinates.  A polynomial equation
`P(x,y)=0` is not an algebraic atypical-intersection statement about `(2,3)`.
Passing from the coordinates to the algebraic point loses precisely the
logarithmic information at issue.  An Ax--Schanuel or period-genericity bridge
would still be required.

### 2.4 Catalog conclusion

None of the cataloged results states either the classical numerical period
conjecture for mixed Kummer motives or the exponential numerical period
conjecture.  In particular, the word "full" in a categorical full-embedding
theorem or in the title of another conjecture cannot be used as numerical
period injectivity.

## 3. The 2026 separated-weight log-ratio theorem

Jha proves

```text
mu(log 3 / log 2) <= 3
```

using two-base weighted interpolation and determinants.  The decisive input
is a sequence of rational slopes `r_i=p_i/q_i` for which

```text
delta_i = q_i*y - p_i*x
```

is small.  Translating rows to common Taylor functions turns the small
`delta_i` into the analytic upper bound, while evaluation at algebraic centers
gives a rational determinant and hence an arithmetic lower bound.

This does not combine with the hypothesis `xy=c in Q` to give a contradiction:

* `xy=c` supplies one exact quadratic identity, not small linear forms with
  unbounded arithmetic denominators;
* the theorem's conclusion about rational approximation to `y/x` is compatible
  with `xy=c` (abstractly, numbers `u` and `c/u` may both have ordinary
  irrationality exponent two);
* therefore the exponent bound does not detect the product.

## 4. Exact double-grid encoding and its obstruction

Assume temporarily that `c=xy` is rational.  For all nonnegative integers
`j,k`, one then has the exact algebraic grid

```text
(Y,Z,C) = (2^j, 3^k, c*j*k).
```

This is the cleanest way to feed the quadratic relation into an interpolation
determinant.  Near the grid point write

```text
Y = 2^j(1+t),   Z = 3^k(1+s).
```

The logarithmic product expands as

```text
log(Y)log(Z) - c*j*k
 = j*x*log(1+s) + k*y*log(1+t)
   + log(1+t)log(1+s).
```

The constant term is rational and disappears, but the two first-order terms
have coefficients `j*x` and `k*y`.  They are neither algebraic coefficients
available to the arithmetic determinant nor small errors available to the
analytic estimate.  This is the exact place where the one-slope
separated-weight proof stops.

There is nevertheless an exact first-order cancellation.  Define

```text
C_jk(t,s) = log(2^j(1+t))*log(3^k(1+s)).
```

Then direct expansion gives the three-grid-point identity

```text
3*C_11(t,s) - C_21(t,s) - C_12(t,s) + c
    = log(1+t)*log(1+s).                         (4.1)
```

Indeed, the coefficients of `x*log(1+s)` and `y*log(1+t)` are respectively
`3-2-1=0` and `3-1-2=0`, while the coefficient of the mixed term is
`3-1-1=1`; the remaining constant is `3c-2c-2c=-c`.  Thus a rational affine
row stencil really can cancel both nonalgebraic first-order directions without
killing the desired mixed logarithm.

Identity (4.1) only treats the single coordinate `C`.  An interpolation
determinant contains columns such as

```text
Y^a Z^b C^n.
```

At the three centers their Taylor expansions carry the extra factors
`2^(aj)3^(bk)`, and for `n>=2` they contain higher powers of the unknown
coefficients `jx` and `ky`.  Consequently the same fixed three-row stencil
does not cancel the unwanted terms column by column.  A higher-order stencil
could annihilate polynomial moments in `j,k`, but the exponential center
factors depend on the selected column.  No existing interpolation lemma shows
that a uniform row operation simultaneously

1. preserves a nonzero rational determinant with a controlled denominator,
2. cancels all occurrences of the `j*x` and `k*y` Taylor directions across
   every selected monomial column, and
3. leaves the mixed term `log(1+t)log(1+s)` with enough vanishing to beat the
   arithmetic lower bound.

This three-part statement is the next minimal constructive proof obligation.
It is narrower than the full period conjecture: a successful double-grid
elimination lemma would already prove `log 2 * log 3` irrational and would
provide a genuine quadratic analogue of the separated-weight method.

## 5. Status

The OpenAI catalog strengthens several formal, pure, and geometric components
around motives, but none supplies the missing numerical Kummer tensor
injectivity.  The new usable reduction is the double-grid formulation above;
equation (4.1) solves the cancellation for one coordinate.  The unresolved
step is its arithmetic-preserving, nonvanishing extension to the full
weighted interpolation determinant.

## Sources

* OpenAI, *Research Catalog*, `overview.tex`, 26 October 2026.
* OpenAI, *The Deligne--Drinfeld conjecture*, 23 September 2026.
* OpenAI, *The rational Hodge conjecture for CM abelian varieties*,
  6 October 2026.
* OpenAI, *Milne's rationality conjecture for abelian varieties*,
  7 October 2026.
* Rohit Kumar Jha, *Rational approximation to log_2 3*, 9 October 2026.
* Javier Fresan and Peter Jossen, *Exponential motives*, especially
  Theorem 5.1.1 and Conjectures 8.2.6 and 8.2.8.
