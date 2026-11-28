# FirstSixTotalTargetToRoyHalo audit

Date: 2026-11-27

## 1. Verdict

The first six rows of the literal actual total target are not the six
rank-two `B3` Roy orbit jets.  Their stable labels are

```text
(0,0,0), (0,0,1), (0,1,0), (0,1,1), (1,0,0), (1,0,1),              (1.1)
```

where a triple means

```text
(production coefficient degree t, discrete colour j, ordinary jet r).
```

The polydisc `B3` rows instead have labels

```text
(0,0), (1,0), (0,1), (2,0), (1,1), (0,2),                         (1.2)
```

meaning the two orbit-derivation orders.  Thus (1.1) has three rows of
ordinary order zero, three of ordinary order one and none of order two,
whereas (1.2) has the total-order profile `1,2,3`.  Equality of the six
coefficients

```text
h=(1,2,-3,0,-2,2)                                                     (1.3)
```

does not supply a typed identification of these based rows.

There is a useful exact local comparison.  If one *replaces* (1.1) by the
six coefficient rows of

```text
1, X1, X2, X1^2, X1 X2, X2^2,
```

then on polynomials of total degree below three the ordinary `B3` jet matrix
at `(3,3)` is invertible, with determinant `4`.  On this truncated quotient,
the coefficient row (1.3) is the Roy-jet row

```text
h J_B3^(-1)=(1,-1,-6,-3/2,10,29/2).                  (1.4)
```

This is not an all-window same-object matrix.  On the full polynomial
lattice take

```text
P=(X1-3)^3.                                             (1.5)
```

Because `P` is independent of the exponential variables, the Roy operator
`D1=partial_X1+Y1 partial_Y1` acts on it as `partial_X1`.  Every `B3` orbit
jet of (1.5) at the selected node is zero, but its six low coefficient
coordinates are

```text
(-27,27,0,-9,0,0),
```

and (1.3) reads them as `27`.  Therefore no row matrix on the six `B3`
values can equal this low-coefficient functional on the growing object.
The obstruction occurs at cubic degree, exactly one degree beyond the
temporary quadratic truncation on which (1.4) exists.

This remains a no-go even under the optimistic relabelling of (1.1) by the
six low monomials.  The literal actual labels have no such relabelling in
the first place.  Consequently the candidate used in the relative-DROC
finite scan is a valid target coefficient row, but not a proved Roy-small
row.

```text
ACTUAL FIRST SIX TOTAL-TARGET LABELS                    EXPLICIT
R2 B3 ORBIT-JET LABELS                                  EXPLICIT
LITERAL LABELLED IDENTIFICATION                         FALSE
QUADRATIC-TRUNCATION SIX-BY-SIX COMPARISON              EXPLICIT
QUADRATIC COMPARISON DETERMINANT                         4
QUADRATIC COMPARISON EXTENDS TO GROWING OBJECT           FALSE
MINIMAL CUBIC SAME-OBJECT WITNESS                       (X1-3)^3
FIRST-SIX CANDIDATE IS A PROVED ROY-HALO ROW             FALSE
ACTUAL q>=1 RELATIVE CORRECTION SEMANTICALLY STABLE      PROVED
RELATION GRAPH-CONORMAL CORRECTION                       PROVED
ALL DISPLAYED COEFFICIENT HEIGHTS                        O(1)
ACTUAL SAME-OBJECT DROC                                  OPEN
SCHANUEL PROVED                                          FALSE
```

## 2. The two label grammars

The actual production target is ordered by `t`, then `j`, then `r`.  With
`ordinary_order=1` and `colours=1`, the first six rows are exactly (1.1) in
every window.  The last two of them already have `t=1`; they are not second
orbit derivatives.  In the full totalization these are the first six rows
of the constant `K0` face, so the four-face construction does not alter
their type keys.

For the rank-two polydisc, a row labelled `beta=(b1,b2)` is

```text
P |-> (D1^b1 D2^b2 P)(xi,exp xi),
Di=partial_Xi+Yi partial_Yi.                            (2.1)
```

The six `B3` labels are precisely `|beta|<3`.  Here both entries are
derivative orders.  Neither is a production coefficient degree or a
discrete colour.  A valid comparison therefore has to be a based map on the
underlying polynomial/production object; a bijection of six positions is
not enough.

There is a second literal warning inside the actual production target.  A
fixed-node declared ordinary evaluation row has, on each `(j,r)` block, the
geometric degree profile

```text
(1,u,u^2,...).                                          (2.2)
```

The first-six row (1.3) has degree-zero/degree-one profiles

```text
(1,-2) on (j,r)=(0,0),
(2, 2) on (j,r)=(0,1),
(-3,0) on (j,r)=(1,0).                                 (2.3)
```

