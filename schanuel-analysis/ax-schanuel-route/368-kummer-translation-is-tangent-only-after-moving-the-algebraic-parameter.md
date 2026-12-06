# Kummer translation is tangent only after moving the algebraic parameter

## The universal product family

Instead of fixing the hypothetical algebraic value, introduce a parameter
$Q$ and consider

\[
\mathcal H=\{P=XY-Q=0\}
\subset\mathbb A^3_{X,Y,Q}.
\]

The fibre $Q=q$ contains the putative relation

\[
X=\log2,qquad Y=\log3,qquad XY=q.
\]

Power maps act tangentially on $\mathcal H$ by giving $Q$ the appropriate
weight, as shown in Note 367.  The important question is whether a Kummer
translation can also be made into an algebraic correspondence on this
family.

## Exact tangency equation

Let $Z$ denote the Tate-period coordinate and prescribe the first Kummer
translation direction

\[
V(X)=Z,qquad V(Y)=0.
\]

Allow an unknown parameter velocity $V(Q)=\dot Q$.  Then

\[
V(P)=ZY-\dot Q.
\]

Consequently

\[
V(P)=0\quad\Longleftrightarrow\quad \dot Q=ZY.
\]

There are only two choices:

1. fix the algebraic fibre, so that $\dot Q=0$; then
   $V(P)=ZY$, exactly the degree-lowering coideal boundary which would
   prove the contradiction if it vanished;
2. preserve the total hypersurface, so that $dot Q=ZY$; then the
   translation leaves the fibre $Q=q$ in a direction whose value is the
   unknown period product $ZY$.

The symbolic identity is checked in
`check-kummer-translation-total-space.py`.

## Exceptional-intersection interpretation

On the total family, the Kummer orbit is an ordinary tangent direction:
the change in $XY$ is absorbed by the free parameter $Q$.  Ax--Schanuel
therefore sees no excess intersection.  The arithmetic content lies in the
codimension-one specialization $Q=q\in\overline{\mathbb Q}$.

To obtain an atypical component in that fibre, one must prove that a
nonzero part of the Kummer orbit returns to the same algebraic parameter,
or that its parameter velocity is killed by an arithmetic trace.  But
fixing $Q$ converts the tangency equation directly into

\[
ZY=0.
\]

Thus “return to the algebraic fibre” and first-order coideal stability are
the same statement in two languages.

## Consequence for proposed correspondences

A Hecke, Frobenius, symplectic, or spectral correspondence acting only on
the total family can move $Q$ and remain geometrically consistent.  Such a
correspondence becomes useful only if its arithmetic construction forces a
cycle or trace with zero net $Q$-motion but nonzero Kummer motion.  A plain
power map has no Kummer component; a plain Kummer translation has
$Q$-motion $ZY$; and the complete step-two Heisenberg orbit has pure-Tate
determinant by Note 328.

**REDUCTION.**  Any correspondence-based proof of the irrationality of
$(\log2)(\log3)$ must produce a fixed-fibre cycle: an algebraically defined
combination of correspondence branches for which the $Q$-velocities cancel
but the first Kummer velocity does not.

**BARRIER.**  Constructing a correspondence merely on the universal
product hypersurface does not advance the numerical problem.  Its
tangency automatically trades the desired coideal boundary for motion of
the algebraic parameter.

**REFINED TARGET.**  Search for a finite arithmetic correspondence with a
nontrivial kernel in its action on the $Q$-parameter line and a nontrivial
image in one Kummer translation direction.  This is the precise
fixed-fibre condition that any modular, spectral, or geometric proposal
must pass before analytic estimates become relevant.
