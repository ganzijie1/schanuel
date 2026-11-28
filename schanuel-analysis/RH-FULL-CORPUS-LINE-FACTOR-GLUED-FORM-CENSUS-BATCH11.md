# RH full-corpus semantic census, batch 11: line coordinates and glued factors

Date: 2026-11-26

## Scope

This batch reads three modules in `src/New/OneLift/ComparisonOperator`:

```text
LineCoordinates.lean   764
FirstFactors.lean      771
GluedForms.lean        634
```

The batch contains 2,169 physical UTF-8/LF lines.  Cumulative coverage is
`71/803` modules and `40,690/477,124` lines.  Thus `full_census=false`.
Nothing in this batch proves RH, Gate I, or Schanuel.

## 1. One coordinate vector carries norm, degree and denominator

`LineCoordinates.lean` constructs the polynomial coordinate map used by the
first factor.  `HasWeightNormSqLe` is multiplicative, so determinant factors
can be combined without discarding their Weyl weights.  The identities
`toPoly_stackedDetProdCoords` and
`weylNormSq_comp_eval_stackedDetProdCoords_le` identify the determinant
product with one Weyl coordinate vector and bound that same vector at the
selected small points.

Most importantly,
`exists_isHomogeneousOverEntries_smul_stackedDetProdCoords` supplies one
degree `d` and one integer `H <= (d^d)^3` that clears all coordinate
denominators.  The arithmetic and metric estimates therefore refer to the
same polynomial object; no post-hoc change of basis is allowed.

## 2. First factors combine finite integrality and archimedean size

`FirstFactors.lean` expands the conjugate first factor as a double class sum
of products of three definite theta kernels.  The three normalizing constants
are chosen before the class and character variables.  The main theorem
`exists_isIntegralAndSmall_leftSideSeries` gives one nonzero scalar `c`,
independent of the row choice, tame character and finite adelic point, such
that every normalized first factor is:

```text
p-integral at every prime p coprime to normQ;
of squared Weyl norm <= exp(f*m*b*logB^2) when Q is empty.
```

The proof uses the same coordinate denominator `H`, equivariance under the
rational unitary action, kernel integrality at integral points, and an exact
count of the two class sums.  This is a coupled finite/archimedean theorem,
not an arbitrary whitening argument.

The restrictions matter.  The displayed archimedean smallness conclusion is
for the untwisted case `Q=empty`; primes dividing the conductor are excluded
from the unit gauge statement.  The theorem also consumes the concrete theta
kernel, short-row, character and scale data.  It is not a generic theorem for
an integral square.

## 3. Glued forms expose the denominator cost

`GluedForms.lean` computes normalized descent of product forms across the
divided lattice.  `normalizedDescent_productForm` and
`normalizedDescent_stdClassSum_productForm` give exact congruence-group sums
of products of the two block kernels.  Hence the product endpoint from batch
10 is compatible with the adjoint/descent formalism rather than merely with
indicator functions.

The local cost is explicit.  `weylGauge_cartanProduct_le` bounds the gauge of
the Cartan product at the glued point by the product of the two input gauges
times the inverse p-adic size of `M` to `denominatorExponent`.  Thus divided
lattice gluing carries a declared denominator exponent; it cannot be treated
as a free owner relabelling.

## 4. Transfer contract for the changed-owner Roy square

The finite `Z^24` square now has a nonprimitive common path with Smith list
`(1^9,2,2,2)`, separate from the old owner loss `(1,1,2,2)`.  Batches 10 and
11 suggest the following `RoyLineFactorGluing` contract:

```text
construct one coordinate polynomial for the common path;
prove one homogeneous degree and one denominator clearing all coordinates;
realize both independent 2-primary ledgers in the divided lattice;
rewrite descent as an exact finite product-endpoint sum;
prove conductor-away integrality for one normalization scalar;
prove a same-object archimedean norm bound;
charge the declared denominatorExponent once.
```

No such coordinate polynomial, first-factor theta kernel, or uniform
normalization scalar has been constructed for Common--Roy.  The finite
identity `lambda=1` does not supply these analytic fields and does not remove
the two Smith costs.

## 5. Supplier boundary

```text
RH SAME COORDINATE NORM/DEGREE/DENOMINATOR                 CLOSED
RH FIRST-FACTOR CONDUCTOR-AWAY INTEGRALITY                 CLOSED
RH UNTWINSTED FIRST-FACTOR ARCHIMEDEAN SIZE                CLOSED
RH EXACT DESCENT OF GLUED PRODUCT FORMS                    CLOSED
RH DECLARED GLUING DENOMINATOR EXPONENT                    CLOSED
COMMONROY RoyLineFactorGluing                              OPEN
COMMONROY SAME-OBJECT POSITIVE METRIC / UNIFORM OWNER      OPEN
G1 / CRC-1 / GATE I / SCHANUEL                             OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_line_factor_glued_form_census_batch11.py
```
