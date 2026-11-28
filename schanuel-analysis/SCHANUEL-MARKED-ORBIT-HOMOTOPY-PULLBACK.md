# Marked orbit homotopy pullback

## 0. Purpose and novelty boundary

Homotopy pullbacks and determinant functors are standard homological
algebra.  The new proposed tool is their typed use for Schanuel: glue the
REMBT finite marked complex and the selected Roy analytic complex over the
same confluent scale-translation orbit complex, before either side is
collapsed to its current finite quotient.

Call the resulting package a **Marked Orbit Homotopy Pullback** (`MOHP`).
It is an interface and obstruction theorem, not yet an existence theorem and
not a proof of Schanuel.

## 1. Definition

Let `C_H`, `C_R`, and `C_O` be perfect based integral complexes:

```text
C_H  Hasse/REMBT edge complex with marked class e_H;
C_R  selected-coefficient Roy production complex;
C_O  confluent scale-translation orbit-jet complex.
```

Require literal chain maps under one object key

```text
f:C_H->C_O,       g:C_R->C_O.                           (1.1)
```

Define

```text
MOHP(f,g)=Cone(f-g:C_H direct-sum C_R -> C_O)[-1].       (1.2)
```

The long exact sequence contains

```text
H_n(MOHP) -> H_n(C_H) direct-sum H_n(C_R)
          --f_*-g_*--> H_n(C_O).                        (1.3)
```

Thus a finite mark `e_H` and an analytic Roy class `e_R` have a common lift
exactly when

```text
f_*(e_H)=g_*(e_R) in H_n(C_O).                          (1.4)
```

If a lift projects to nonzero `e_H`, it is nonzero.  No injection of the
finite Hasse quotient into a smaller Roy quotient is required.

## 2. Determinant ownership

The determinant functor applied to (1.2) gives the canonical based line

```text
det MOHP = det C_H tensor det C_R tensor (det C_O)^(-1). (2.1)
```

Consequently finite Smith cost, Roy metric cost, and the common orbit
comparison are carried by one primitive determinant line.  The orbit term
is subtracted once; it may not be charged separately on the Hasse and Roy
sides.  Equation (2.1) is the appropriate owner for `RE-5`--`RE-7` if the
maps (1.1) and analytic estimates are actually supplied.

## 3. Why exponent mismatch is not a categorical obstruction

The finite group pullback

```text
P=(Z/16) x_(Z/2) (Z/4)
```

using reduction modulo two has order

```text
|P|=16*4/2=32.                                         (3.1)
```

It contains `(1,1)`, of order `16`, and both projections have the declared
nonzero common mod-two image.  Hence a `Z/4` Roy quotient cannot receive a
strict `Z/16` injection, but it can participate in a nontrivially coupled
pullback which retains the order-16 Hasse mark.  This toy model justifies
the architecture; it does not identify the actual orbit maps.

## 4. Coupling conditions preventing an artificial direct sum

An MOHP is admissible for Schanuel only if:

```text
MH-1  f and g are emitted from the same selected Roy coefficient vector;
MH-2  C_O is the actual scale-translation orbit-jet complex;
MH-3  f_*(e_H)=g_*(e_R) is proved, not imposed by a post-hoc basis change;
MH-4  the common image is nonzero at the marked specialization;
MH-5  the Roy evaluation and metric factor through the displayed g;
MH-6  saturation, Tor, and determinant lines use the based maps (1.1);
MH-7  the confluent projector denominator is charged once through (2.1);
MH-8  the selected complex embedding and logarithm branch remain fields.
```

If `C_O=0`, or if both maps are replaced by zero after the objects are
chosen, (1.2) degenerates to an artificial direct sum and is rejected.

## 5. Interaction with the spectral bridge

The confluent scale-translation construction supplies the proposed shape of
`C_O`: its orbit step has generalized eigenvalues `2^j`, Hermite projectors
recover `W`-degree blocks, and block logarithms recover pure `Z` lowering.
Theta multiplicity must supply the actual generalized-eigen jets.  The MOHP
then asks for the exact remaining maps:

```text
Hasse edge --f--> confluent orbit jets <--g-- selected Roy production.
```

This moves the missing same-object square to the prequotient level where the
order-16 mark has not been destroyed.  It does not manufacture `f`, `g`, or
theta jets.

```text
MARKED_ORBIT_HOMOTOPY_PULLBACK_DEFINED: TRUE
COMMON_MARK_LIFT_IFF_ORBIT_IMAGES_AGREE: PROVED
MOHP_DETERMINANT_LINE_FORMULA: PROVED
Z16_Z4_OVER_Z2_COUPLED_PULLBACK_RETAINS_ORDER16: TRUE
ACTUAL_HASSE_TO_ORBIT_MAP_f: OPEN
ACTUAL_ROY_TO_ORBIT_MAP_g: OPEN
NONZERO_COMMON_ANALYTIC_MARK: OPEN
SCHANUEL_PROVED: FALSE
```
