# Actual finite coupling extraction audit

Date: 2026-11-26

## 1. Verdict

The three current finite suppliers do **not** determine a nonzero
post-common-bulk extension block in one actual basis.

This is an object-level obstruction, not a failed linear solve.  Reconstructing
the emitted `144 x 1164` endpoint and cutting it in its documented basis gives

```text
P: 16 x 108,       C: 16 x 1056,       R: 128 x 1056,
C=0.
```

That zero is genuinely the block in the split four-face prototype.  It is not
the requested general coupling and is not used below as a substitute for one.
The literal source repair supplies nonzero mapping-cone attachments, but 38 of
its source labels on each face are absent from the actual 108-column raw source.
The global-resolution supplier explicitly stops before emitting `C_N`.

Therefore no honest nonzero `C_N`, its Hom-complex class, or its killing
exponent can be extracted uniquely from the supplied data.  Claiming otherwise
would choose an unrecorded identification of bases.

## 2. What can be computed exactly

For the endpoint actually emitted by
`t4_actual_labelled_multigenerator_four_face.py`, the complete answer is

```text
[C]=0 in Hom/(P Hom + Hom R),
C induces zero on surviving Hasse homology,
lambda_raw C + lambda_ext R=0,
minimum positive killing exponent d=1,
minimum solution norm=0.
```

These facts describe only the split finite prototype.  They do not provide the
nonzero coupling demanded by the all-window comparison.

The nonzero `returned_face_matrix` is also real incidence, but it has the wrong
type.  At `q_left=1,q_right=2` it maps newly added **production source labels**
back to old-window production source labels (the forward collar is among these
targets).  The desired endpoint block maps

```text
X_ext (1056 totalized source cells) -> Y_raw (16 production target rows).
```

Its dimensions and basis keys therefore cannot be identified with `C_N`.

## 3. Nonuniqueness certificate

Even fixing the emitted `P`, `R`, and evaluation rows does not recover a
coupling.  Choose a raw row on which `lambda_raw` vanishes and a nonzero row of
`R`.  Let `Y` have one unit entry joining those rows and put

```text
C_alt=Y R.
```

Then `C_alt` is nonzero, satisfies the same evaluation constraint, and has

```text
[C_alt]=0,
d_min=1,
||Y||_1=1
```

for both entrywise and maximum-column one-norms.  This is deliberately **not**
claimed to be the actual coupling.  Together with the emitted `C=0`, it proves
that `P,R,lambda` alone underdetermine `C`; the missing incidence cannot be
reconstructed from Smith data or evaluation compatibility.

There is a stronger ambiguity.  The emitted `R` has literal zero source
columns, while `coker(P) tensor Q` has dimension two.  The checker selects an
evaluation-zero raw unit vector outside `im_Q(P)` and sends one zero `R` column
to it.  The resulting `C_inf` satisfies the evaluation constraint, but on
homology it sends a class in `ker(R)` to a nonzero class in `coker(P)`.  Hence

```text
[C_inf] has infinite order;
there is no positive d with d C_inf=P X+Y R.
```

Again `C_inf` is a nonuniqueness witness, not an actual coupling.  The three
compatible choices `C=0`, `C_alt`, and `C_inf` show that the present fields do
not even decide whether the desired Hom class is zero, finite torsion, or has
infinite order.

## 4. Exact missing incidence fields

A supplier capable of emitting the requested packet must add all of:

1. the surviving `T0` and `T1` based labels after literal common-bulk
   cancellation;
2. the coordinate maps `i_raw,i_E,p_raw,p_E` in those same bases;
3. every entry of the differential, including the recursive lower-order lift
   through the chosen relation resolution;
4. a typed chain comparison placing the 38 repaired high-mode/high-order
   literal labels into actual resolution/four-face cells, or a proof that a
   different repair replaces them;
5. `lambda_ext` and the source augmentation after that same cancellation;
6. the adjacent-degree differentials needed to check that `C_N` is a Hom
   cocycle and to compute its action on surviving Hasse homology.

With these fields the block is generated without choice by

```text
P_N=p_raw d i_raw,
C_N=p_raw d i_E,
R_N=p_E d i_E.
```

The Hom class is then decided by the integral equation

```text
d C_N=P_N X+Y R_N,
```

and the least positive `d` is the order of `[C_N]` in the corresponding
finitely generated Hom-complex quotient.  Until the six fields above exist,
that order and the minimum norm of `(X,Y)` are mathematically undetermined.

The machine-readable input contract is
`computations/t4_actual_coupling_incidence_schema.json`.  Every required
incidence field is presently `null`; this is intentional.  A later supplier
must fill literal based labels and sparse entries, not only dimensions or Smith
invariants.  The schema also records three forbidden substitutions: the split
prototype zero block, the mistyped `12 x 6` Spencer return, and the 38 unembedded
literal labels.

## 5. Checker

`computations/t4_actual_coupling_extraction_audit.py` reconstructs the actual
block cut, verifies its zero coupling, checks the type mismatch of the genuine
Spencer return, counts the 38 absent literal labels on both faces, and emits the
nonzero compatible boundary certificate.  It reports
`actual_nonzero_C_uniquely_determined=False`; it never promotes the constructed
boundary to an actual coupling.
