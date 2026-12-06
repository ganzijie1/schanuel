# The 2025--2026 1-motive paper locates the theta gap exactly

Cristiana Bertolin's paper *A conjecture in Schanuel style for 1-motives*
(arXiv:2509.08700, revised July 2026) is directly relevant to the proposed
theta lift.  Its introduction records two facts that must not be conflated:

1. Schanuel's conjecture is equivalent to the Grothendieck--Andre period
   conjecture for the toric 1-motive
   \[
   [\mathbb Z\longrightarrow\mathbb G_m^s],
   \qquad 1\longmapsto(e^{t_1},\ldots,e^{t_s}).
   \]
2. The paper's new semi-elliptic conjecture, involving Weierstrass
   `wp`, `zeta`, `sigma`, and Serre functions, is likewise proved
   *equivalent* to the Grothendieck--Andre period conjecture for the
   corresponding 1-motive.  This is an equivalence of conjectures, not an
   unconditional proof of the required period inequality.

Source: <https://arxiv.org/abs/2509.08700> (especially the abstract,
Theorem 0.4, and the discussion immediately following it).

The unconditional theorem in the paper is Proposition 5.4.  It treats
1-motives built from an elliptic curve with algebraic invariants and complex
multiplication, with the defining elliptic points torsion and the extension
parameters rational multiples of `2 pi i`.  The proof uses the special
algebraicity of `wp`, `zeta`, and Serre-function values at torsion points.
An arbitrary kernel-anchored tuple `(T,b,e^b)` has none of these torsion or
CM restrictions.  Specializing it into Proposition 5.4 would discard the
arbitrary logarithms whose transcendence is the problem.

## Consequence for the one-step deck target

Theta and sigma functions supply exact quasi-periodicity laws, so they are
well adapted to comparing `b` and `b+Tv`.  What they do *not* supply by
themselves is the implication
\[
 f(T,b,e^b)=0
 \quad\Longrightarrow\quad
 f(T,b+Tv,e^b)=0
 \qquad(f\in\overline{\mathbb Q}[Z,X,Y^{\pm1}]).              \tag{1}
\]
The first equality is an arbitrary algebraic relation in the period
coordinates, whereas theta quasi-periodicity controls a chosen analytic
section.  Identifying all algebraic relations with motivic/tensor
relations is precisely period-torsor faithfulness.  In the toric case the
paper identifies that assertion with Schanuel itself.

Thus a direct citation of the Grothendieck--Andre conjecture or of the
paper's semi-elliptic conjecture would be circular.  A valid theta proof
must establish a strictly finite special case that is not already the full
period conjecture, for example by constructing an explicit section whose
nonvanishing forces the single translated value in (1).  Note 2286 shows
that one translated value is enough; it does not make its motivic
faithfulness automatic.

## What remains usable

The paper still gives a useful design constraint.  Its successful torsion
case works because quasi-period multipliers and special function values
become algebraic over the field of definition.  Therefore any extension to
our arbitrary point must replace torsion algebraicity by a new exact
cancellation mechanism.  The rank-five cross kernel and the failure of
scalar Laurent units in Notes 2257--2284 indicate that such a mechanism
would have to be matrix-valued (an exact complex or tensor realization),
not a scalar theta interpolation formula.

This literature audit does not prove the one-step deck principle.  It
rules out treating existing semi-elliptic or theta results as if they did.
