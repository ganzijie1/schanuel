# Filtered leading-class survival

## Theorem

Let C be a finite filtered chain complex over a field K, with

    0 = F[-1] C_i subset F[0] C_i subset ... subset F[N] C_i = C_i,
    d(F[q] C_i) subset F[q] C_(i-1).

Assume that the differential is strict:

    d(C_i) intersect F[q] C_(i-1) = d(F[q] C_i)

for every q. Write gr C for the associated-graded complex. If x is a cycle
in F[q] C_i, not in F[q-1] C_i, and its leading class in gr[q] C_i is not a
boundary in gr C, then x is not a boundary in C.

### Proof

Suppose x = d y. Strictness gives a representative y_q in F[q] C_(i+1)
with d y_q = x. Passing to the degree-q associated-graded piece gives

    leading(x) = gr(d)(leading(y_q)),

contrary to the assumption that the leading class is not a graded boundary.

The strictness hypothesis is essential. A differential may preserve a
filtration while sending a high-filtration vector to a lower-filtration
vector; in that case a non-boundary on the associated graded can become a
boundary in the original complex.

## Application to the cone symbol

Let C be the centered Stirling boundary complex and S the quadratic-cone
symbol complex. Suppose there is a filtration-preserving chain map

    Phi : C -> S

whose associated graded map is an isomorphism on the last nonsaturated block,
whose differential is strict for this filtration, and whose leading
differential on that block is

    Sym^b  --ru-->  Sym^(b+2).

The two quotient classes represented by r^(b+2) and u^(b+2) in Note 641 are
then not boundaries in the lifted complex. The lower and upper classes are
exchanged by Gorenstein reflection.

This is the exact symbol-to-geometry implication needed in the Ax--Schanuel
route. It is deliberately weaker than the false claim that the raw central
Taylor matrix is Casimir-invariant: comparison is made only after cone/Koszul
homology and on the associated-graded quotient.

## Remaining hypotheses

The lemma is unconditional. To apply it to the actual centered Stirling
complex one still has to:

1. construct the filtered chain map, including lower-tail coupling terms;
2. prove strictness and prove that its leading map is multiplication by ru on
   every collision block;
3. separate the pointed arithmetic anchor from the surviving extremal class.

Items 1--2 are the global symbol-comparison part of Note 640. Item 3 is the
arithmetic jet-realization part and cannot be inferred from Ax--Schanuel
alone.

## Status

THEOREM: leading-class survival for finite strict filtered complexes.

TARGET: centered-Stirling filtered chain map and pointed arithmetic
separation.
