# Optimal fixed-logarithm measures do not uniformize in the base

## Status

- `THEOREM` records Gregory V. Chudnovsky's November 2026 optimal
  irrationality measure for linear forms in logarithms of positive rational
  numbers.
- `AUDIT` extracts the determinant mechanism that improves generic Baker
  exponents.
- `BARRIER` shows why the result does not supply the curve-sensitive moving-
  base estimate isolated as Target 296.1.

## 1. The new fixed-base theorem

Let `b_1,...,b_n` be multiplicatively independent positive rational
numbers.  Chudnovsky proves that, for every `epsilon>0`, there is an
ineffective constant `C(b,epsilon)>0` such that

```text
|h_0+sum_i h_i log b_i|
  >= C(b,epsilon) max(1,|h_0|,...,|h_n|)^(-n-epsilon)
```

for all nonzero integer coefficient vectors.  The exponent `n` is optimal
by Minkowski.  The proof is stated together with a Lean formalization of its
main chain and builds on the separated-weight determinant method of the
OpenAI `pi` irrationality-exponent preprint.

This is a major improvement in the coefficient-height aspect of Baker's
theory, but its constant is allowed to depend arbitrarily on the fixed tuple
`b`.

## 2. Why the determinant closes

The induction assumes a supply of rational approximation pairs

```text
(r_i,varrho_i),   r_i in Q^k, varrho_i in Q,
```

with unbounded common denominators `q_i`, selected in general position.
After correcting the approximate forms, all exact forms take prescribed
values at one fixed logarithm vector `L`.

The interpolation centers are

```text
(beta^J ; J varrho),    0 <= J < K,
```

the integer multiples of one fixed rational point of
`G_m^(k+1) x G_a^m`.  Three facts are decisive.

1. Rational slopes are cleared by the integers `q_i`.
2. The fixed rational torus point has a fixed denominator, so its arithmetic
   cost is a constant times `K/omega`; the dimension choice makes
   `K/omega -> 0` exponentially.
3. Many approximation pairs in general position give enough distinct
   additive directions for the low-index collision/high-index grade
   dichotomy.  The curve inequality proves surjectivity, including all
   numbers of torus coordinates.

The analytic collision exponent is then balanced against approximation
quality `q_i^(-nu)`, and the contradiction works exactly for
`nu>n+1` in the affine formulation, yielding exponent `n+epsilon` after the
endpoint reduction.

## 3. The apparent duality with WAMS_3

In Note 296 the data are

```text
fixed algebraic direction a=(a_1,a_2,a_3),
moving algebraic bases x(r) on one fixed curve C,
log x(r) -> alpha a,
h(x(r)) -> infinity.
```

This looks formally dual to the new theorem:

```text
new theorem: fixed bases, moving rational coefficients;
our target:  moving bases, fixed algebraic coefficients.
```

The determinant is not symmetric under this exchange.

## 4. Three exact failures of transfer

### 4.1 No fixed arithmetic orbit

For each one of our algebraic approximants, powers `x(r)^J` do form one
torus orbit.  But the orbit changes with `r`, and its denominator/height cost
is

```text
J h(x(r)) asymp J log H.
```

The constant in the fixed-base theorem is not uniform as `h(x(r))` grows.
The term which is negligible for one fixed rational `beta` is precisely the
moving-base height term that produces the `3/2` exponent in Note 296.

### 4.2 The slope is algebraic, not a supply of rational slopes

Our two exact forms are determined by the single `Qbar`-line `Qbar a`.
There is no family of rational slope vectors in general position.  Expanding
the coefficients in a rational basis of their number field does not help:
smallness at the selected complex embedding does not imply smallness of the
coefficient-conjugate forms.  Taking all conjugates is exactly the unavailable
orbit-stability step isolated in Notes 282--283 and 288.

### 4.3 Moving curve points do not replace good pairs

Selecting many points `x(r_j)` on `C` supplies many bases, not many
coefficient approximations to one fixed logarithm vector.  Placing all of
them in one determinant replaces the fixed denominator term by

```text
sum_j J_j h(x(r_j)),
```

and the collision saving is offset by the same confluent/factorial content
computed in Notes 267--271.  The new curve inequality settles geometric
surjectivity for the fixed-orbit matrix; it does not remove this arithmetic
normalization cost for moving centers.

## 5. The useful extracted target

The paper nevertheless sharpens Target 296.1.  A sufficient moving-base
analogue would be:

```text
TARGET 297.1 (uniform fixed-curve determinant)

For algebraic points beta on one fixed finite-stabilizer curve
C subset G_m^3, prove the separated-weight determinant estimate uniformly
with arithmetic base cost o(MH), rather than proportional to h(beta) MH.
```

Equivalently, one needs a cancellation tied to the global equation of `C`
that is absent for arbitrary moving torus points.  Pure interpolation rank is
now available; the unresolved part is an arithmetic determinant-line
statement.  This is the same division between geometry and arithmetic found
independently in Notes 254--271.

## 6. Consequence for the main proof

The optimal fixed-logarithm theorem does not prove WAMS_3, but it rules out
one possible diagnosis: the problem is not a lack of high-dimensional curve
interpolation.  Its all-arity curve inequality provides that geometry.  The
remaining obstruction is uniformity in the moving algebraic base, or,
equivalently, a way to turn the fixed algebraic direction into a rational
general-position supply without assuming Schanuel.

## Source

- Gregory V. Chudnovsky, *Linear forms in logarithms of rational numbers: an
  ineffective measure with the best possible exponent*, arXiv:2611.30820
  (23 November 2026), especially Theorems 1.1, 1.3, 1.4 and Sections 6--8.

