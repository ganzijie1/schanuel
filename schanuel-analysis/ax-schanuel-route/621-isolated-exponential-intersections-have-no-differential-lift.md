# Isolated exponential intersections have no differential lift

## 1. Tangent criterion

Let `W` be a `Qbar`-defined algebraic subvariety of
`Ga^n x Gm^n`, and let

`Gamma_exp = {(x,e^x)}`.

At a point `p=(a,e^a)`, the tangent space of the exponential graph is

`T_p Gamma_exp = {(v, diag(e^a)v): v in C^n}`.

If the intersection `W cap Gamma_exp` is isolated and transverse at `p`,
then

`T_p W intersection T_p Gamma_exp = 0`.

Any analytic or differential curve `gamma(t)` in `W cap Gamma_exp` with
`gamma(0)=p` has derivative in this intersection, hence `gamma'(0)=0`.
Repeated differentiation gives the same conclusion for every nonconstant
formal curve: there is no nontrivial differential lift through `p`.

## 2. Consequence for functional Ax--Schanuel

Functional Ax--Schanuel requires nonconstant functions satisfying the
exponential equations on a parameter domain.  To use it on a numerical
relation `p in W cap Gamma_exp`, one would need a nonconstant curve in that
intersection, or at least a formal differential lift preserving the defining
ideal of `W`.  The tangent criterion forbids this precisely in the minimal
defect-one situation, where the selected point is a simple isolated
intersection.

One may choose arbitrary functions `a_i(t)` with `a_i(0)=a_i`, but then
`(a(t),e^{a(t)})` leaves `W` immediately.  Functional Ax--Schanuel still
applies to this free graph, but the algebraic relation responsible for the
Schanuel defect has disappeared and cannot be specialized back from a single
zero.

Conversely, choosing a curve inside `W` without requiring its multiplicative
coordinates to be `e^{x(t)}` loses the exponential graph.  There is no
intermediate differential construction that preserves both conditions at a
transverse isolated point.

## 3. Ideal-theoretic form

Let `J=I(W)` and let `delta_v` denote the graph tangent derivation

`delta_v = sum_i v_i (partial_{x_i}+y_i partial_{y_i})`.

A formal differential lift inside `W` requires

`delta_v(J) subset J` at the point, equivalently
`delta_v f(p)=0` for every `f in J`.  For a transverse isolated intersection
the only such `v` is zero.  The Tate derivations
`2 pi i partial_{x_i}` used in finite-grid interpolation are different: they
fix the multiplicative coordinates and are transverse to the graph.

This separates the two derivative mechanisms:

- graph derivations are available only along a positive-dimensional
  exponential intersection, which the minimal counterexample lacks;
- Tate derivations generate the desired branch translations but are not
  tangent to the exponential graph, so Ax--Schanuel does not control their
  action on `J`.

## 4. Exact route implication

Any proof that claims to derive the finite Tate-jet identities from
functional Ax--Schanuel must first produce a nontrivial arithmetic
deformation of the isolated intersection.  The tangent criterion shows that
such a deformation is extra input, not a formal consequence of the
minimal-counterexample geometry.  Producing it is equivalent to the
branch-rigidified arithmetic period realization required by `AJR_N`.

## Status

`THEOREM`: the tangent and ideal-theoretic obstruction under isolated
transverse intersection.

`BARRIER`: arbitrary analytic interpolation cannot turn the numerical
selected point into a functional Ax--Schanuel instance.

`TARGET`: an arithmetic deformation/period family that is nontrivial despite
the isolated complex intersection and carries the finite Tate jets.
