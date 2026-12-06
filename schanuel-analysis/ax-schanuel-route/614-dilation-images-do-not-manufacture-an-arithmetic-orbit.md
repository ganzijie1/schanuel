# Dilation images do not manufacture an arithmetic orbit

## Setup

Let `W` be a minimal defect-one locus in `Ga^n x Gm^n`, and let
`p=(a,e^a)` be the selected exponential point.  For every positive integer
`N`,

`p_N=[N]p=(N a,e^{N a})` belongs to the changing algebraic variety `[N]W`.

The tempting idea is to use the family of multiples to create the fixed
algebraic family or Galois orbit required by a Pila--Zannier argument.  It
does not work without a new arithmetic orbit-propagation theorem.

## Finite common-relation lemma

Assume that a fixed algebraic set `Z` in the torus contains `e^{N a}` for
infinitely many `N`, and let `C` be the relevant irreducible toric image of
`W`.  Then `[N]C` is contained in a top-dimensional component of `Z` for each
such `N`.  Since `Z` has finitely many irreducible components, two different
integers `N != M` force `[N]C=[M]C`.  Minimality gives the no-repetition
property `[N]W != [M]W`; hence a fixed common relation can meet the dilation
packet only finitely often.

The same conclusion can be seen directly for a polynomial relation.  If
`P(X,Y)=sum_j p_j(X)Y^j` satisfies `P(Na,alpha^N)=0` for all sufficiently
large `N`, with `alpha=e^a` not a root of unity, then the exponential
polynomial has distinct characteristic roots `alpha^j`.  Linear independence
of such sequences (equivalently the Skolem--Mahler--Lech finite-difference
argument) forces every `p_j` to vanish.  Root-of-unity cases split into
periodic classes and are exactly the torsion/periodic degeneracies.

## Why intersections do not repair the defect

For `N != M`, the algebraic intersection `[N]W cap [M]W` has the expected
codimension at least two.  However a point in this intersection does not
usually lie on the exponential graph: an equality
`[N]w=[M]w'` leaves logarithmic lifts differing by deck periods and does not
imply that `w` or `w'` is an exponential point.  Thus the intersections give
finite algebraic packages, not a fixed family of selected exponential
points.

Projecting to the multiplicative coordinates loses the same information.
The sequence `alpha^N` is algebraic when `alpha` is algebraic, but its lift
`N log(alpha)` is transcendental unless one is in the torsion case.  An
interpolation determinant containing the additive coordinates therefore has
no fixed number-field norm or product-formula lower bound.  Keeping only the
`Y` columns sees at most the multiplicative orbit and cannot constrain the
missing logarithm.

## Period-torsor version

On a Kummer or period torsor, `[N]` sends a residual period `R` to `N R` and
the deck lattice to `N(2 pi i Z)`.  Consequently

`R_N=0 iff R=0`, and for any `M,N`, `M R_N-N R_M=0`.

All multiples lie on one rational line in the period coordinates.  They do
not add an independent period, a Galois orbit, or a height lower bound.  If
the residual is already transcendental, scalar multiplication does not make
it arithmetic; if the base point is algebraic, `[N]` can only decrease (not
force growth of) the field degree of the multiplicative coordinate.

## Consequence for the proof program

Dilation is useful only as an analytic recurrence or decay amplifier.  It
cannot replace the selected-fibre arithmetic specialization (APR), finite
Tate-jet stability, or a genuinely relative arithmetic normal-function
construction.  Any positive dilation route must first prove an additional
theorem that propagates one selected exponential zero into a fixed
number-field family with bounded complexity and growing Galois/height data;
that theorem is itself comparable in strength to the missing Schanuel
arithmetic step.

## Status

`BARRIER`: the no-repetition and finite-common-relation statements are
rigorous under the stated minimality hypotheses.  The required arithmetic
orbit-propagation theorem remains a `TARGET`.
