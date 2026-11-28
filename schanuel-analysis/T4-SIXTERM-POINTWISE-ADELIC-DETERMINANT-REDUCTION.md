# T4 six-term pointwise adelic determinant reduction

Date: 2026-11-27

## 0. Verdict

A curvature theorem on the full `(A,b)` coefficient surface is stronger
than what the final determinant product formula needs.  The Roy construction
is evaluated at the fixed rational coefficient point `(A,b)=(8,3)`.  At that
point it is enough **provided that one first constructs** one rational
determinant line, one and the same nonzero rational section, and compatible
local norms, and then identifies the analytic Wronskian with the complex norm
of that section.  A complex norm and unrelated finite lattices do not by
themselves constitute this pointwise adelic object.

For the top symmetric eta owner this pointwise line is already explicit:

```text
Lambda_h=det(TSym^h H^1(E)(2))
        =Z(3h(h+1)/2).                                (0.1)
```

Its complex norm is the determinant of the positive Hodge Gram computed in
`T4-SIXTERM-TSYM-HODGE-DETERMINANT-CONSUMER-AUDIT.md`.  Its integral
realizations are the standard Tate lattices, and the eta derivative sends
the primitive source determinant to

```text
168^(h(h+1)/2) Lambda_h.                              (0.2)
```

Kato's `h_(0,3)` supplies the correctly typed local height formalism for the
mixed extension.  The `I_21` term is a fixed scalar depending on `(n,w)=(21,7)`
and has zero coefficient Hessian.  That zero Hessian is not an obstruction to
a pointwise determinant norm: a norm on the fixed pure top line is already
supplied by its Hodge metric.  The rank-two tangent image is useful for showing
that the top map is nonsingular, but its positivity is not a substitute for
the missing same-section adelic comparison.

Thus the missing theorem can be reduced from a global Kato--Lear curvature
identity to the following pointwise comparison:

```text
PointwiseEtaTSymAdelicComparison(N,p):
  the Roy/Rees top exterior is a rational section s_N of Lambda_h;
  its complex norm is the same Wronskian/Hodge norm;
  its finite norms use the same Tate/TSym lattices;
  mixed-filtration and I21 comparison indices are explicit;
  the sum of all comparison charges is o(N^(27/20)).
```

No current result proves the first two fields.  In particular, the fact that
both sides have rank `h+1` and the same scalar weight is not a based
comparison.  The reduction only removes the unnecessary demand for a
two-parameter curvature theorem from the minimal proof contract.

```text
FULL_COEFFICIENT_SURFACE_CURVATURE_REQUIRED_FOR_FIXED_SECTION: FALSE
POINTWISE_ADELIC_NORM_SUFFICIENT_GIVEN_SAME_SECTION: TRUE
SAME_RATIONAL_SECTION_AND_ALL_LOCAL_NORMS:          OPEN
PURE_TOP_POINTWISE_LINE:                           EXPLICIT TATE
COMPLEX_TOP_GRAM:                                  POSITIVE RANK h+1
I21_COEFFICIENT_HESSIAN:                           ZERO BUT IRRELEVANT HERE
ROY_SECTION_TO_TATE_LINE_COMPARISON:               OPEN
FINITE_MIXED_EXTENSION_NORMALIZATION:              OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Why pointwise norms suffice

Let `Lambda_Q` be a rational line, `s` a nonzero rational section, and
`||.||_v` local norms on that same line satisfying the usual adelic finiteness
condition.  A
product-formula or Arakelov-degree argument uses only

```text
sum_v -log ||s||_v.                                  (1.1)
```

It does not require the norms to be restrictions of a positively curved line
bundle on a surrounding parameter variety.  Curvature is one way to produce
uniform norm inequalities as the point moves; it is not part of (1.1).
However, (1.1) cannot be assembled by choosing the complex norm after seeing
the small value, nor by using finite norms on a merely isomorphic line.  The
rational identifications and the section must precede every local estimate.

Here the coefficient point does not move with the Roy cutoff `N`.  Only the
symmetric degree `h=h(N)` changes.  The determinant formula

```text
det G_TSym=I_h(det G)^(h(h+1)/2)
```

therefore gives the required uniform `N`-dependence directly.  Since
`log I_h=O(h^2)` and the base Gram is fixed, its logarithmic cost is
`O(h^2)=N^(6/5+o(1))`.

## 2. Role of Kato's height

Kato's height remains relevant for normalizing the mixed extension and its
singular local terms.  It is not needed to manufacture the positive
rank-two quadratic form: the Hodge metric on the infinitesimal regulator
already gives that form at `(8,3)`.

For the standard `I_21` monodromy model,

```text
N(e_0)=7b,  N(b)=21a,  N^2(e_0)=147a,
```

and, in the standard integral symplectic normalization, the primitive norm is
`1029`.  These data are constant on the
coefficient germ.  They contribute a local normalization or logarithmic
slope, not a rank-two Hessian.  A pointwise comparison must still prove that
the Kato primitive line enters the same Roy/Rees determinant comparison.
The tame-to-primitive comparison at the geometric `I_21` place is separated
from the arithmetic primes `2,3,7` in the follow-up audit.

## 3. What remains genuinely global

The phrase "pointwise" does not remove the product formula.  The rational
line and rational section must be the same at all places.  The unresolved
global statement is exactly the based identification

```text
Roy/Rees/Wronskian top exterior  =  s_N in Lambda_h.   (3.1)
```

It must include arbitrary-relation descent, returned faces, lower eta
filtration, the `I_21` logarithmic comparison and finite saturation.  An
arbitrary choice of the Hodge metric after seeing the small complex value
would be circular; (0.1)--(0.2) fix the line and metric independently.

If (3.1) is constructed, its known costs have power exponent at most `6/5`,
strictly below `27/20`.  Until then, the explicit Tate line is a target, not
a Schanuel certificate.

## 4. Reproduction

Run

```text
python computations/check_t4_sixterm_pointwise_adelic_determinant_reduction.py
```

The checker verifies the Tate exponent, Smith multiplier, Kato monodromy
constants and the synchronized exponent margin.
