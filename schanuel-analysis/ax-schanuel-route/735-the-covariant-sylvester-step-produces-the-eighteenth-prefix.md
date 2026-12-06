# 735. The covariant Sylvester step produces the eighteenth prefix

> **RETRACTED (2026-12-01).**  The Sylvester division is internally exact for
> its input polynomials, but those inputs came from Note 731's wrong
> `i x+j y` Euler weight.  It is not evidence for the stated reciprocal
> kernel.  See Note 739.

Notes 733--734 certify the first seventeen columns of the degree-five order

```text
(4,1),(5,0),(1,4),(0,5),(3,2),(2,3).
```

This note appends `(1,4)`.  Unlike the preceding finite checks, the eighteenth
determinant is not computed directly: it is derived exactly from three
seventeen-or-fewer-column minors by the covariant Sylvester identity.

## 1. The gauge correction is essential

Let `F` be the certified sixteen-column prefix, `g=(5,0)`, `h=(1,4)`, and put

```text
A=Delta(F),  B=Delta(F,g),  C=Delta(F,h),  D=Delta(F,g,h).
```

For the unnormalized Wronskians, the adjacent-minor identity is the ordinary
two-by-two Wronskian identity.  The stored polynomial determinants have their
positive exponential column gauges removed.  With

```text
delta=x d/dx-y d/dy
```

and column-weight sums `lambda_B,lambda_C`, the correct normalized identity is

```text
A D = B delta(C)-C delta(B)+(lambda_C-lambda_B) B C.              (1.1)
```

Here

```text
lambda_C-lambda_B=4(y-x).                                         (1.2)
```

Omitting (1.2) gives a nonzero division remainder.  Including it gives exact
division in `Z[x,y]`, with zero remainder.  Thus the failed bare recurrence is
not evidence against the strategy; it detects precisely the removed gauge.

## 2. Exact eighteenth determinant

The auxiliary adjacent minor factors as

```text
C=-14089640214528 x^25 y^25 (x+y)^3 R_17(x,y),
```

where `R_17` has total degree 83 and 2549 nonzero terms.  Substitution into
(1.1), followed by exact polynomial division by `A`, gives

```text
Delta_18 = 6763027302973440 x^30 y^25 (x+y) P_18(x,y).            (2.1)
```

The expanded quotient has 3480 terms.  Its mixed factor `P_18` has total
degree 97, bidegree `(97,97)`, and 3545 nonzero terms.

The three source minors and the quotient are stored as compressed sparse
integer coefficient tables.  Every cache load checks the ordered column list
and a SHA-256 hash of the canonical coefficient table.  The cache is an
acceleration device, not an unchecked premise.

## 3. Exact invariant-strip certificate

As in Notes 733--734, clear the reciprocal substitution by defining

```text
Q_18(x,c)=x^97 P_18(x,c/x).                                      (3.1)
```

It has bidegree `(194,97)` and 3545 nonzero terms.  On the rational rectangle

```text
69/100 <= x <= 21/25,
7521/10000 <= c <= 77/100,                                      (3.2)
```

the tensor Bernstein expansion of `Q_18` has

```text
195*98=19110                                                     (3.3)
```

coefficients.  All are strictly positive.  One box suffices, with no
subdivision, and exact Bernstein-to-power inversion recovers the affinely
transformed polynomial coefficientwise.  Therefore

```text
Q_18(x,c)>0                                                      (3.4)
```

throughout (3.2).  Since `x>0`, equations (2.1)--(3.4) prove

```text
Delta_18((log 2)r,(log 3)/r)>0
```

for every `1<=r<=6/5`.

Together with Notes 730--734, the first eighteen ordered functions form an
extended complete Chebyshev system.  Hence every ordered Hermite determinant
of total multiplicity eighteen is nonzero, and the ordinary eighteen-node
evaluation determinant is positive.

## 4. What this advances, and what it does not

This is the first new prefix obtained by an adjacent-minor recurrence rather
than a direct determinant.  It proves that the covariant recurrence preserves
the desired sign for one nontrivial degree-five step.  It does not yet prove a
uniform signed-cone theorem: the correction `4(y-x)` itself changes sign on
the rectangle, so positivity follows from the full exact cancellation, not
from termwise positivity of the three summands in (1.1).

For prefix nineteen, no 19-by-19 determinant is needed.  It is enough to
compute the new 17-column source `F+(0,5)`, then apply (1.1) twice to derive
`(F,(5,0),(0,5))` and finally the true prefix ending in `(1,4),(0,5)`.
The all-degree target remains a structural cone-preservation statement plus
the denominator/content gain needed to cross the critical `D^2` ledger of
Note 729.

## Machine checks

- `tools/derive_reciprocal_ferrers_lambda5_prefix18.py` computes or verifies
  the three source minors, checks (1.1)--(1.2), requires exact zero remainder,
  and stores the derived quotient with ordered-column and hash metadata.
- `tools/check_reciprocal_ferrers_lambda5_prefix18.py` checks (2.1), constructs
  (3.1), proves all 19110 Bernstein coefficients positive over `Q`, and
  reverses the conversion coefficientwise.
- `lean_checks/ReciprocalFerrersLambda5Prefix18Check.lean` checks the final
  ordered-field sign implication in (2.1).

## Status

- `THEOREM`: appending `(1,4)` gives an ECT system of size eighteen on
  `[1,6/5]`.
- `THEOREM`: every ordered Hermite determinant of total multiplicity eighteen
  is nonzero, with positive ordinary evaluation determinant.
- `CERTIFICATE`: `Q_18` has a one-box exact rational Bernstein certificate in
  invariant-product coordinates.
- `METHOD`: the covariant, gauge-corrected Sylvester recurrence derives the
  eighteenth determinant with exact zero remainder.
- `TARGET`: certify prefixes 19--21 and extract an all-degree signed-cone
  recurrence with the arithmetic content estimate required by Note 729.
