# Finite theta levels cannot select the zero branch

## 1. Translation law

Let `Theta(z)` be a theta section on a polarized complex torus with period
lattice `Lambda`.  For every `lambda in Lambda`,

`Theta(z+lambda)=chi(lambda,z) Theta(z)`,

where `chi` is nowhere zero.  Hence the theta divisor is invariant under
period translation.  A zero condition `Theta(R)=0` therefore detects the
class of `R` modulo `Lambda`, not the selected lift `R=0`.

In the matched cylinder the branch translation is

`R -> R + tau (V wedge m)`,  `tau=2 pi i`.

If these shifts lie in `Lambda`, every branch has the same theta-divisor
membership.  If they do not lie in `Lambda`, the theta section is not a
single-valued object on the original Kummer quotient; a branch-labelled
cover is required.

## 2. Finite level and characteristics

Passing to level `N` replaces `Lambda` by a finite-index sublattice or adds
a finite theta characteristic.  A branch shift then has a finite orbit of
characteristics.  Taking the finite norm over that orbit produces a
single-valued section, but its zero divisor is the union

`Theta(R + k Delta)=0`,  `k=0,...,N-1`,

where `Delta=tau(V wedge m)` (with the corresponding finite-level
normalization).  The norm therefore records a finite congruence class of the
branch, not the equation `R=0` itself.

Increasing `N` only refines the congruence.  No finite `N` removes all
nonzero translates unless an independent arithmetic statement already says
that the selected period lies in one prescribed characteristic.  An inverse
level tower is a pro-etale branch framing, not a finite number-field
comparison point and not a bounded-complexity Pila--Zannier input.

## 3. Why theta multiplicity does not help

Suppose a theta lift has contact order `d` at `R=0`.  After a branch shift,
the same order `d` occurs at the translated divisor `R=-k Delta`.  A product
of levels multiplies these orbit-wide factors.  Primitive saturation removes
the common translated divisor and leaves either the original simple factor or
a Rees power; it does not create a branch-invariant section whose first Tate
jet vanishes at only `R=0`.

This is the theta version of the Kummer first-jet obstruction in Note 619.
The extra multiplicity is analytic contact, not an arithmetic vanishing
certificate.

## 4. Arithmetic consequence

For an `AJR_N` realization, a theta section would need all of the following:

- a number-field polarization and a finite-level integral lattice;
- a specified characteristic selecting the complex branch;
- a comparison theorem identifying that characteristic with `R=0`;
- arithmetic divisibility of the resulting finite jets.

The first item is standard in a genuine abelian period family.  The second
and third are absent for `R=f(C-cA)`: the branch shift contains `2 pi i` and
the selected `c=log(q)` is transcendental.  Therefore ordinary finite-level
theta norms cannot supply `AJR_N`.

## Status

`THEOREM`: finite theta translation and norm analysis under the stated theta
transformation law.

`BARRIER`: finite theta levels, characteristics, and multiplicity do not
select the exact residual branch or cancel its first Tate jet.

`TARGET`: a genuinely arithmetic theta/period family with a branch-selected
characteristic and a value-level comparison theorem.
