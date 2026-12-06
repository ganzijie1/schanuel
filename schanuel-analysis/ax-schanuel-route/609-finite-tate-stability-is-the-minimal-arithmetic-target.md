# Finite Tate stability is the minimal arithmetic target

## Status

`EXACT REDUCTION / CONDITIONAL NO-GO`.  The finite-grid interpolation theorem
of Note 350 is correct, but its hypothesis is an additional arithmetic
stability statement.  Ax--Schanuel, minimality, isolatedness, and
`Qbar`-genericity do not imply even the first nontrivial Tate translate.

## 1. The finite-grid implication

Let `W` be the `Qbar`-Zariski locus of a point
`p=(a,e^a)` and let `B` bound the degree of each additive variable in a set
of ideal generators.  If

\[
 (a+2\pi i k,e^a)\in W\qquad(0\leq k_i\leq B),
\]

then every generator, after specializing the multiplicative variables at
`e^a`, vanishes on a full tensor grid of `B+1` distinct values in each
coordinate.  Repeated one-variable interpolation gives

\[
 \mathbb A^n\times\{e^a\}\subset W,
\]

so `dim(W)>=n`.  Therefore a defect-one minimal locus of dimension `n-1`
cannot satisfy this finite grid condition.

This reduces the isolated-point bridge to a finite statement:

> **Finite Tate stability.** Every relation in the ideal of the selected
> point remains valid on the bounded set of deck translates required by its
> additive degree.

No infinite monodromy orbit is needed if this statement can be proved.

## 2. First-order stability is already extra arithmetic

Introduce a Tate coordinate `Z` and the algebraic unipotent action

\[
 \tau_k:(Z,X,Y)\longmapsto(Z,X+kZ,Y).
\]

Finite Tate stability is equivalent, to the required order, to a finite
coideal condition for the finite-difference operators

\[
 \delta_i f=Z\,\partial_{X_i}f,
 \qquad
 \delta^\alpha I(W)\subseteq I(W)
 \quad (|\alpha|\leq B).
\]

The dimension and transversality conclusions of the minimal-circuit
construction do not imply this coideal condition.  They control the selected
zero and the tangent logarithmic minor, not its translates under the Tate
action.

## 3. Conditional geometric countermodel

Assume, for the purpose of testing logical dependence, that

\[
 q_0=(\log 2)(\log 3)\in\mathbb Q.
\]

Set

\[
 p=(\log 2,\log 3,2,3),
 \qquad
 W=V(Y_1-2,Y_2-3,X_1X_2-q_0)
 \subset\mathbb G_a^2\times\mathbb G_m^2.
\]

Then `W` is an irreducible curve, `p` is `Qbar`-generic on `W`, and the
intersection with the exponential graph is isolated on the chosen branch:
the two equations `Y_i=2,3` leave only discrete logarithmic lifts and the
remaining equation is transverse at `p`.

The additive degree is one in each variable.  Nevertheless

\[
 (\log2+2\pi i,\log3,2,3)\notin W,
\]

because `(log2+2 pi i)log3 != q_0`.  Infinitesimally,

\[
 \delta_1(X_1X_2-q_0)=Z X_2
\]

is not in the evaluation kernel.  Thus even first-order Tate stability would
imply a new arithmetic assertion, namely the exclusion of the assumed
logarithmic product relation.

This is a conditional countermodel, not a counterexample to Schanuel.  Its
role is precise: all geometric hypotheses used before the arithmetic bridge
survive under the hypothetical relation, while finite Tate stability fails.
Hence stability cannot be claimed as a formal consequence of those geometric
hypotheses.

## 4. Relation to the branch-rigidified period route

Branch rigidification in Note 607 selects one lift of `log(q)`.  Finite Tate
stability asks for the opposite operation: enough controlled translates of
that lift to force polynomial interpolation.  A successful arithmetic period
object must therefore provide both:

1. a marked branch so the residual is meaningful; and
2. a finite coideal or monodromy estimate that transports relations through
   the required Tate shifts.

Ordinary Kummer period torsors provide neither combination automatically.
The first-order coideal condition is a concrete replacement for the vague
phrase “arithmetic monodromy should propagate the zero.”

## 5. Main-route target

The Ax--Schanuel reduction is now sharpened to one of two mutually exclusive
tasks:

* construct a branch-rigidified period object whose arithmetic comparison
  proves finite Tate stability; or
* prove directly that the first nonzero Tate finite difference of every
  minimal-circuit relation has a nonzero arithmetic lower bound.

Either result would feed Note 350 and contradict the defect-one dimension.
Without one of them, the Ax--Schanuel geometry alone stops at the isolated
transcendental fibre.

