# Residual order-eight class: window, evaluation and owner propagation

Date: 2026-11-26

## Verdict

The terminal class

```text
e_q=e_(q+2,1,2) in C_0(q)/im(d_q)
```

has exact order eight, but it is **not** an order-eight class preserved by
identity through the window system.  Under `q->q+1`, its absolute label is
retained, while new source columns reduce its order to two:

```text
<e_q> = Z/8  ----->  <e_q in window q+1> = Z/2,
generator           |-> generator,                   (0.1)
kernel order = 4.
```

The new terminal label `e_(q+3,1,2)` then supplies the new order-eight class.
Thus the finite-owner DAG contains a moving terminal `Z/8` and retained
`Z/2` shadows; it does not contain one persistent `Z/8` owner.

The fourteen-term eightfold witness is compatible with the window chain map
and with evaluation.  In the next window it differs from four times an
explicit minimal twofold witness by a literal source cycle.

This boundary-saturation data does not generate a primitive section of the
actual-coordinate map `rho`.  The emitted coordinate projection `j0` is not
such a `rho`: it satisfies `j0 d=phi h`, not `j0 d=0`, and leaves an exact
order-three obstruction after passage to the emitted actual core with
differential `3 phi`.  More generally, a finite counterexample proves that
the same boundary saturation, primitive constant and evaluation can coexist
with either a primitive coordinate map or one of Smith type `(1,2)`.

## 1. Natural propagation of the fourteen-term witness

Let `v_q` be the translated fourteen-term vector from
`T4-MINIMAL-ODD-CORNER-INCIDENCE-AUDIT.md`, so

```text
d_q v_q = 8 e_q.                                     (1.1)
```

The labelled source transition sends every term of `v_q` to the same
absolute source label in window `q+1`.  Therefore

```text
d_(q+1) T_1(v_q)=8 T_0(e_q).                         (1.2)
```

This is the correct naturality statement.  It must not be confused with
`T_1(v_q)=v_(q+1)`: the latter bounds the new terminal label, while (1.2)
bounds the retained old label.

For a fully natural family, retain all absolute witnesses already introduced
and append one new translated witness at the right boundary.  The source and
target transition matrices then act by coordinate inclusion on the old
columns.  No moving-terminal identification is needed.

## 2. Exact order drop from eight to two

There is a fixed twenty-term vector `u` in the `q=2` packet with

```text
d_2 u = 2 e_(3,1,2).                                 (2.1)
```

Its coefficients are recorded in the checker.  Translating every source
degree by `q-1` gives, for every adjacent pair,

```text
d_(q+1) tau_(q-1)(u)=2 e_(q+2,1,2).                 (2.2)
```

The vector has fixed support 20 and fixed `l1` norm `649`.  On the other
hand, every production entry in the row `(q+2,1,2)` is even.  Reduction of
that coordinate row modulo two therefore annihilates the complete repaired
image and takes the displayed unit to one.  Equations (2.1)-(2.2) prove that
the retained class has exact order two.

If `T_1v_q` denotes the transported eightfold witness and `u_q` the twofold
witness, then

```text
d_(q+1)(T_1v_q-4u_q)=0.                              (2.3)
```

The checker verifies this literal source cycle.  Algebraically, (0.1) is the
quotient homomorphism `Z/8 -> Z/2`, with even residue classes forming its
order-four kernel.

## 3. Evaluation compatibility

The literal evaluation row is zero on every colour-one, jet-two coordinate:

```text
epsilon_(q+1) T_0(e_q)=0.                            (3.1)
```

Consequently both sides of (1.2) and (2.2) evaluate to zero.  Saturating the
distinguished direction changes neither the primitive constant nor the
retained evaluation consumer.  This establishes evaluation-kernel
compatibility, but it does not identify an actual coordinate lattice.

## 4. Smith-owner DAG

The relevant owners are distinct:

```text
D_sat(q) = B_q^sat/B_q                     boundary saturation;
I_rho(q) = L_q/rho_q(C_0(q))               coordinate-image defect.
```

The terminal order eight and its order-two image belong to `D_sat`.  Their
window arrow is (0.1).  They cannot be copied into `I_rho`, cancelled against
an unrelated factor two, or charged once as a persistent `Z/8` without an
explicit consumer map proving that identification.

Canonical saturation kills both source and image classes, so the induced
map on torsion-free `H_0` is zero-to-zero.  The nontrivial arrow (0.1) remains
the correct ledger for the removed torsion.

## 5. Why the emitted `j0` is not `rho`

On the canonical matched core the exact identity is

```text
j0 d_literal = phi h.                                (5.1)
```

It is nonzero.  The emitted actual core has differential `3 phi`.  For the
first common source column, `phi_0` contains a unit coordinate, hence

```text
phi_0 notin im(3 phi),       3 phi_0 in im(3 phi).   (5.2)
```

Thus the attempted projection to `coker(3 phi)` sends a literal boundary to
an exact order-three class.  It does not descend to literal `H_0`, and its
coordinate section cannot be interpreted as an `H_0` section of `rho`.
This is checked for `q=1,...,4`; the labelled first-column formula gives the
same unit-coordinate obstruction for every window.

The factor three in (5.2) belongs to the raw/actual core comparison.  It is
not the order eight in `D_sat`.

## 6. Strict section no-go from the available data

The failure is not merely absence of a chosen basis.  Consider

```text
C_1=Z --d--> C_0=Z<1,u,e>,       d(1)=8e,
epsilon(1)=1, epsilon(u)=epsilon(e)=0.
```

Both maps below kill the same boundary and preserve the same primitive
constant and evaluation:

```text
rho_good = diag(1,1,0): C_0 -> Z<1,u>,
rho_bad  = diag(1,2,0): C_0 -> Z<1,u>.
```

The first has an integral primitive section.  The second has Smith factors
`(1,2)` and no integral right inverse.  Their boundary-saturation owner is
identical (`Z/8`), while their coordinate-image owners differ.

Therefore no construction using only the fourteen-term witness, saturation,
constant, evaluation and window maps can force a primitive actual-coordinate
section.  One must additionally emit the real `rho`, prove rational kernel
exactness, and prove its image primitive in the externally fixed actual
coordinate lattice.

## Status

```text
fourteen-term witness window compatibility              PROVED;
evaluation-kernel compatibility                         PROVED;
old terminal order 8 drops to exact order 2             PROVED all q;
owner arrow Z/8 -> Z/2 with kernel order 4              PROVED;
emitted j0 supplies an H0 rho section                    DISPROVED;
boundary data alone forces primitive rho section         DISPROVED;
complete actual-coordinate rho and primitive section     OPEN;
CRC-1 / Gate I / Schanuel                                OPEN.
```

## Verification

Run

```text
python computations/t4_residual_eight_owner_propagation.py
```

It emits `T4_RESIDUAL_EIGHT_OWNER_PROPAGATION=PASS`.
