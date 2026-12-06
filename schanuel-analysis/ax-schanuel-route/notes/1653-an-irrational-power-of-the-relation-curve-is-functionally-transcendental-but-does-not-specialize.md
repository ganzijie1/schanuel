# Note 1653. An irrational power of the relation curve is functionally transcendental, but this does not specialize at the logarithmic point

## 1. Proposed bridge and verdict

Assume that the anchored pair lies on an irreducible algebraic curve,

\[
 b\in\overline{\mathbf Q}^{\times}\setminus\{1\},\qquad
 0\ne\lambda\in\log b,\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad \theta=e^{\alpha\lambda},
 \]

\[
                     P(\lambda,\theta)=0,
 \qquad 0\ne P\in\overline{\mathbf Q}[X,Y]
                                                        \tag{1.1}
\]

with (P) chosen irreducible.  Let (C) be the normalization of
(P(X,Y)=0), and write (x,y\in\overline{\mathbf Q}(C)) for its coordinate
functions.  Locally at the point above ((\lambda,\theta)), one may write
(y=f(x)).  Choosing the logarithm of (f) which has value
(\alpha\lambda) at (x=\lambda), the next power is

\[
 f(\lambda)^\alpha=e^{\alpha^2\lambda}=:\theta _2.       \tag{1.2}
\]

The exact outcome is negative for the intended bridge but useful as a
classification.

* For every nonconstant (f\in\overline{\mathbf Q}(C)^\times) and every
  algebraic irrational (\alpha), every germ denoted by (f^\alpha) is
  transcendental over (\overline{\mathbf Q}(C)).
* There is no exceptional nonconstant divisor pattern.  For irrational
  (\alpha), any nonzero order in (\operatorname{div}(f)) already gives
  infinite monodromy.  The only exception on a projective curve is
  (\operatorname{div}(f)=0), hence (f) constant.
* This is a function-field statement.  It gives no transcendence statement
  for the single value (f(\lambda)^\alpha), because (\lambda=\log b) is
  transcendental and all standard (E)- and (G)-function value theorems
  require algebraic evaluation points.
* In degree three this construction cannot close Note 1650.  That note
  already forces (\theta _2) to be transcendental over
  (\overline{\mathbf Q}(\lambda,\theta)) under (1.1).  What would produce a
  contradiction is the opposite, a new *arithmetic propagation theorem*
  forcing (\theta _2) to be algebraic over that field.  Divisor monodromy
  shows that such propagation cannot come from algebraicity of (f^\alpha)
  as a function.

Thus singularity theory diagnoses the proposed operation exactly: taking an
irrational power creates a new infinite-monodromy function, not an algebraic
continuation of the bad curve.

## 2. The local branch at the alleged counterexample is ordinary

Hermite--Lindemann makes (\lambda) transcendental, and
Gelfond--Schneider makes (\theta=b^\alpha) transcendental.  Therefore an
irreducible (P) satisfying (1.1) has positive degree in both variables.

The point ((\lambda,\theta)) is not a singular point of the plane curve.
Indeed, the singular locus of an irreducible plane curve in characteristic
zero is finite and defined over (\overline{\mathbf Q}), so all of its
coordinates are algebraic.  Nor can it be a ramification point of the
(x)-projection: the (x)-coordinates of such points are roots of the
discriminant (after removing a possible repeated factor), hence algebraic.
Consequently

\[
                  P_Y(\lambda,\theta)\ne0,              \tag{2.1}
\]

and the analytic implicit-function theorem supplies a unique local branch
(y=f(x)) through the point.  Since a small disc around (\lambda) contains
no zero or pole of (f), a logarithm of (f) can be selected there.  The
selection in (1.2) is important: the symbol (\theta^\alpha) is multivalued,
and the exponential packet singles out the branch
(\log\theta=\alpha\lambda).

This local regularity does not eliminate global monodromy.  It merely moves
the relevant loop to a zero or pole of (f) on the compact normalization.

## 3. Exact divisor--monodromy criterion

Let (K=\overline{\mathbf Q}(C)), embed it in the meromorphic functions on
the compact Riemann surface (C(\mathbf C)), and suppose that (f\in K^\times)
is nonconstant.  Its principal divisor is nonzero, so there is a point
(p\in C(\mathbf C)) with

\[
                         m=\operatorname{ord}_p(f)\ne0.  \tag{3.1}
\]

For a local parameter (t) at (p), write (f=t^m u(t)) with (u(0)\ne0).
Analytic continuation of a branch of

\[
                        z=f^\alpha=t^{m\alpha}u(t)^\alpha
\]

once around (t=0) multiplies it by

