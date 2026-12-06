# Note 1730. Nested Hermite packets need an algebraizable fixed ideal

## 1. Verdict

Northcott recurrence is unavailable by Note 1726.  A different proposed
route is to make the Hermite--Pluecker packets nested, pass to an infinite
coefficient vector or a formal ideal, invoke Noetherianity, and extract the
fixed algebraic envelope required by G3.

This implication is not currently valid.  Four distinct transitions are
being conflated:

\[
\begin{array}{c}
\text{a solution at every finite order}\\
\dashrightarrow\ \text{one compatible infinite coefficient object}\\
\dashrightarrow\ \text{a fixed finite-height formal ideal}\\
\dashrightarrow\ \text{an algebraic ideal over }\overline{\mathbf Q}\\
\dashrightarrow\ \text{one global envelope of dimension at most }n.
\end{array}                                                   \tag{1.1}
\]

Every dashed arrow needs an additional hypothesis.  Even the first three
levels together do not imply the fourth: the compatible Taylor graphs of
`exp(X)` generate the principal formal ideal `(Y-exp(X))`, but no nonzero
polynomial in `Qbar[X,Y]` vanishes on that formal graph.

The weakest clean finite-support theorem which would close G3 is stated in
Section 7.  It asks for one fixed finite-dimensional space of ambient
polynomials whose exact nested evaluation kernels continue to cut dimension
at most `n`.  Finite-dimensional stabilization then gives the fixed
envelope directly, without Northcott or a formal-algebraization theorem.
The current packets do not supply that hypothesis, and Note 1726's degree
lower bound shows how strong it is.

No fixed envelope or case of G3 is proved here.

## 2. The objects must live in one fixed system

Let

\[
 R=\overline{\mathbf Q}
 [X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}]             \tag{2.1}
\]

or a fixed homogeneous coordinate ring of one projective compactification
of `G_n`.  Let `q_1,q_2,...` be one fixed rational scalar sequence with a
nonzero accumulation point, and put `P_j=[q_j]P`.

A nested-packet argument must retain all of the following data as the order
increases.

1. **One ambient ring and one monomial labelling.**  Changing degree boxes,
   Pluecker charts, pivot bases, local parameters, or denominator
   clearings is harmless only after explicit transition maps put their
   coefficients in a common module.
2. **One nested sample sequence.**  The order-`M` equations must concern
   `P_1,...,P_M`, not a newly chosen favourable packet at every order.
3. **Exact incidence.**  The resulting ambient polynomials must vanish at
   those points.  Small values, high-order auxiliary zeros, and residual
   noncancellation are not exact equations of a Chow envelope.
4. **Unanchored construction.**  The coefficients may depend on the
   original Qbar-locus `V`, but the construction cannot assume algebraic
   projective direction, an algebraic exponential character, or the real
   anchor.  Those are G4/G6 and occur after G3 in the dependency graph.

The present Hermite packet fails the fourth condition as a route to G3:
it begins with the anchored data audited in Notes 1724 and 1726.

## 3. Same finite dimensions do not give the same infinite vector

Enumerate a common coefficient universe by `e_0,e_1,...`, and let
`pi_M` denote truncation to the first `M` coordinates.  Vectors
`c^(M)` in the order-`M` kernels define one infinite vector only if, after
one coherent projective normalization,

\[
 \pi_M(c^{(M+1)})=c^{(M)}                                 \tag{3.1}
\]

for every `M`.  A fixed coordinate must remain nonzero to prevent the
projective restriction from becoming the zero vector.

Existence and even large dimension of every finite kernel do not imply
(3.1).  The vectors

\[
 c^{(M)}=(0,\ldots,0,1)                                  \tag{3.2}
\]

with the `1` in the new last coordinate solve a nontrivial finite problem
at every order, but truncate to zero at the preceding order.  Their
projective classes have no inverse limit.

For Pluecker data the condition is stronger: the wedges must be
decomposable in one fixed infinite module, their Pluecker coordinates must
obey the same inclusion maps and signs, and chart rescalings must form a
cocycle.  A sequence of individually nonzero minors in changing charts is
not one point of an inverse-limit Grassmannian.

