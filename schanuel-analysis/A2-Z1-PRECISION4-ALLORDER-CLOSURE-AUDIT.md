# A=2, z=1: all-order precision-four coefficient closure

Date: 2026-11-27

## 0. Result

At precision

```text
F_2[q]/(q^5),
```

the old 119-state family is not closed, but it has a minimal finite
coefficient-closed extension of size 133.  Exactly fourteen states are
forced, all by nonzero `q^4` transition coefficients.  Closing these fourteen
states creates no further state.

The result is all-order for source orders `r>=7`.  It combines:

1. an exact finite preperiod audit for `r=7,...,13`;
2. an all-order cohort-age proof after the four residue anchors;
3. three complete post-anchor period-four regressions with identical sparse
   polynomial transition graphs.

This is coefficient closure, not untruncated assignment-support closure.

## 1. The minimal extension

Starting from the 119 states, the four anchored transition graphs force
fourteen new states.  Their low-column distribution is

```text
old family:  |E|=0:84, |E|=1:34, |E|=2:1;
new states:  |E|=1:14;
total:       |E|=0:84, |E|=1:48, |E|=2:1.
```

The fourteen states are stored literally in the checker.  They include the
three external sources isolated by the `r=22 -> 26` audit and eleven
analogous sharp-gap states from the other residues.

Every new state has a nonzero `q^4` incoming edge from an old target at one
of the four anchors.  Therefore any precision-four coefficient-closed family
containing the 119 states must contain all fourteen.  Running the same
closure operation on the fourteen-state frontier adds zero states.  This
proves minimality relative to the established generalized-corner state
definition.

## 2. Three exact residue cycles

For source anchors

```text
rho=0:16, rho=1:17, rho=2:14, rho=3:15,
```

the complete nonzero polynomial graphs were recomputed at `r`, `r+4`, and
`r+8`.  In each residue all three graphs agree entry by entry, including
source, target, `Gamma`, and the coefficient in `F_2[q]/(q^5)`.

Their nonzero edge counts are

```text
rho=0:  887;
rho=1:  962;
rho=2:  569;
rho=3: 2101.
```

Canonical SHA-256 hashes bind the four complete sparse graphs in the
checker.  These three-cycle equalities are regression certificates; the
all-order conclusion comes from the symbolic argument below, not from
extrapolating the hashes.

## 3. All-order cohort reduction

The closed dual potentials split columns into anchor columns and born
cohorts.  For a bottom row and a born column, put `f=n-1-e`, where `n` is
the lift number and `e` the column age.  The reduced cost is exactly

```text
8f^2 + bf + c.
```

For all 133 targets, both before and after the one-time column correction,
the exact integer minimum on `f>=1` is greater than four.  Hence every
transition visible modulo `q^5` uses only anchor columns and the first born
cohort.  The bottom matching problem has twelve rows, at most eighteen
columns, and only two phases:

```text
birth phase n=1;
stable phase n>=2.
```

The complete candidate-source envelopes in the four residues have sizes

```text
1077, 2911, 2448, 3126.
```

Birth and stable envelopes are identical.  Every candidate source has an
exact all-order primal/dual core recurrence certificate.  In residues zero,
one, and two all candidates use the ordinary rewrite immediately.  In
residue three, 237 of 3126 candidates use the explicit one-time preperiod
rewrite and then enter the ordinary period; the remaining 2889 are ordinary
from the anchor.

It follows that `Gamma` is period four for every candidate.  The normalized
bottom determinant is also period four: increasing all four bottom row
labels by four multiplies each column by `q^(4m)`, a common factor already
removed by normalization.  Therefore the stable finite graph proves every
later order.

## 4. Why assignment support is still larger

The 133 states are not closed if one retains every assignment edge of gap at
most four.  Outside the family, the anchored candidate graphs contain

```text
rho=0: 2 source states;
rho=1: 1 source state;
rho=2: 0 source states;
rho=3: 6 source states.
```

All such edges have `Gamma=4`.  Their `12 by 12` normalized bottom
determinants have zero constant term.  Multiplication by `q^4` therefore
kills them modulo `q^5`.  This vanishing is checked in both finite phases,
and the period argument makes it all-order.

Thus

```text
assignment-support closure: false;
coefficient closure in F_2[q]/(q^5): true.
```

This distinction is essential; a cost-only graph would incorrectly force
another enlargement.

## 5. Finite preperiod

The all-order argument begins at residue-specific anchors.  To cover the
remaining orders, the checker independently enumerates every target in the
133-state family for

```text
r=7,8,9,10,11,12,13.
```

Every coefficient-active source of degree at most four lies in the same
133-state family.  Any external assignment candidate through this cutoff
again has zero shifted polynomial coefficient.  No pre-anchor state is
missing.

Orders below seven belong to the already finite initial determinant bases,
not to this four-step stable state system.

## 6. Scope and excluded source

The theorem proves finite coefficient closure through relative degree four.
It does not prove nonvanishing at every later order, primitive content, PBH,
or Schanuel.  Raising precision to degree five may expose new sharp-gap
states and requires a separate audit.

The Masullo approximately 940-page material is designated a false proof and
is not read, cited, mined, or used anywhere in this argument:

```text
Masullo 940-page material                    EXCLUDED_FALSE_PROOF
```

All inputs here are the independently checked A2 combinatorial and algebraic
certificates in this workspace.

## 7. Status

```text
fourteen forced precision-four states                    PROVED;
minimal coefficient-closed family                    133 STATES;
three complete post-anchor residue cycles             IDENTICAL;
future-cohort reduced cost >4                         PROVED ALL r;
candidate-source core recurrence                      PROVED ALL r;
all-order post-anchor precision-four closure              PROVED;
finite preperiod r=7..13 closure                          PROVED;
assignment-support closure                                  FALSE;
coefficient closure modulo q^5                              TRUE;
precision-five closure                                      OPEN;
PBH                                                   NOT CLAIMED;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_precision4_allorder_closure_audit.py
```

for the sparse low-memory certificate.

