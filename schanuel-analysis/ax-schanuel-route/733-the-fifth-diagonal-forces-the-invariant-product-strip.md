# 733. The fifth diagonal forces the invariant-product strip

> **RETRACTED (2026-12-01).**  This note inherits the incorrect `i x+j y`
> Euler weight from Note 731.  Its determinant and Bernstein certificates do
> not apply to the stated reciprocal kernel.  See Note 739.

Note 732 proves the complete degree-four triangle on a two-dimensional
rectangle in the Euler variables

```text
x=(log 2)r,  y=(log 3)/r.
```

At degree five, numerical order search detects a sharp change: no diagonal
order survives even a coarse grid on that full rectangle, while 66 of the 720
orders survive a 21-point scan on the actual reciprocal curve.  This numerical
observation is used only to select a candidate.  The first new prefix for that
candidate is proved below by an exact rational certificate.

## 1. A degree-five candidate

Append the diagonal in the order

```text
(4,1),(5,0),(1,4),(0,5),(3,2),(2,3).                             (1.1)
```

All six new prefix signs are numerically positive on 21 equally spaced points
of `1<=r<=6/5`.  No conclusion is drawn from that scan for prefixes 17--21.
For the first new prefix, however, exact fraction-free elimination gives

```text
Delta_16 = 587068342272 x^24 y^21 (x+y) P_16(x,y),                (1.2)
```

where `P_16` has total degree 74, bidegree `(74,74)`, 2027 terms,
and mixed-sign power coefficients.

## 2. The trajectory invariant is the missing coordinate

Along the reciprocal trajectory,

```text
c=xy=(log 2)(log 3)                                               (2.1)
```

is independent of `r`.  This is exactly the invariant leaf used in Note 729;
it is not an extra relation and does not require `c` to be algebraic.

The rational logarithm bounds imply

```text
69/100 <= x <= 21/25,
7521/10000 <= c <= 77/100.                                       (2.2)
```

Indeed the second interval is the product of
`69/100<log 2<7/10` and `109/100<log 3<11/10`.
It is much thinner than the range of `xy` in the independent `(x,y)`
rectangle of Notes 731--732.

Define the polynomial

```text
Q_16(x,c)=x^74 P_16(x,c/x).                                      (2.3)
```

The clearing exponent 74 is sufficient because the `y`-degree of `P_16` is
74.  Thus `Q_16` is a polynomial of bidegree `(148,74)` with the same 2027
nonzero terms.  Since `x>0`, equations (2.1)--(2.3) give

```text
sign Q_16(x,c)=sign P_16(x,y)                                    (2.4)
```

on the trajectory.

## 3. Exact invariant-strip Bernstein certificate

Affinely map the rational rectangle in (2.2) to the unit square and expand
`Q_16` in the full tensor Bernstein basis.  Every one of its
`149*75=11175` exact rational Bernstein coefficients is strictly positive.
No subdivision is needed.  The checker then reverses the Bernstein transform
and the affine coefficient transform exactly, coefficient by coefficient.
Consequently

```text
Q_16(x,c)>0                                                       (3.1)
```

throughout the entire rectangle (2.2), and hence

```text
P_16((log 2)r,(log 3)/r)>0,
Delta_16((log 2)r,(log 3)/r)>0                                   (3.2)
```

for every `1<=r<=6/5`.

This is a strict theorem about the continuum, not the numerical scan that
selected (1.1).

## 4. Consequence for the uniform strategy

The first fifteen columns from Note 732 and the column `(4,1)` form an
extended complete Chebyshev system on `[1,6/5]`.  Therefore every ordered
Hermite determinant with total multiplicity sixteen is nonzero, and the
ordinary sixteen-node evaluation determinant is positive in this column
order.

More importantly, the successful certificate uses the invariant coordinates
`(x,c=xy)`, not independent `(x,y)`.  The correct all-degree target is now:

```text
find an order of every new diagonal such that the cleared prefix factors
x^M P(x,c/x) lie in a signed Bernstein cone on one fixed (x,c)-rectangle.
                                                                    (4.1)
```

This target is geometrically aligned with the invariant hypersurface of
Note 729.  It also explains why a proof on a product rectangle in `(x,y)` was
stronger than needed and ceases to be stable at the next diagonal.

The remaining five degree-five prefixes are not yet certified.  Even a
uniform invariant-strip sign theorem would still need an arithmetic
denominator/content estimate to cross the `D^2` Philippon wall.

## Machine checks

- `tools/search_reciprocal_ferrers_order.py` performs the explicitly labelled
  numerical order search on either the full rectangle or the actual curve.
- `tools/check_reciprocal_ferrers_lambda5_prefix16.py` recomputes (1.2),
  constructs (2.3), proves all 11175 Bernstein coefficients positive over
  `Q`, and reverses the conversion coefficientwise.
- `lean_checks/ReciprocalFerrersLambda5Prefix16Check.lean` checks the final
  ordered-field sign implication in (1.2).

## Status

- `THEOREM`: the degree-five column `(4,1)` extends the certified fifteen
  columns to an ECT system of size sixteen on `[1,6/5]`.
- `THEOREM`: every ordered Hermite determinant of total multiplicity sixteen
  is nonzero; the ordinary evaluation determinant is positive.
- `CERTIFICATE`: `Q_16` has a one-box exact rational Bernstein certificate in
  the invariant-product coordinates.
- `NUMERICAL TARGET`: the remaining candidate order in (1.1) has five more
  numerically stable prefixes which require exact certification.
- `TARGET`: replace finite determinants by a uniform invariant-strip
  recurrence and derive the arithmetic content gain required by Note 729.