They would require simultaneously `u=-2,1,0`.  Hence (1.3) is not even a
fixed-node combination of the four declared one-axis ordinary rows on the
smallest actual target.  The true rank-two `B3` packet is richer, but it
lives in the different grammar (2.1); Section 3 tests the most favourable
possible common-object replacement.

## 3. Exact truncated comparison and its sharp failure

Let `C_<3` be the six-dimensional coefficient space with ordered monomials

```text
M=(1,X1,X2,X1^2,X1X2,X2^2).
```

At `(X1,X2)=(3,3)`, the ordinary `B3` matrix, with rows ordered as (1.2), is

```text
J_B3 =
[1 3 3 9 9 9]
[0 1 0 6 3 0]
[0 0 1 0 3 6]
[0 0 0 2 0 0]
[0 0 0 0 1 0]
[0 0 0 0 0 2].                                       (3.1)
```

It has determinant `4`, the known factorial owner.  Thus the six low
coefficients can be recovered rationally *after quotienting by all cubic
and higher monomials*.  Formula (1.4) follows by exact inversion.  Its
denominator is two; clearing it gives the integral row

```text
(2,-2,-12,-3,20,29),       l1=68.                     (3.2)
```

On the full polynomial object, `B3` factors through the second-order local
jet quotient at `(3,3)`.  Its kernel contains the third power of the maximal
ideal.  The coefficient functional (1.3) does not kill that ideal, as (1.5)
shows.  Consequently there is no matrix `C`, rational or complex, satisfying

```text
h coeff_<3(P) = C jet_B3(P)                            (3.3)
```

for all production polynomials.  This is a kernel obstruction, not a large
denominator estimate.  Adding more windows preserves the witness instead of
repairing it.

## 4. Stable relative-DROC correction

The negative same-object result does not invalidate the finite algebraic
relative-DROC calculation.  For every checked actual endpoint `q=0,...,4`,
the literal row (1.3), placed on the first six total-target coordinates,
satisfies the owner-three congruence

```text
(h-e_0^T) M_q in 3 Z^(source rank).                    (4.1)
```

The source shear row is

```text
t_q=(h-e_0^T)M_q/3.                                   (4.2)
```

Its exact ledgers are

```text
q=0:    nnz=24, max=18, l1=168;
q>=1 through 4: nnz=40, max=18, l1=232.               (4.3)
```

After decoding every source coordinate, the rows for `q=1,2,3,4` are
identical.  They are supported entirely in the relation block on the
constant `K0` face.  Their production labels have only `s=0,1`, and the
active conormal roles are `0,1,4,5`; no four-face correction is used.  Thus
the algebraic correction is genuinely prefix stable.  What fails is only
the assertion that its target input row is the Roy halo row.

## 5. Relation-conormal and height ledger

For the standard parabola test relation and `r=2,H=3`, the graph-conormal
completion of (1.3) has correction blocks

```text
q1=(-6,0,6,0,0,0),
q2=(-5,6,-12,0,0,0).                                  (5.1)
```

They obey `[h,q1,q2][J1;J2;I]=0`.  The exact height ledger is

| row or witness | max coefficient | `l1` norm | denominator |
|---|---:|---:|---:|
| first-six row `h` | 3 | 10 | 1 |
| graph correction `(q1,q2)` | 12 | 35 | 1 |
| completed graph row | 12 | 45 | 1 |
| quadratic comparison (1.4) | `29/2` | 34 | 2 |
| cleared quadratic row (3.2) | 29 | 68 | 1 |
| relative source shear, `q>=1` | 18 | 232 | 1 |
| cubic witness (1.5), coefficient vector | 27 | 64 | 1 |

All are fixed constants and therefore subcritical.  This does not permit
their costs to be multiplied together: there is no all-object comparison
map to compose.  The missing result is structural, not quantitative.

## 6. Remaining boundary

The earliest possible repair must change one side of the comparison:

1. emit an actual target row whose restriction is a genuine `B3` orbit jet
   and redo the owner-three divisibility test for that row; or
2. enlarge from six `B3` jets to a growing jet/sampling packet that separates
   the production coefficient functional, while providing a subcritical
   arithmetic owner on the same endpoint.

The six-row quadratic inverse cannot be promoted to option 2: the cubic
kernel witness proves that no choice of coefficient bounds repairs it.

## 7. Exact checker

Run

```powershell
python computations/check_t4_first_six_total_target_to_roy_halo.py
```

The checker verifies the two label lists, the fixed-node support mismatch,
the explicit `6 x 6` quadratic matrix and determinant, the cubic kernel
witness, graph-conormal corrections, finite relative-DROC congruences,
semantic prefix stability and every height in the table above.