\[
                         M_p=e^{2\pi i m\alpha}.          \tag{3.2}
\]

If (z) were algebraic over (K), it would live on a finite branched cover
of (C).  Its local branches would be permuted by a finite permutation, so
some positive power of (M_p) would equal one.  Equation (3.2) would then
give (Nm\alpha\in\mathbf Z) for some (N>0), contradicting
(\alpha\notin\mathbf Q).  Hence

\[
              \boxed{\ f^\alpha\text{ is transcendental over }K.\ }  \tag{3.3}
\]

This also gives the promised exception classification.  For irrational
(\alpha), no divisibility of the orders (m) can make (3.2) finite.  If
every order is zero, then (\operatorname{div}(f)=0); a nowhere-zero
holomorphic function on the compact curve is constant.  On an affine model,
a nonconstant unit merely moves its zeros and poles to the points at
infinity, so it is not an exception after compactification.

For comparison, if (\alpha=p/q\in\mathbf Q), then
((f^\alpha)^q=f^p), and the power is algebraic over (K).  Belonging to
(K) itself is a finer Kummer/divisor-class question, but that rational case
is outside the present target.  The rational/irrational boundary is exact.

## 4. Differential Galois theory says the same thing, not more

The power solves the rank-one algebraic connection

\[
                    {dz\over z}=\alpha,{df\over f}.     \tag{4.1}
\]

At (p), its residue is (m\alpha) and its monodromy is (3.2).  Because an
infinite subgroup of (\mathbf G_m(\mathbf C)) is Zariski dense, the
Picard--Vessiot group over (\mathbf C(C)) is (\mathbf G_m), rather than a
finite cyclic group.  Differential Galois theory therefore recovers exactly
one functional transcendence direction.

It does not evaluate a chosen horizontal section at a transcendental point.
Picard--Vessiot automorphisms act on functions by (z\mapsto cz); they do not
turn this action into Galois information about the complex number
(z(\lambda)).  In particular, (4.1) supplies no map

\[
 \operatorname{Gal}_{\partial}(K(z)/K)
 \longrightarrow
 \operatorname{Gal}\!\left(
   \overline{\mathbf Q}(\lambda,\theta,\theta _2)^{\rm alg}/
   \overline{\mathbf Q}(\lambda,\theta)
 \right).                                             \tag{4.2}
\]

Conflating these two Galois groups is precisely the missing specialization
step.

## 5. Why the arithmetic function theories do not supply that step

There are two independent obstructions.

First, the local exponent (m\alpha) at a zero or pole of (f) is
irrational.  Minimal operators of (G)-functions are Fuchsian with rational
local exponents (the André--Chudnovsky--Katz theorem).  Thus the pushforward
of this infinite-monodromy branch to an algebraic coordinate cannot be a
(G)-function: after a finite algebraic pullback, quasi-unipotent monodromy
would remain quasi-unipotent, whereas (3.2) is not.  Nor does the construction
naturally produce an (E)-function: it produces a local multivalued branch
on an algebraic curve, while (E)-functions are entire functions of one
affine coordinate.  Even in an exceptional presentation where an entire
branch could be isolated, the evaluation-point obstruction below would
remain.

Second, even membership in one of those classes would not address the
evaluation point.  The Siegel--Shidlovsky theorem and Beukers's lifting
theorem specialize at nonzero **algebraic** ordinary points.  The standard
arithmetic theory of (G)-values likewise evaluates analytic continuations
at algebraic points.  Here (\lambda=\log b) is transcendental.  Recentring
at (x=\lambda) merely puts the unknown constants (\lambda,\theta) into
the coefficients of the local differential system; it does not create a
number-field (E)- or (G)-function model.

André's geometric theory and ordinary specialization theorems retain the
same arithmetic base-point requirement.  No theorem among these converts
functional transcendence over (\overline{\mathbf Q}(C)) into relative
transcendence of a value at a logarithm of an algebraic number.

## 6. A decisive logical countermodel to unrestricted specialization

The failure is not a technical subtlety particular to algebraic curves.
The function (e^x) is transcendental over
(\overline{\mathbf Q}(x)), but at every chosen logarithm
(\lambda\in\log b) of a nonzero algebraic number,

\[
                              e^\lambda=b\in\overline{\mathbf Q}.      \tag{6.1}
\]

Thus even the best-behaved (E)-function can be functionally transcendental
and take an algebraic value at the transcendental point relevant here.
Accordingly, there is no implication

\[
 F(x)\text{ transcendental over }\overline{\mathbf Q}(x)
 \quad\Longrightarrow\quad
 F(\lambda)\text{ transcendental over }\overline{\mathbf Q}(\lambda).
                                                               \tag{6.2}
\]

