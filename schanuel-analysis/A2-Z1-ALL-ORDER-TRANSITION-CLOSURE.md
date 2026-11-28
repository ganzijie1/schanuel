# A=2, z=1: all-order closure of the 119-state transition family

Date: 2026-11-27

## 0. Result

The 119 generalized corner states are closed at every order for determinant
excess at most three.  This is an all-order statement, not a larger finite
order scan.

For every target in the 119-state family, every source outside that family
has

```text
Gamma >= 4.
```

The minimum is sharp in every residue and in both finite phases: it is
exactly four.  Thus no state enlargement is required.

## 1. Fixed cohort boundary band

Fix a residue `rho`, let `r0` be its certified core anchor, and consider a
transition whose source order is `r` and target order is `r+4`.  The twelve
bottom rows of the target are the four last anchor-row levels translated by
four-step lifts.

The closed dual potentials from the all-order core certificate split target
columns into anchor columns and born cohorts.  For a born column write

```text
f = n-1-e >= 0,
```

where `n` is the number of lifts and `e` is its age.  After substitution the
bottom-edge reduced cost is independent of `n` and has the form

```text
8 f^2 + b f + c.
```

The checker takes its exact integer minimum.  For every supported bottom
edge, both at birth and after the one-time column correction, every cohort
with `f>=1` has reduced cost greater than three.  Therefore a transition of
total excess at most three can use only

```text
anchor columns + the first born cohort.
```

There are at most 18 such candidate columns.  Only two finite phases remain:

```text
n=1: first cohort at birth;
n>=2: first cohort after its one-time correction.
```

No unbounded order or age enumeration occurs.

## 2. Exhaustive finite source envelope

The 12-row matching dynamic program is run in the two phases for all 119
targets.  It produces the following exact candidate-source envelopes:

```text
rho=0:  541 states;
rho=1: 1727 states;
rho=2: 1172 states;
rho=3: 1527 states.
```

These envelopes deliberately include many states outside the 119-state
family.  Retaining them is what makes the closure argument non-circular.

For every candidate state, the checker constructs an anchor Hungarian dual
and verifies all later inequalities from the exact cohort-age polynomials.
Anchor/anchor slack is constant.  Anchor/born and born/anchor slack is an
integer quadratic in a nonnegative cohort variable.  Born/born slack is the
state-independent quadratic already proved by the core certificate.

On the primal side, the period-four boundary rewrite works immediately for
all candidates in residues zero, one, and two.  In residue three, 1410
candidates use the ordinary rewrite immediately and 117 use the explicit
special rewrite once.  All 117 then enter the ordinary rewrite.  Hence the
enlarged proof envelope needs one finite preperiod bit, but the actual
transition state family does not enlarge.

## 3. Exact closure counts

Using the certified source and target recurrences, the finite boundary costs
give the same low-excess edge counts in the birth and stable phases:

```text
rho=0: 1451 / 1451;
rho=1:  952 /  952;
rho=2:  466 /  466;
rho=3: 2411 / 2411.
```

Every one of these `Gamma<=3` edges has its source in the 119-state family.
For external candidates, the minimum gaps are

```text
rho=0,1,2,3; birth/stable: Gamma_min = 4.
```

Period-four recurrence then carries the finite result to every later order.
Orders before the anchors were already included in the original finite
closure computation at `r=7,8,9,10`.  Together these ranges cover all
orders at which the construction is defined.

## 4. What happened to the 24-variable boundary LP

The growing boundary problem is now compressed to a finite object:

```text
12 bottom rows;
at most 18 candidate columns;
two cohort phases;
four residues;
119 targets.
```

Equivalently, the earlier 24-variable core boundary LP no longer carries an
unbounded order parameter.  Its only order-sensitive datum is the one-time
birth correction.  The external-state part of the requested lower bound is
finished sharply: `Gamma>=4`.

This does not say that all raw internal transitions have `Gamma>=4`; the
listed internal edges have excess at most three and are precisely the finite
119-state transfer system whose coefficient/parity cancellation must still
be analyzed.  Closure removes the possibility that a new corner type appears
at a later order; it does not itself prove the final determinant coefficient
nonzero.

## 5. Status

```text
born-cohort exclusion beyond the first cohort          PROVED ALL r;
boundary candidate width at most 18                    PROVED ALL r;
two-phase finite reduction                             PROVED ALL r;
all-order closure of the 119 transition family        PROVED;
external-source Gamma>=4                               PROVED, SHARP;
minimal state enlargement                              NONE;
internal 119-state parity/coefficient transfer         OPEN;
PBH                                                     NOT CLAIMED;
Schanuel                                                NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_all_order_transition_closure.py
```

for the exact low-memory certificate.

