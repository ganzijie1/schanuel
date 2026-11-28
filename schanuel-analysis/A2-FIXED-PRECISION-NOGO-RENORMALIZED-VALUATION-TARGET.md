# A=2, z=1: fixed-precision no-go and renormalized valuation target

Date: 2026-11-27

## 1. Abstract obstruction

Let `R_p=F_2[q]/(q^p)`, let `T` be an `R_p`-linear transition, and let
`ell` be an `R_p`-linear output.  Suppose along one return orbit

```text
T x=q^delta x,       ell(x)=q^v u,
delta>0,             u a unit modulo q.                 (1.1)
```

Then for every `j>=0`,

```text
ell(T^j x)=q^(v+j delta)u mod q^p.                      (1.2)
```

Consequently the fixed-precision output is zero as soon as

```text
j >= ceil((p-v)/delta).                                (1.3)
```

This is not evidence that the underlying determinant vanishes.  It proves
that a fixed truncated coefficient ring cannot certify all-order
nonvanishing on an orbit with positive valuation drift.

## 2. The audited residue-two instance

For the 133-state precision-five return in residue two,

```text
p=5,       delta=1,       v=4,
T_2 x_14^(5)=q x_14^(5),
ell_2(x_14^(5))=q^4.                                   (2.1)
```

Formula (1.3) gives `j=1`.  This is exactly the checked disappearance of the
first returned output `H_22 mod q^5`.  Raising only the cutoff to a fixed
`p` cannot be an all-order proof if the positive drift persists: it merely
moves the disappearance time to at most `p-v` returns.

The statement is conditional beyond precision five.  The current data prove
the drift at `p=5`; they do not yet prove a compatible full `q`-adic
eigenrelation or the same drift at every precision.

## 3. Correct replacement object

The next state must retain valuation separately from its leading unit.  For
an exact or sufficiently deep state `x_j`, put

```text
nu_j=min_s ord_q x_j[s],
y_j=q^(-nu_j)x_j,
delta_j=nu_(j+1)-nu_j.                                 (3.1)
```

The required successor is not another fixed binary lift.  It is a
`RenormalizedBoundaryReturn` consisting of

```text
1. a finite projective state for y_j mod q^w with some unit coordinate;
2. an integral valuation cocycle delta_j;
3. a normalized output q^(-omega_j) ell_j(x_j) with odd leading unit;
4. an exact recurrence for omega_j and compatibility with delta_j;
5. a proof that no omitted external state enters at or below the retained
   relative precision after renormalization.                         (3.2)
```

If these fields are periodic in `j mod 4`, nonvanishing follows from the
unit output while the unbounded absolute valuation is carried by the scalar
cocycle.  Division by `q` inside `R_p` is not used; the division occurs only
after the exact common valuation has been proved.

## 4. Relation to primitive content

`BinaryDoubleHasseStrictness` asks that the first nonzero coefficient of the
integer determinant remain odd.  An unbounded valuation is harmless for this
purpose.  What matters is the parity of the coefficient after removing the
true lowest `q`-power.  Thus (3.2) is aligned with
`TwoPrimaryPrimitiveContent`, whereas a fixed absolute window is not.

The minimal next computation is precision six only as a discriminator:

```text
does the residue-two state again acquire one common q factor,
and does its renormalized leading state/output repeat?                 (4.1)
```

A positive answer is evidence for the cocycle interface and must then be
proved structurally.  It is not by itself an all-order theorem.

## 5. Status

```text
fixed-precision vanishing-time lemma                    PROVED;
precision-five residue-two instance                     PROVED;
fixed precision five all-order strategy                 IMPOSSIBLE;
all fixed precisions for the actual orbit                CONDITIONAL ON DRIFT;
RenormalizedBoundaryReturn interface                    DEFINED;
full q-adic valuation cocycle                             OPEN;
renormalized leading-unit recurrence                      OPEN;
BinaryDoubleHasseStrictness                               OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_fixed_precision_nogo_renormalized_target.py
```

for the exact truncated-ring lemma and the audited precision-five instance.
