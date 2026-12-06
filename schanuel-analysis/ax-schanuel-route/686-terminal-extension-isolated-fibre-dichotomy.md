# Terminal relative extension: deforming versus isolated fibre

## Setup

Let `F_b=Qbar(b,exp(b))` be the lower-arity exponential field and suppose a
one-dimensional terminal defect is represented by

    c in F_b^alg,   exp(c) in F_b^alg,
    c Q-linearly new modulo F_b+ker(exp).

Let `V` be the algebraic locus of `(c,exp(c))` over `F_b`.  The terminal
condition says that both coordinates of the selected graph point are algebraic
over `F_b`, while the logarithmic coordinate is still Q-linearly new modulo
the lower-arity field and the exponential kernel.

## Deformation dichotomy

There are two possibilities.

1. **Nontrivial deformation.**  The selected point lies on a positive-
   dimensional algebraic subvariety `C subset V` whose analytic lift has
   nonconstant logarithmic coordinate.  Applying Ax--Schanuel to the lift
   gives the expected dimension increase.  Since the terminal defect predicts
   zero relative transcendence degree, this is impossible unless `C` is
   contained in a proper rational character coset.  That coset lowers the
   relative arity and is handled by the kernel-aware induction of Note 684.

2. **Isolated fibre.**  No such `C` exists.  The graph intersection at the
   selected branch is isolated over the lower-arity field.  Functional
   Ax--Schanuel has no derivative direction in which to act, so the remaining
   obstruction is purely arithmetic: prove that an isolated point cannot have
   both coordinates algebraic over `F_b` while its logarithm remains
   Q-linearly new modulo `F_b+ker(exp)`.

Thus every minimal counterexample can be reduced either to lower relative
arity or to an isolated fixed-fibre logarithm extension.

## Relation to the pointed closure construction

The differential-ideal closure of Notes 672--676 detects the first case: a
nontrivial deformation supplies the required finite radial derivatives and
creates an `R`-stable variety through the selected point.  In the isolated
case those derivatives vanish only along the zero-dimensional fibre, so a
period-torsor or arithmetic AJR certificate is genuinely necessary.

## Exact terminal target

The unresolved statement can now be stated independently of the higher-
dimensional geometry:

    For every finitely generated exponential field F and every c in C,
    if c and exp(c) are algebraic over F and c is Q-linearly new modulo
    F+ker(exp), then this configuration is impossible.

This is the one-dimensional kernel-relative Schanuel assertion identified in
Note 685.

## Status

`PROVED REDUCTION`: non-isolated terminal extensions are controlled by
Ax--Schanuel and lower relative arity.

`OPEN`: arithmetic exclusion of isolated terminal logarithm extensions.
