# 734. The second fifth-diagonal pivot remains in the invariant strip

> **RETRACTED (2026-12-01).**  This note inherits the incorrect Euler column
> weight from Note 731.  The later covariant-gauge correction does not repair
> that earlier kernel error.  See Note 739.

Note 733 extends the certified reciprocal family from fifteen to sixteen
columns by appending `(4,1)` and changing from the independent `(x,y)`
rectangle to the invariant coordinates

```text
x=(log 2)r,  c=xy=(log 2)(log 3).
```

Append the next column `(5,0)` from the degree-five candidate order.  This
note proves that the resulting seventeenth Wronskian is also positive on the
whole chamber, with another one-box exact rational certificate.

## 1. Exact determinant

The Euler recurrence and fraction-free determinant elimination give

```text
Delta_17 = 70448201072640 x^29 y^21 P_17(x,y),                    (1.1)
```

where `P_17` has

```text
total degree 86,  bidegree (86,86),  2700 nonzero terms.          (1.2)
```

There is no additional low-degree factor.  The power coefficients of `P_17`
have both signs.

## 2. Clearing on the invariant leaf

Put

```text
Q_17(x,c)=x^86 P_17(x,c/x).                                      (2.1)
```

This is a polynomial of bidegree `(172,86)` with 2700 nonzero terms.  On the
positive trajectory `x>0`, it has the same sign as `P_17`.  The rational
rectangle from Note 733 is

```text
69/100 <= x <= 21/25,
7521/10000 <= c <= 77/100.                                       (2.2)
```

It contains every point of the reciprocal trajectory for `1<=r<=6/5`.

## 3. Exact Bernstein certificate

After mapping (2.2) affinely to the unit square, expand `Q_17` in the tensor
Bernstein basis of bidegree `(172,86)`.  All

```text
173*87=15051                                                        (3.1)
```

coefficients are strictly positive.  No subdivision is needed.  Exact
coefficient-table inversion recovers the transformed power polynomial, so the
certificate proves

```text
Q_17(x,c)>0                                                       (3.2)
```

on the entire rectangle rather than on sampled trajectory points.  Equations
(1.1)--(3.2) imply

```text
Delta_17((log 2)r,(log 3)/r)>0                                   (3.3)
```

for every `1<=r<=6/5`.

Together with Notes 730--733, the first seventeen ordered functions form an
extended complete Chebyshev system.  Hence every ordered Hermite determinant
of total multiplicity seventeen is nonzero, and the ordinary seventeen-node
evaluation determinant is positive.

## 4. The recurrence now required

The one-box invariant-strip cone has survived two consecutive degree-five
pivots `(4,1),(5,0)`.  Direct determinants, however, are already too expensive
to be a plausible all-degree proof.

For an ordered family `f_1,...,f_m`, differential Gaussian elimination writes
the Wronskian as a product of Darboux pivots.  Equivalently, the Sylvester
Wronskian identity relates two adjacent extensions of the same base:

```text
W(F) W(F,g,h) = W(W(F,g),W(F,h)),                                 (4.1)
```

up to the fixed Wronskian row/column sign convention.  Here `F` denotes the
common prefix.  After removing positive exponential gauges, however, one must
use the covariant form.  If `A,B,C,D` are the gauge-removed determinants for
`F,(F,g),(F,h),(F,g,h)`, and `lambda_B,lambda_C` are the sums of the column
exponent weights, then

```text
A D = B delta(C)-C delta(B)+(lambda_C-lambda_B) B C.              (4.2)
```

The last term is essential because differentiation also acts on the removed
exponential gauges.  For `g=(5,0), h=(1,4)` it is explicitly

```text
lambda_C-lambda_B=4(y-x).                                         (4.3)
```

Formula (4.2), followed by clearing in `(x,c)`, is the natural candidate for
an induction on diagonal columns.  It can replace a new `(m+1)`-square
determinant by derivatives and products of already controlled adjacent
minors.

The unresolved issue is cone preservation: one must choose adjacent columns
so that the cleared numerator produced by (4.1) remains in a signed Bernstein
cone on the fixed rectangle.  This is now a concrete algebraic induction
problem, not merely a request to compute larger determinants.

Prefixes 18--21 of the numerical candidate order remain uncertified.  Even a
uniform solution of (4.1) must later be combined with denominator/content
bounds strong enough to improve the critical `D^2` ledger of Note 729.

## Machine checks

- `tools/check_reciprocal_ferrers_lambda5_prefix17.py` recomputes (1.1)--(1.2),
  constructs (2.1), checks all 15051 Bernstein coefficients over `Q`, and
  reverses the conversion coefficientwise.
- `lean_checks/ReciprocalFerrersLambda5Prefix17Check.lean` checks the final
  ordered-field sign implication in (1.1).

## Status

- `THEOREM`: appending `(5,0)` gives an ECT system of size seventeen on
  `[1,6/5]`.
- `THEOREM`: every ordered Hermite determinant of total multiplicity seventeen
  is nonzero, with positive ordinary evaluation determinant.
- `CERTIFICATE`: `Q_17` has a one-box exact rational Bernstein certificate in
  invariant-product coordinates.
- `TARGET`: prove a signed Bernstein-cone version of the adjacent-minor
  Wronskian identity (4.2), then certify the remaining fifth diagonal and pass
  to all degrees.