Normalization is also arithmetic.  Taking an analytic subsequential limit
of projective coefficient vectors can leave `Qbar`, and approximate
vanishing does not become exact vanishing without a separate lower-bound
theorem.

## 4. A finite-jet counterexample with no common polynomial

Take distinct rational numbers `q_j=1+1/j`, which accumulate at the
nonzero scalar `1`, and set

\[
 f_M(Z)=\prod_{j=1}^{M}(Z-q_j).                            \tag{4.1}
\]

Every first-`M` sample set lies in the zero-dimensional algebraic envelope
`f_M=0`.  Moreover

\[
 (f_{M+1})\subsetneq(f_M),                                \tag{4.2}
\]

so the ideals are genuinely nested.  Nevertheless

\[
 \bigcap_{M\ge1}(f_M)=0\quad\text{in }\overline{\mathbf Q}[Z], \tag{4.3}
\]

because a nonzero polynomial has finitely many roots.  Thus exact finite
envelopes, nesting, rational coefficients, and an accumulating sample
sequence do not produce a fixed proper envelope when degree is unbounded.

This example also identifies the Noetherian error.  A polynomial ring is
Noetherian for **ascending** chains of ideals.  Ideals of functions
vanishing on increasingly many points form the descending chain (4.2),
for which Noetherianity gives no stabilization.

One can instead add discovered equations and obtain an ascending ideal,
but then an equation found at stage `M` generally vanishes only at the
first `M` points.  Retaining it as a generator does not make it vanish at
future points.  If every added generator were already known to vanish on
the whole infinite orbit, the fixed-envelope step would already have been
proved.

## 5. Compatible formal jets still need algebraization

Let

\[
 p_M(X)=\sum_{k=0}^{M}{X^k\over k!},qquad
 F_M(X,Y)=Y-p_M(X).                                       \tag{5.1}
\]

These algebraic curves are perfectly compatible as jets:

\[
 F_{M+1}\equiv F_M\pmod {X^{M+1}}.                        \tag{5.2}
\]

They give one nonzero infinite coefficient vector and the principal ideal

\[
 \widehat I=(Y-e^X)\subset\mathbf Q[[X,Y]].               \tag{5.3}
\]

The formal power-series ring is Noetherian, and `widehat I` is already
finitely generated with height one.  Yet

\[
 \widehat I\cap\mathbf Q[X,Y]=0.                          \tag{5.4}
\]

Indeed a polynomial relation would expand into

\[
 \sum_{j=0}^{d}a_j(X)e^{jX}=0,                            \tag{5.5}
\]

and distinct exponential-polynomial functions are linearly independent.
Thus the formal graph is convergent and has rational Taylor coefficients,
and every finite jet is realized by an algebraic curve, but the complete
formal arc is not contained in any algebraic curve.

This is exactly the phenomenon already visible in Note 1603 for the
exponential graph.  Artin approximation supplies algebraic solutions to
arbitrary finite order; it does not give one algebraic solution agreeing
to every order.  Formal Noetherianity supplies finitely many *formal*
generators; it does not turn them into polynomials.

## 6. Exact compatibility needed for a formal-ideal route

If growing support is retained, a valid formal route needs all of the
following, not merely compatible coefficient vectors.

| condition | exact requirement | what fails without it |
|---|---|---|
| C1 coefficient compatibility | normalized inverse-limit vectors under fixed truncation maps | finite kernels can drift as in (3.2) |
| C2 equation compatibility | the vectors are coefficients of ambient equations in one fixed topology and vanish formally on the same radial germ | chart or auxiliary-variable relations need not define ambient incidence |
| C3 enough equations | a coherent formal ideal `widehat I`, not one vector, with height at least `n` | one equation gives only an ambient hypersurface |
| C4 arithmetic descent | the ideal is descended from `Qbar`, not merely from the residue field `Qbar(P)` or `C` | algebraization over the transcendental point does not give a Qbar-envelope |
| C5 effective algebraization | for a global Qbar-ideal `I subset R`, `widehat I=I widehat R` (or at least `I widehat R subset widehat I`) with height preserved | `(Y-exp X)` is finite and formal but has zero polynomial contraction |
| C6 global component control | a component `W=V(I)` containing the formal radial germ has `dim W<=n` | local generators can acquire a larger global component |

