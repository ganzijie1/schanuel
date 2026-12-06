# 736. Two covariant steps certify the nineteenth prefix

> **RETRACTED (2026-12-01).**  This computation propagates the wrong-kernel
> inputs identified in Note 739.  Exact division and Bernstein verification
> do not cure the foundational derivative-sign error.

Note 735 derives and certifies the eighteenth prefix ending in `(1,4)`.  This
note appends `(0,5)`.  Again no determinant of the target size is computed:
one new 17-column source minor and two exact covariant Sylvester divisions
produce the nineteenth determinant.

## 1. The two-step dependency chain

Let `F` be the common certified sixteen-column prefix.  The only new direct
determinant is

```text
Delta(F,(0,5)),
```

which has 2724 expanded terms.  Combine it first with the known
`Delta(F,(5,0))`.  In the gauge-removed identity

```text
A D = B delta(C)-C delta(B)+(lambda_C-lambda_B) B C,              (1.1)
```

the correction is

```text
lambda_C-lambda_B=5(y-x).                                        (1.2)
```

The numerator has 11202 terms and divides `Delta(F)` exactly, with zero
remainder, giving the 3632-term adjacent minor

```text
Delta(F,(5,0),(0,5)).
```

For the second step, take the certified seventeen-column prefix as the base
and the adjacent extensions `(1,4),(0,5)`.  Now

```text
lambda_C-lambda_B=y-x.                                           (1.3)
```

The 14564-term numerator again divides the base determinant exactly, with
zero remainder.  The quotient is the 4560-term nineteenth prefix.

## 2. Exact factor and invariant clearing

Exact factorization gives

```text
Delta_19 = -3246253105427251200 x^30 y^30 (x+y)^3 P_19(x,y).     (2.1)
```

The mixed factor `P_19` has total degree 108, bidegree `(108,108)`, and 4542
nonzero terms.  Define

```text
Q_19(x,c)=x^108 P_19(x,c/x).                                    (2.2)
```

Then `Q_19` has bidegree `(216,108)` and the same 4542 nonzero terms.  Since
`x>0`, it has the same sign as `P_19` on the reciprocal trajectory.

## 3. Exact negative Bernstein cone

On the fixed invariant-product rectangle

```text
69/100 <= x <= 21/25,
7521/10000 <= c <= 77/100,                                      (3.1)
```

the tensor Bernstein expansion of `Q_19` has

```text
217*109=23653                                                    (3.2)
```

coefficients.  Every coefficient is strictly negative.  No subdivision is
needed, and exact inverse conversion recovers the transformed power
polynomial coefficientwise.  Thus

```text
Q_19(x,c)<0                                                      (3.3)
```

throughout (3.1).  The leading constant in (2.1) is also negative, whereas
all displayed monomial and `(x+y)` factors are positive.  Consequently

```text
Delta_19((log 2)r,(log 3)/r)>0
```

for every `1<=r<=6/5`.

Together with Notes 730--735, the first nineteen ordered functions form an
extended complete Chebyshev system.  Every ordered Hermite determinant of
total multiplicity nineteen is therefore nonzero, and the ordinary
nineteen-node evaluation determinant is positive.

## 4. Structural meaning

The fixed invariant strip has now survived three degree-five additions and
two successive target-size-free derivations.  The mixed factor alternates
from the positive cone at prefix eighteen to the negative cone at prefix
nineteen, while the full Wronskian remains positive.  Thus a uniform theorem
must track the determinant prefactor and the signed mixed-factor cone, not
demand positivity of every normalized mixed factor.

For prefix twenty, the same dependency pattern uses only one new direct
17-column source `F+(3,2)`, then three covariant divisions to reach the true
prefix.  Finite success still does not replace the required all-degree
recurrence or the arithmetic denominator/content gain at the `D^2` wall.

## Machine checks

- `tools/derive_reciprocal_ferrers_lambda5_prefix19.py` computes the new
  17-column source, performs both corrected divisions, requires zero
  remainders, and writes hash- and column-verified sparse caches.
- `tools/check_reciprocal_ferrers_lambda5_prefix19.py` checks (2.1), constructs
  (2.2), proves all 23653 Bernstein coefficients negative over `Q`, and
  reverses the conversion coefficientwise.
- `lean_checks/ReciprocalFerrersLambda5Prefix19Check.lean` checks that the
  negative prefactor and negative mixed factor give a positive Wronskian.

## Status

- `THEOREM`: appending `(0,5)` gives an ECT system of size nineteen on
  `[1,6/5]`.
- `THEOREM`: every ordered Hermite determinant of total multiplicity nineteen
  is nonzero, with positive ordinary evaluation determinant.
- `CERTIFICATE`: `Q_19` lies in a one-box strictly negative rational Bernstein
  cone in invariant-product coordinates.
- `METHOD`: two covariant Sylvester divisions derive prefix nineteen with
  exact zero remainders and no 18- or 19-square direct determinant.
- `TARGET`: certify prefixes 20--21, then replace the finite chain by a uniform
  signed-cone recurrence and a critical arithmetic content estimate.
