# Multiplicity forests and the pointed boundary

## 1. Imported multiplicity results

Gabrielov bounds the order of a polynomial on a nonsingular trajectory of
a polynomial vector field using Milnor fibres of the successive Lie
derivatives. In ambient dimension `n`, the general bound has polynomial
degree growth of order up to `d^(2n)`.

Binyamini's multiplicity forest replaces this by algebraic cycles obtained
from successive Rolle-type intersections. Under Nesterenko's `D`-property,
the pure-degree estimate has the sharp degree order `d^n`; its toric form
is bounded by the volume of an explicitly enlarged Newton polytope.

The particularly relevant qualitative lemma is:

```text
if V is not contained in a proper R-invariant variety,
then a minimal-degree polynomial in I(V) has uniformly bounded
generic R-contact with V.                               (1.1)
```

Equivalently, sufficiently persistent generic contact forces the
multiplicity forest to terminate in an invariant algebraic variety.

## 2. Application to the radial field

For the radial field of notes 182--184, (1.1) confirms that a terminal
class surviving arbitrarily many radial derivatives must have invariant
algebraic support. This supports the conormal/spectral interpretation in
note 184 and supplies an existing cycle construction for that support.

However, the invariant leaf supplied by the forest need not have dimension
at most `m`. The natural radial envelope `E_R(W)` has dimension at least
`m+1` by Ax--Schanuel and contains the identity by Proposition 3.2 of note
183. The multiplicity forest is therefore allowed to terminate precisely
on the critical support that does not separate the anchor.

## 3. Quantitative mismatch

The ambient additive--toric space has dimension `2m`. A general trajectory
multiplicity bound for a source Newton box is controlled by a volume of
order comparable to the full box dimension, while the radial construction
uses

```text
T=L N^beta,       0<beta<1.                     (3.1)
```

This is far below a generic `L^(m+1)` or `L^(2m)` trajectory bound. The
strict surplus in note 182 comes instead from imposing the same contact
identically on the defect-one variety `W` at many dilation centers. A
single-point multiplicity theorem discards exactly this relative Hilbert
gain.

### BARRIER 3.1 -- ORDINARY D-PROPERTY IS INSUFFICIENT

The Gabrielov--Binyamini estimates do not imply the pointed finite
differential-envelope target because:

1. their input is a polynomial on one or finitely many trajectories, not
   a large linear system vanishing along the full positive-dimensional
   supports `[k]W`;
2. their invariant terminal variety may be the natural
   identity-containing envelope of dimension at least `m+1`;
3. they do not retain the integral evaluation class `e_o` or the height of
   the first terminal boundary coefficient.

## 4. Usable refinement target

The appropriate import is the **cycle forest construction**, not its final
scalar multiplicity bound. Apply it to the coherent dual identity (1.3) of
note 184 while retaining:

```text
the mixed Hilbert class of W,
the direct-sum label k,
the zero-mode evaluation class e_o,
and the divided-power integral lattice.         (4.1)
```

The desired relative forest must show that a terminal branch either has
base dimension at most `m` (hence is excluded by note 183) or reaches the
natural `m+1`-dimensional envelope with a primitive first boundary class.
Bounding the height of that primitive class is exactly outcome 3 of notes
183--184.

This is narrower than inventing a new multiplicity theorem from scratch:
the geometric cycle recursion already exists. The missing ingredient is a
pointed, arithmetic, coherent-family version preserving (4.1).

