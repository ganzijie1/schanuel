# RH full-corpus semantic census, batch 15: character lift and Rallis line

Date: 2026-11-26

## Scope

This batch reads two modules in `src/New/OneLift/HeckeValues`:

```text
CharacterLift.lean       818
CharacterLiftNorm.lean   600
```

The batch contains 1,418 physical UTF-8/LF lines.  Cumulative coverage is
`82/803` modules and `48,332/477,124` lines.  Hence `full_census=false`; Gate
I and Schanuel remain open.

## 1. The analytic line is defined by an actual character kernel

`CharacterLift.lean` packages chosen and twist places, row lengths and a
genuine adelic `U(1)` character in `LValueData`.  Its `kernelForm(g)` is a
theta kernel on the definite target, and `trivialLift` is the weighted class
sum of these kernels over the source line.

The key same-object identity is
`normalizedDescent_eq_inner_kernelForm`: normalized descent of a target form
is its inner product with the very kernel used to define the lift.
`inner_trivialLift` then writes pairing with the lift as the class sum of
that descent.  Thus the period functional, adjoint and selected line are not
independent constructions.

The module also proves the correct Hecke polynomial annihilation and tracks
Galois conjugation through `map_trivialLift`.  This makes the line suitable
for product-formula height estimates.

## 2. Rallis identifies the norm with explicit Hecke data

`CharacterLiftNorm.lean` relates the normalized lift used in the arithmetic
argument to the theta lift of the constant source form.  It proves the lift
has the declared Hecke polynomial and verifies the sharp block datum.

`inner_thetaLift_constForm_self` applies the Rallis inner product formula to
the same theta kernel.  After explicit level, stabilizer, Fock-pairing and
Euler factors, `inner_trivialLift_self_eq_L` identifies the squared norm with
a partial Hecke `L`-value and concrete nonzero factors.  The separate lemma
`eulerProd_placeSign_ne_zero` records nonvanishing of the Euler product in
the required range.

This is the analytic source of the nonzero line.  It depends on a genuine
character, sharp local datum, even stable rank and the exact theta lift; it
cannot be inferred from a finite permutation or positive matrix alone.

## 3. Transfer to Common--Roy

The current finite objects suggest `RoyCharacterLiftLine`:

```text
realize the exponential labels as values of one actual adelic character;
construct a theta kernel whose finite datum factors through PeriodFinite;
identify normalized descent with inner product against that same kernel;
show its selected line agrees with the finite comparison projection;
track all Galois conjugates and both Smith ledgers;
prove a sharp local datum and a nonzero Rallis norm formula.
```

Only the finite carrier, integral comparison projection and graph projection
are currently available.  No actual adelic character realizes a general
tuple `(a_i,t_i)` with `exp(t_i)=a_i`, and no theta kernel factors through the
finite `PeriodFinite` map.  Hence the analytic coupling and label-preserving
OM-4 bridge remain open.

## 4. Supplier boundary

```text
RH DESCENT = INNER PRODUCT WITH DEFINING KERNEL            CLOSED
RH CHARACTER-LIFT GALOIS COMPATIBILITY                     CLOSED
RH SAME-LINE RALLIS NORM FORMULA                            CLOSED
RH EXPLICIT EULER-PRODUCT NONVANISHING                      CLOSED
COMMONROY RoyCharacterLiftLine                              OPEN
COMMONROY LABEL-PRESERVING ADELIC CHARACTER/KERNEL          OPEN
G1 / CRC-1 / GATE I / SCHANUEL                              OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_character_lift_rallis_census_batch15.py
```