Here `widehat R` must be a specified completion of the fixed ambient ring
after base change, and the map

\[
 \gamma^*:\widehat R\longrightarrow\mathbf C[[u]],
 \qquad \gamma(u)=[q_*+u]P                              \tag{6.1}
\]

must satisfy `widehat I subset ker gamma^*`.  If C4--C6 hold, each
polynomial in `I` restricts to an analytic function with zero Taylor
series, hence vanishes on the local radial curve and then on its entire
analytic continuation.  Differential Ax--Schanuel contradicts
`dim W<=n`.

Calling `widehat R` Noetherian proves only finite generation inside
`widehat R`.  Conditions C4--C6 are an effectivity and descent theorem,
not consequences of Hilbert's basis theorem.

## 7. The weakest clean finite-support theorem sufficient for G3

There is a shorter route which avoids formal algebraization entirely.

> **Fixed-support packet compression (FSPC).**  For a general minimal
> counterexample `P`, there are one accumulating rational sequence
> `(q_j)`, one fixed finite-dimensional Qbar-subspace `E subset R`, and,
> for every `M`, the exact evaluation kernel
> \[
> L_M=\{F\in E:F([q_j]P)=0\text{ for }1\le j\le M\},       \tag{7.1}
> \]
> such that the common zero locus `Z(L_M)` has dimension at most `n`.

This statement immediately closes G3.  The spaces form a descending chain

\[
 E\supset L_1\supset L_2\supset\cdots.                    \tag{7.2}
\]

inside one finite-dimensional vector space, so they eventually stabilize,
say at `L_*`.  For a fixed `j`, choose `M>=j` after stabilization; every
`F in L_*` then vanishes at `P_j`.  Therefore the fixed Qbar-variety

\[
 W=Z(L_*)                                                  \tag{7.3}
\]

contains all scalar samples and has dimension at most `n`.  Note 1603's
compression theorem gives the contradiction.

FSPC is the minimal transparent replacement for the failed Northcott
argument: it asks directly for bounded coefficient support rather than
bounded Chow height.  It is not proved by the current Hermite--Pluecker
package.  On Note 1605's detecting scalar sequence, Note 1726 shows that
every dimension-`<=n` envelope has unbounded degree.  Hence a proof of FSPC
would itself be the decisive new compression theorem and cannot be inferred
from the existing growing boxes.

If fixed support is impossible, the alternative new theorem must be the
formal packet algebraization package C1--C6.  Merely proving C1--C3 leaves
the exponential Taylor counterexample untouched.

## 8. Circularity audit

The following shortcuts are invalid.

* **Use the anchored Hermite packets to prove G3.**  They already assume G4,
  G6, and a real anchor.
* **Choose a new short kernel vector at every order.**  Without (3.1) this
  gives no inverse-limit vector.
* **Invoke compactness of projective space.**  A complex limit need not be
  algebraic, exact, nonzero in a fixed chart, or compatible with future
  evaluations.
* **Apply Noetherianity to nested sample ideals.**  Their chain is
  descending.
* **Use finite generation of a formal ideal as algebraization.**  The ideal
  `(Y-exp X)` is already principal.
* **Replace small residuals by zero.**  That imports the transcendence
  estimate the auxiliary construction is meant to prove.
* **Count one ambient equation as codimension-one compression.**  G3 needs
  dimension at most `n` in an ambient space of dimension `2n`, hence a
  height-at-least-`n` ideal.
* **Algebraize over the point's residue field.**  G3 requires a variety
  defined over `Qbar`; coefficients in `Qbar(P)` do not suffice.

## 9. Checker scope

`tools/check-nested-packet-formal-obstruction.py` verifies the descending
finite-sample ideals, drifting projective vectors, Taylor compatibility,
bounded-degree exponential-polynomial independence, and the
finite-dimensional stabilization mechanism behind FSPC.  These are finite
symbolic audits.  The checker does not algebraize a formal ideal, construct
an envelope, or prove G3.
