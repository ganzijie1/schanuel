# Formal linearization exists affine-locally but has no intrinsic height

## 1. What a splitting must mean

Let `i:V -> X` be a regular embedding over a characteristic-zero field
`K`, with ideal `I` and conormal bundle `E=I/I^2`.  Regularity gives the
canonical graded isomorphism

\[
       \operatorname{gr}_I\mathcal O_X
       \simeq \operatorname{Sym}_{\mathcal O_V}E.           \tag{1.1}
\]

There is generally no literal canonical algebra map from the right side
back into `O_X^hat`.  A **formal linearization** is a filtered continuous
isomorphism, inducing (1.1),

\[
 \widehat{\operatorname{Sym}}_{\mathcal O_V}E
       \xrightarrow{\sim}\widehat{\mathcal O}_{X,V}.        \tag{1.2}
\]

For the right side to be an `O_V`-algebra one must first choose a formal
retraction `X_V^hat -> V`, equivalently a compatible system of algebra
sections

\[
 \mathcal O_V\longrightarrow\mathcal O_X/I^m.              \tag{1.3}
\]

Thus (1.2) contains two choices: a horizontal retraction and lifts of the
normal generators.  The associated graded algebra remembers neither.

## 2. The first global obstruction is already nonzero

The first infinitesimal neighbourhood is the square-zero extension

\[
 0\longrightarrow E\longrightarrow\mathcal O_X/I^2
  \longrightarrow\mathcal O_V\longrightarrow0.             \tag{2.1}
\]

Its algebra-splitting obstruction is the class

\[
 \kappa_{V/X}\in
 \operatorname{Ext}^1_{\mathcal O_V}(\Omega_V,E),           \tag{2.2}
\]

represented by the conormal sequence

\[
 0\longrightarrow E\longrightarrow\Omega_X|_V
  \longrightarrow\Omega_V\longrightarrow0.                 \tag{2.3}
\]

Equivalently, its dual is the extension class of
`0 -> T_V -> T_X|_V -> N_(V/X) -> 0`.  If (2.2) is nonzero, not even the
first formal retraction exists, so (1.2) is impossible.

A concrete example is a smooth conic `C` in `P^2`.  Under
`C=P^1`, the normal bundle is `O(4)`.  Pulling back the Euler sequence and
using the conic basis `s^2,st,t^2` gives

\[
             T_{P^2}|_C\simeq O(3)\oplus O(3).              \tag{2.4}
\]

Indeed, after twisting by `O(-4)`, the relevant dual cohomology map is the
isomorphism `K^3 -> H^0(O(2))` with basis `s^2,st,t^2`; hence
`H^0(T_(P^2)|_C(-4))=0`, which forces the balanced splitting (2.4).
If the tangent sequence split, the middle term would instead be
`O(2) direct-sum O(4)`, a contradiction.  Therefore the conic has no
first-order retraction and its formal neighbourhood is not its formally
completed normal bundle.

## 3. Higher obstruction classes and connections

Suppose the first retraction has been chosen.  Extending an order-`m`
linearization to order `m+1` is a Cech lifting problem.  The changes of
local lifts are filtration-increasing derivations.  Their horizontal and
vertical leading pieces lie respectively in

\[
 T_V\otimes\operatorname{Sym}^{m+1}E,
 \qquad
 N_{V/X}\otimes\operatorname{Sym}^{m+1}E,                  \tag{3.1}
\]

up to the harmless shift of index caused by whether the zeroth or first
neighbourhood is called order zero.  Consequently the successive
obstructions are Cech `H^1` classes in these sheaves, and when they vanish
the choices form torsors under their `H^0` spaces.  This explains both the
existence obstructions and the large nonuniqueness.

The Atiyah class is the diagonal version of the same phenomenon.  For the
diagonal `V -> V times V`, a projection supplies a retraction, but a
filtered identification of its jet algebra with
`completed Sym(Omega_V)` is a formal exponential map.  Its quadratic term
is connection data; the obstruction to a global algebraic or holomorphic
connection is the Atiyah class.  For a general embedding, (2.2), the
Atiyah classes of the tangent and normal data, and the higher analogues in
(3.1) organize the failure of formal linearization.  They should not be
collapsed into a single universal "second fundamental form": a second
fundamental form is a representative obtained after choosing a splitting
or connection, while (2.2) is the choice-independent obstruction class.

## 4. Affine smooth `K`-algebras always admit a noncanonical splitting

