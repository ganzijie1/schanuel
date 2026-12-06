# The five-sheet target is a Bloch cycle, but finite-field saturation has no p-torsion

The correct complex containing both modular orbits and the cusp is the
Bloch--Suslin complex, not an arbitrary rectangular augmentation.

## 1. Exact Bloch boundary

For a rational argument put
\[
 \partial[z]=z\wedge(1-z)\in\widetilde\Lambda^2\mathbb Q^\times. \tag{1}
\]
Consider the non-cusp part of the target element
\[
 \Xi=[1/3]-[2/3]+2[-1/2]-2[1/2].                    \tag{2}
\]
In the multiplicative basis `(-1,2,3)`, direct calculation gives
\[
 \partial\Xi=-2(-1\wedge2)+2(-1\wedge3).            \tag{3}
\]
Since `-1` has order two, both terms in (3) vanish in the modified exterior
square.  Hence
\[
 \boxed{\partial\Xi=0.}                              \tag{4}
\]
The `2[1]` term is the degenerate cusp and has zero boundary by convention.
Thus the full five-sheet target is naturally a cycle in the extended
Bloch complex.  This explains simultaneously:

* the `S_3` cross-ratio orbits of Note 2322;
* the appearance of the cusp;
* why a rectangular two-term complex, rather than a square filter, is the
  correct algebraic architecture.

## 2. Finite-field saturation removes p-primary content

For an odd finite field, the saturated Bloch group is cyclic of order
\[
 |B(\mathbb F_p)|={p+1\over2}.                       \tag{5}
\]
In particular,
\[
 B(\mathbb F_p)[p]=0.                                \tag{6}
\]
Therefore the `p`-divisibility found in the Hasse and Hecke presentations
of Notes 2323--2325 cannot survive merely as `p`-torsion of the saturated
finite-field Bloch cycle.  If one passes all the way to Bloch homology, the
candidate `p`-factor is forced to disappear.

This gives a conceptual explanation of the primitive-neutrality in Note
2326.  The modular cancellation lives in an **unsaturated integral
presentation**; saturation kills its `p`-primary part because the resulting
homology has order prime to `p`.

## 3. Revised determinant target

A successful rectangular Hecke--Ferrers construction cannot be just a
presentation matrix for `B(F_p)`.  It must retain a controlled lattice index
before saturation, and the evaluated target determinant must see a larger
index than its affine coefficient.  Equivalently, the desired content is a
Bockstein/Fitting-ideal phenomenon in the integral Bloch complex, not torsion
in its finite-field homology.

This sharply narrows the next computation: construct the integral boundary
matrix for the two orbit blocks and cusp, take its Smith/Fitting invariants
before saturation, and test whether the target cycle (2) occupies a deeper
`p`-adic filtration than generic cycles for `p=7,11 mod 24`.

Checker: `tools/check-note2327-five-sheet-bloch-boundary.py`.

