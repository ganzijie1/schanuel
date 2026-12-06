# Relative Philippon criteria see tangent sections, not transverse jets of zero

## 1. What a criterion on the Zariski closure quotients out

Let `X` be the arithmetic Zariski closure of a point `theta`.  A relative
algebraic-independence criterion works with nonzero sections of line
bundles on `X`, equivalently with ambient polynomials modulo `I(X)`.  If

\[
                         P|_X=0,                         \tag{1.1}
\]

then `P` is the zero section and supplies no small nonzero value.  The
exact algebraic relations of `theta` define the base variety; they do not
count as auxiliary approximations to its generic point.

Derivative versions do not change this for tangent differentiation.  A
derivation of `K(X)` preserves the ideal sheaf and therefore sends the zero
class to zero.  Existing criteria using derivatives of global sections use
derivations tangent to `X`.

## 2. A transverse derivative does not descend to the quotient

The smallest model is

\[
 R=K[q,x],\qquad I=(x-q),\qquad X=V(I).                 \tag{2.1}
\]

The joint function `H=x-q` is zero in `R/I`.  The tangent derivation

\[
                         \partial_q+\partial_x           \tag{2.2}
\]

preserves `I` and kills `H`.  The transverse derivative `partial_x`
satisfies

\[
                         \partial_xH=1,                  \tag{2.3}
\]

but it does not preserve `I`; hence it is not a derivation of `R/I`.
Replacing `H` by another representative of the same zero class can change
its transverse derivative.  What survives intrinsically is the conormal
class

\[
                         [H]\in I/I^2,                  \tag{2.4}
\]

not a scalar function on `X`.

## 3. Application to the joint auxiliary

The Pluecker construction of Note 1380 gives a `K`-defined joint function
`H(q,x)` with high leaf-jet vanishing on the diagonal `x=q`, for every
`q in V`.  Therefore

\[
                         H|_{\Delta_V}=0.                \tag{3.1}
\]

As a section on the arithmetic variety `Delta_V`, it is identically zero.
Its first nonzero leaf derivative is transverse to that diagonal.  It is a
section of a graded conormal/principal-parts bundle, schematically

\[
  [H]_T\in
  I_{\Delta_V}^T/I_{\Delta_V}^{T+1},                    \tag{3.2}
\]

rather than a nonzero scalar section in the coordinate ring of `V`.

The adjugate coordinates of Note 1409 solve the geometric normal-bundle
problem: they trivialize the leaf-normal directions up to the common
factor `Delta`.  But contracting (3.2) with this frame produces a regular
function evaluated at the generic transcendental point.  Exact high
vanishing gives no automatic upper bound making that first nonzero
coefficient arithmetically small.

## 4. Consequence for the proposed relative route

The usual move "work relative to `V` and allow the parameter equations to
vanish exactly" is legitimate only for removing known algebraic
relations.  It does not turn a transverse jet of an identically zero joint
section into a Philippon auxiliary value.

A successful relative theorem would need genuinely additional input of
one of these forms:

1. an arithmetic slope criterion for the conormal jet bundle in (3.2),
   including an archimedean small norm and a nonzero integral lattice
   class;
2. a controlled displacement off the diagonal that turns the transverse
   order `T` into a nonzero small value without paying the transverse
   approximation loss of Note 1392;
3. a `K`-defined contraction whose resulting scalar section is both
   nonzero modulo `I(V)` and quantitatively small at `p`.

None follows from the complete spatial border alone.  Thus Note 1409
closes qualitative geometric isolation but does not close the arithmetic
small-value gate.

## 5. Literature boundary

Philippon's criterion is formulated through sizes of nonzero homogeneous
ideals and their values at the point; see
[Philippon, *Criteres pour l'independance algebrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0/).
Derivative refinements on an arithmetic variety use derivations of its
function field and require a section nonzero on the relevant subvariety;
see Massold,
[*Diophantine Approximation on varieties V: Algebraic independence
criteria*](https://arxiv.org/abs/1001.1534).
These frameworks support the quotient/tangent distinction above; they do
not provide a ready-made criterion for a transverse conormal jet of the
zero section.

## 6. Verification

`tools/check-tangent-versus-transverse-jet.py` verifies that tangent
derivations preserve the diagonal ideal and annihilate its zero class,
whereas transverse differentiation does not descend and can distinguish
different representatives of the same quotient class.
