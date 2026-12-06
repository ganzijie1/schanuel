# 737. The twentieth prefix requires a certified narrow tube

> **RETRACTED (2026-12-01).**  All exact computations here use determinants
> descended from the wrong Euler weight in Note 731.  The coarse-strip
> phenomenon may be interesting for that formal model but proves nothing
> about `exp(a i r+b j/r)`.  See Note 739.

Notes 733--736 certify prefixes sixteen through nineteen on the coarse
invariant-product rectangle

```text
69/100 <= x <= 21/25,
7521/10000 <= c <= 77/100.                                      (0.1)
```

This note appends `(3,2)`.  The covariant Sylvester recurrence still produces
the determinant exactly, but (0.1) is now genuinely too large: the twentieth
determinant changes sign away from the reciprocal trajectory.  A much narrower
rational tube, certified by elementary logarithm series, restores a one-box
positive Bernstein certificate.

## 1. Three exact covariant divisions

Starting with the certified sixteen-column base, compute only the new direct
minor obtained by appending `(3,2)`.  It has 2466 expanded terms.  Three uses
of

```text
A D = B delta(C)-C delta(B)+(lambda_C-lambda_B) B C              (1.1)
```

have gauge corrections

```text
2(y-x),  2(x-y),  3(x-y).                                       (1.2)
```

The three numerators contain respectively 10681, 14054, and 18258 terms.  In
each case division by the common-prefix determinant is exact over `Z[x,y]`
with zero remainder.  The final 5607-term quotient factors as

```text
Delta_20 = 311640298121016115200 x^33 y^32 (x+y) P_20(x,y).      (1.3)
```

Here `P_20` has total degree 124, bidegree `(124,124)`, and 5715 nonzero
terms.

## 2. The coarse strip really fails

Set

```text
Q_20(x,c)=x^124 P_20(x,c/x).                                    (2.1)
```

It has bidegree `(248,124)`.  On the coarse rectangle (0.1), its full tensor
Bernstein table is not positive.  This is not merely a weak basis artifact:
exact evaluation of the full determinant gives

```text
Delta_20(333/400, (7521/10000)/(333/400)) < 0.                  (2.2)
```

Thus the fixed coarse rectangle used for prefixes sixteen through nineteen
cannot be the all-prefix induction domain.  The actual reciprocal leaf is not
contradicted by (2.2); that point lies off the leaf and uses the extreme lower
value of the old `c` interval.

## 3. Certified narrow logarithm bounds

For `0<t<1`, use

```text
log((1+t)/(1-t)) = 2 sum_(k>=0) t^(2k+1)/(2k+1).                 (3.1)
```

After term `N`, the positive tail is less than

```text
2 t^(2N+3) / ((2N+3)(1-t^2)).                                  (3.2)
```

Taking `t=1/3,N=10` for `log 2` and `t=1/2,N=16` for `log 3`, exact rational
arithmetic proves

```text
693147180/10^9 < log 2 < 693147181/10^9,
1098612288/10^9 < log 3 < 1098612289/10^9.                       (3.3)
```

Consequently the whole trajectory `1<=r<=6/5` lies in the narrow rational
rectangle

```text
34657359/50000000 <= x <= 2079441543/2500000000,
594921882297303/781250000000000
    <= c <= 761500011132307309/10^18.                            (3.4)
```

## 4. Exact narrow-tube Bernstein certificate

On (3.4), the tensor Bernstein expansion of `Q_20` has

```text
249*125=31125                                                    (4.1)
```

coefficients, all strictly positive in one box.  A FLINT-backed checker
performs the two rational affine compositions and both separable basis
changes over `Q`.  It then applies the explicit inverse Bernstein matrices and
recovers the transformed power coefficient matrix exactly.  A small dense
regression polynomial is also compared coefficientwise with the earlier
independent Python implementation.

Equations (1.3), (3.3)--(4.1) prove

```text
Delta_20((log 2)r,(log 3)/r)>0
```

for all `1<=r<=6/5`.  Together with Notes 730--736, the first twenty ordered
functions form an extended complete Chebyshev system.  Hence every ordered
Hermite determinant of total multiplicity twenty is nonzero and the ordinary
twenty-node evaluation determinant is positive.

## 5. Consequence for the uniform target

Prefix twenty rules out the overly strong proposal that one fixed coarse
product rectangle should work at every degree.  The viable target is instead
a certified tube containing the actual invariant leaf, with width controlled
by rational logarithm bounds.  The exact leaf is fixed, so tightening the tube
does not lose any interpolation nodes; it only removes irrelevant off-leaf
points where high-degree determinants may change sign.

This still does not prove an all-degree theorem.  One must control how narrow
the tube must become with degree, and later show that this analytic narrowing
does not erase the arithmetic denominator/content gain needed at the `D^2`
wall.

## Machine checks

- `tools/derive_reciprocal_ferrers_lambda5_prefix20.py` performs the three
  covariant divisions and requires exact zero remainders.
- `tools/locate_reciprocal_prefix20_strip_obstruction.py` gives the exact
  negative witness (2.2) and separately performs a 100-digit trajectory scan
  as a diagnostic only.
- `tools/check_narrow_logarithm_bounds.py` verifies the rational partial-sum
  and tail inequalities proving (3.3).
- `tools/test_fast_exact_bernstein.py` compares the new FLINT and reference
  formulas coefficientwise and checks the prefix-sixteen regression.
- `tools/check_reciprocal_ferrers_lambda5_prefix20_fast.py` verifies all 31125
  narrow-tube coefficients and the exact inverse transform.
- `lean_checks/ReciprocalFerrersLambda5Prefix20Check.lean` checks the final
  ordered-field sign assembly in (1.3).

## Status

- `THEOREM`: appending `(3,2)` gives an ECT system of size twenty on
  `[1,6/5]`.
- `THEOREM`: every ordered Hermite determinant of total multiplicity twenty
  is nonzero, with positive ordinary evaluation determinant.
- `BARRIER`: the old coarse invariant rectangle contains an exact negative
  point for prefix twenty.
- `CERTIFICATE`: the certified logarithmic narrow tube has a one-box strictly
  positive exact Bernstein certificate.
- `TARGET`: certify prefix twenty-one and replace finite tube tightening by a
  uniform all-degree statement compatible with arithmetic content estimates.