This example is not claimed to be a counterexample inside the exact class
(f^\alpha); producing one there would touch the original open problem.
It is enough to refute the general specialization inference that the
proposed bridge needs.

## 7. Degree three: the operation points in the wrong rank direction

Let (d=[\mathbf Q(\alpha):\mathbf Q]=3).  Put

\[
                 \theta _1=b^\alpha,\qquad
                 \theta _2=b^{\alpha^2}.
\]

Nesterenko's power theorem gives algebraic independence of
(\theta _1,\theta _2).  Under the bad relation (1.1), (\lambda) is
algebraic over (\overline{\mathbf Q}(\theta _1)), so Note 1650 obtains

\[
 \theta _2\text{ transcendental over }
             \overline{\mathbf Q}(\lambda,\theta _1).    \tag{7.1}
\]

The divisor argument says that the corresponding function (f^\alpha) is
transcendental over the bad curve's function field.  This is completely
compatible with (7.1); it neither strengthens it at the value nor creates a
contradiction.  In fact the desired closure of the cubic argument is

\[
 P(\lambda,b^\alpha)=0
 \quad\Longrightarrow\quad
 b^{\alpha^2}\in
 \overline{\mathbf Q}(\lambda,b^\alpha)^{\rm alg},       \tag{7.2}
\]

which goes in the opposite direction from (3.3).

Equation (7.2), if proved, would immediately contradict (7.1), but it cannot
be a theorem about an arbitrary algebraic branch (f): the curve remembers
only that (f(\lambda)=e^{\alpha\lambda}), not that the two analytic germs
(f(x)) and (e^{\alpha x}) agree.  Their one-point intersection carries no
derivative or monodromy compatibility.

## 8. Exact new theorem that would be needed

There are two possible useful replacements for the failed bridge.

1. **Arithmetic power-propagation at logarithmic points.**  Prove (7.2), or
   its degree-(d) analogue forcing enough residual powers into the
   algebraic closure of the anchored relation field.  Such a theorem must
   use simultaneously (e^\lambda=b\in\overline{\mathbf Q}), the algebraic
   slope (\alpha), and the exceptional intersection (1.1).  Algebraic
   curve monodromy alone cannot prove it.
2. **Anchored logarithmic specialization.**  Develop a value theorem for
   infinite-monodromy rank-one connections at points
   (\lambda\in\log\overline{\mathbf Q}^{\times}), with coefficients and
   height estimates relative to
   (\overline{\mathbf Q}(\lambda,f(\lambda))).  To help the cubic closure,
   it would have to provide more than the already known transcendence in
   (7.1): it must impose a compatibility between the curve branch and the
   exponential leaf strong enough to force algebraic propagation or rule
   out their exceptional intersection directly.

Neither statement is contained in current Siegel--Shidlovsky, André,
Katz, Picard--Vessiot, or ordinary specialization theory.  The useful
conclusion of this audit is therefore a no-go theorem with an exact target:
irrational power monodromy is easy to prove, but the required arithmetic
specialization at (\log b) is the new content.

## 9. Sources

- N. M. Katz, [*Nilpotent connections and the monodromy theorem:
  applications of a result of Turrittin*](https://archive.numdam.org/item/10.1007/BF02684688.pdf),
  *Publ. Math. IHÉS* **39** (1970), 175--232, especially §§12--13 on
  quasi-unipotence and rational exponents.
- Y. André, [*G-functions and Geometry*](https://doi.org/10.1007/978-3-663-14108-2),
  Aspects of Mathematics E13, Vieweg, 1989, for the arithmetic differential
  theory of (G)-functions.
- F. Beukers, [*A refined version of the Siegel--Shidlovskii
  theorem*](https://annals.math.princeton.edu/2006/163-1/p08),
  *Annals of Mathematics* **163** (2006), 369--379; the theorem explicitly
  concerns values at nonzero algebraic points.
- B. Adamczewski and T. Rivoal, [*Exceptional values of
  E-functions at algebraic points*](https://doi.org/10.1112/blms.12168),
  *Bull. London Math. Soc.* **50** (2018), 697--708, for a precise modern
  statement of the Siegel--Shidlovsky/Beukers value interface and its
  algebraic-point scope.
- Yu. V. Nesterenko, [*On algebraic independence of algebraic powers of
  algebraic numbers*](https://www.mathnet.ru/eng/sm2030),
  *Math. USSR-Sb.* **51** (1985), 429--454, for the power-rank theorem used
  in the cubic residual argument.

`tools/check-algebraic-curve-power-monodromy.py` verifies the divisor,
monodromy, logarithmic-derivative, specialization-countermodel, branch, and
cubic-rank ledgers used above.
