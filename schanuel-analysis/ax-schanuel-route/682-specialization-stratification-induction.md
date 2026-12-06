# Specialization stratification for the fixed-fibre period problem

## Proposed arithmetic-geometric lemma

Let `S` be a parameter variety for the logarithm motive and let `T -> S` be
its comparison torsor with analytic logarithm section.  For an irreducible
subvariety `B subset S`, write `d(B)` for the transcendence degree of its
coordinates of its generic point over `Qbar`.

Assume the following exceptional-stratification property:

    (ES) For every B, the locus where the selected period fibre has
         transcendence defect is contained in a finite union of translates
         of proper rational character subgroups of B.

Assume also that on the complement of these translates, the functional
Ax--Schanuel/period-torsor dimension estimate gives the expected lower bound.

Then Schanuel follows by induction on `dim B`:

1. For a generic point of `B`, the expected bound holds by the functional
   estimate and the torsor comparison.
2. If a selected point lies in a bad locus, (ES) places it in a proper rational
   character translate `B'` with `dim B'<dim B`.
3. The character relation removes at least one logarithmic coordinate.  The
   required inequality on `B'` is a lower-arity **kernel-relative** Schanuel
   inequality, as explained in Note 684.
4. Apply the relative induction hypothesis to `B'`.

The zero-dimensional base is Lindemann--Weierstrass.

## Why this is the right role for Ax--Schanuel

Ax--Schanuel naturally detects positive-dimensional exceptional intersections
with algebraic subgroups.  The proposed property (ES) asks that every
specialization defect be algebraized into precisely those exceptional
intersections.  It does not ask for arbitrary period values to be generic.

If (ES) holds, the affine-exception reduction of Note 673 supplies the
inductive step, while Notes 672--676 handle the non-exceptional pointed
branch by finite AJR.

## Exact missing theorem

The unresolved statement is not the dimension estimate itself but the
arithmetic algebraization of the bad specialization locus:

    a rational polynomial relation among the selected logarithms
    => the parameter lies on a proper rational character translate.

For a single fixed branch this is stronger than ordinary functional
Ax--Schanuel; it is a fixed-fibre Galois/period statement.  The conditional
countermodel in Note 609 shows why monodromy alone does not imply it.

## Status

`REDUCTION`: if exceptional specialization algebraizes into rational
character translates, induction plus Ax--Schanuel closes Schanuel.

`OPEN`: prove (ES) for the arithmetic period-torsor of arbitrary complex
parameters.