There is a sharp positive result in the setting actually used around the
generic point of Note 1379.  Let `B` be a noetherian `K`-algebra, let
`I subset B`, set `A=B/I`, and assume

1. `A` is a smooth affine `K`-algebra; and
2. `I` is a regular ideal, so `E=I/I^2` is finite projective over `A` and
   `gr_I B=Sym_A(E)`.

Then there exists a filtered `A`-algebra isomorphism

\[
             \widehat B_I\simeq\widehat{\operatorname{Sym}}_A E. \tag{4.1}
\]

Here is a direct proof.  Smoothness makes `A` formally smooth over `K`.
Starting from `A=B/I`, lift the identity successively through

\[
 B/I^{m+1}\longrightarrow B/I^m.                            \tag{4.2}
\]

This produces a compatible section `A -> Bhat`.  It makes the completed
ideal an `A`-module.  Since `E` is projective, the surjection
`Ihat -> E` has an `A`-linear section.  The resulting continuous algebra
map from `completed Sym_A E` to `Bhat` induces the identity on associated
graded algebras; completeness and separatedness then make it an
isomorphism.  Thus the obstruction groups vanish on the affine open, in
agreement with the Cech description.

This theorem is existential.  It neither chooses a splitting functorially
nor preserves the frozen-coefficient presentation of Note 1379.  It is also
not automatically compatible with the leaf derivations: after conjugation
by (4.1), a leaf derivation is generally a formal vector field with
higher normal coefficients.  Requiring those coefficients to vanish or to
obey a fixed normal form is a stronger equivariant-linearization problem,
with additional resonance, curvature, or integrability obstructions.

## 5. There is no intrinsic height bound

Even the one-variable formal disc has an arbitrarily large group of
automorphisms acting trivially on its associated graded.  Modulo `z^3`,

\[
              \phi_c(z)=z+c z^2,
 \qquad
              \ell_a(\bar z)=z+a z^2                       \tag{5.1}
\]

give

\[
              \phi_c\circ\ell_a=\ell_{a+c}\pmod {z^3}.     \tag{5.2}
\]

Thus the lifts of one fixed normal symbol form an additive torsor.  Over a
number field, taking `c` of arbitrarily large Weil height moves any chosen
splitting to splittings of arbitrarily large height without changing the
embedding, normal cone, or associated graded data.  No bound depending
only on those intrinsic objects can control all splittings, and no
automorphism-equivariant distinguished splitting exists.

This does not say that every explicit affine presentation lacks a
low-height splitting.  It says that such a bound must use additional
arithmetic input: chosen equations and an invertible Jacobian minor,
denominator control for the formal-smoothness lifts, and bounds for the
successive linear systems.  At level `m`, composition and inversion mix
all lower coefficients; an arithmetic application needs estimates uniform
up to the required `T`, not mere existence of (4.1).

## 6. Consequence for Notes 1379 and 1382

Note 1382 proves that the selected second-jet kernel changes under a lift
change invisible in the normal cone.  The present result locates the exact
repair:

* globally, formal linearization may be obstructed already by (2.2);
* on a smooth affine neighbourhood it exists, but is a large torsor;
* after a splitting is chosen, the Note-1379 binomial column space becomes
  well defined, but its arithmetic height inherits the splitting's full
  coefficient and denominator growth, as well as the coefficients of the
  conjugated leaf derivations.

Therefore formal geometry removes the **existence** problem at the generic
affine level, but not the arithmetic descent problem.  The next usable
theorem would have to construct a `K`-defined splitting through order `T`
with explicit height growth small enough for the interpolation determinant
estimate.  Neither regularity nor formal smoothness supplies that bound.

## 7. Verification and literature anchors

`tools/check-formal-splitting-torsor.py` verifies the conic cohomology
calculation, excludes the split tangent bundle, checks a formal inverse to
`z -> z+c z^2`, and verifies the translation action (5.2).

The lifting argument in Section 4 is the defining mechanism of formal
smoothness; see the [Stacks Project, formally smooth
morphisms](https://stacks.math.columbia.edu/tag/02GZ).  The relation between
formal neighbourhoods, Atiyah classes, and formal exponential maps is
developed by [Shilin Yu](https://arxiv.org/abs/1211.1567), and the closely
related first-infinitesimal-neighbourhood obstruction in derived
self-intersections is treated by [Arinkin--Caldararu](https://arxiv.org/abs/1007.1671).
