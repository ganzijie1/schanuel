# A=2, z=1: all-order periodic certificate for the 119 core states

Date: 2026-11-26

## 0. Result

The candidate core recurrence is now proved for every state in the certified
119-state family after its residue-specific anchor:

```text
A_(r+4)(E,H) = A_r(E,H) + 4 S_r(E,H) + 18r + d_(r mod 4),

d_0=88, d_1=88, d_2=87, d_3=88.
```

The anchors are

```text
rho=0: r=16;   rho=1: r=17;   rho=2: r=14;   rho=3: r=15.
```

This is an all-order primal/dual certificate, not an extrapolation from
`r<=22`.  It uses finite optimal assignments only at the four anchors.  Every
later order is covered by symbolic age formulas and a translation-invariant
boundary rewrite.

Combined with the previously proved symbolic cancellation, every fixed
transition between these states satisfies

```text
Gamma_(r+4)(tau,sigma)=Gamma_r(tau,sigma)
```

once both source and target are past their anchors.

## 1. Primal boundary rewrite

Start with an optimal matching at order `r`.  Shift every old row by four,
leaving its column fixed.  This raises its cost by `4m`, hence raises the
total by `4S_r`.

The resulting matching is corrected only inside a fixed boundary band:

```text
new rows:       j=0,1,2,3;
first old rows: j=4,5,6,7;
last old and new columns: m-r in {-1,0,...,7}.
```

For each residue, the checker contains literal lists of the removed and
added boundary edges.  Their symbolic cost difference is exactly

```text
18r+d_rho.
```

The required removed edges are present at every anchor.  Applying the
rewrite reproduces the same translated boundary signature; three consecutive
set-level applications check the initial signature, its reproduction, and
the next reuse.  Since the rule is translation invariant under
`(r,j,m)->(r+4,j+4,m)`, this closes the primal induction for all later lifts.

There is one genuine preperiod detail.  The five age-two Hall states use a
special residue-three rewrite exactly once, at `15 -> 19`; from `19 -> 23`
onward they use the ordinary residue-three rewrite.  Thus a primal state
machine needs one additional Boolean field

```text
age2_not_yet_paid.
```

It is cleared after the first rewrite.  No unbounded age field is required.

## 2. Closed dual potentials

For a fixed residue, write the anchor as `r_0` and the current order as
`r=r_0+4n`.  The period template has gauge

```text
c_r=4r+c_rho
```

and corrections supported only on the first three old row levels and last
three old column levels.

Rows and columns split into anchor elements and elements born in a later
four-step lift.  If a born row has residue coordinate `s` and age `d`, its
current coordinate is `s+4d`; if a born column has birth offset `t` and age
`e`, its coordinate is `r-4e+t`.  Summing the lift rule gives explicit
quadratic potentials:

```text
U(s,a,d)
 = sr - 4s(d+1) + top_(s,a)
   + 4dr - 8d^2 + (c_rho-8)d
   + [d>0] epsilon^row_(s,a),

V(t,k,e)
 = high_(t,k)
   + e(4t-c_rho) - 8e(e-1)
   + [e>0] epsilon^col_(t-3,k).
```

Anchor-row and anchor-column formulas are obtained by summing the same
arithmetic progressions from their finite certified potentials.

## 3. Symbolic feasibility proof

Every dual inequality belongs to one of four classes.

```text
anchor row / anchor column;
anchor row / born column;
born row   / anchor column;
born row   / born column.
```

For the first three classes, substituting the closed formulas expresses the
slack as a polynomial in nonnegative age variables.  The checker expands
every supported type and verifies that every coefficient is a nonnegative
integer.

For born/born edges the current-order variable cancels, and the slack depends
only on the integer age difference

```text
x=d-e.
```

It is a quadratic integer polynomial.  The checker computes its exact
integer minimum in each of the four domains

```text
d=e=0;  d>=1,e=0;  d=0,e>=1;  d>=1,e>=1
```

and verifies nonnegativity.  This proves every dual inequality for every
age, not merely for sampled orders.

The gauge contributions from the `3r` old rows and `3r` old columns cancel.
The sums of the fixed row errors, column errors, top potentials, and high
potentials are checked to equal `d_rho`.  Hence the dual objective increases
by exactly

```text
4S_r+18r+d_rho.
```

The primal and dual increments agree, proving optimality and the recurrence.

## 4. What this does and does not finish

For the 119-state family, the growing core assignment is now eliminated:
after the finite preperiod it is exactly period four at the Gamma level.
Consequently each already-known transition type can be decided by a finite
24-variable completion-flow boundary LP at one representative order per
residue, together with preperiod checks.

Two global obligations remain before claiming uniform `Gamma>=4` for the
entire A2 construction:

1. prove that the 119-state transition family is closed at all orders, or
   enlarge it with any newly forced corner states;
2. enumerate the finite post-anchor boundary LPs for every all-order
   transition type and verify the lower bound four.

```text
support ages for the 119 states                         PROVED ALL r;
core recurrence after the four anchors                 PROVED ALL r;
Gamma period four for fixed 119-state transitions      PROVED ALL r;
one-bit age-two primal preperiod field                 NECESSARY/EXPLICIT;
all-order closure of the 119 transition family               OPEN;
uniform Gamma>=4 over every all-order transition             OPEN.
```

No Schanuel conclusion is asserted.
