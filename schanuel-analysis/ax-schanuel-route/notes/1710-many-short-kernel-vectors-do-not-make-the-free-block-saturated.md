# Note 1710. Many short kernel vectors do not make the free block saturated

## 1. Correction to the target

Put (R=K[\Theta]), let (A\in R^{N\times M}) have rank (N), and put
(d=M-N).  Fix an (N)-column chart (B), with complement (E), and
write

\[
 D_B=\det A_B,
 \qquad
 \Delta=\Delta_N(A)=\gcd_{|I|=N}\det A_I.
\tag{1.1}
\]

Let (C\in R^{M\times d}) be a **primitive kernel basis**: its columns
are an (R)-basis of the saturated module (L=\ker_R A).  If
(U=C_E) is its block on the free coordinates, then

\[
 \boxed{\det U=\varepsilon_B\,{D_B\over\Delta},\qquad
        \varepsilon_B\in K^\times.}
\tag{1.2}
\]

Consequently (U) is unimodular only when the chosen chart minor is
associated to the determinantal divisor.  In general no choice of
primitive kernel basis can change this: replacing (C) by (CQ),
(Q\in\mathrm{GL}_d(R)), changes (1.2) only by a unit.

Thus the proposed goal “make the free block unimodular by choosing enough
Siegel-short kernel vectors” is usually impossible.  It is also stronger
than what the residual argument needs.  The right object to saturate is
the kernel module (L), not its projection to the ambient coordinate
module (R^E).

## 2. Plücker proof and the residual-divisor formula

The primitive generator of \(\bigwedge^d L\) is Hodge-dual to the
primitive generator of the row space of (A).  The latter is obtained by
dividing the maximal-minor vector of (A) by its content (Delta).
Taking the coordinate complementary to (B) gives (1.2), including the
usual column-order sign.

Now append a row (v\in R^{1\times M}), put

\[
 \widehat A=\binom A v,
 \qquad G=vC\in R^{1\times d},
\tag{2.1}
\]

and write (Delta_{N+1}(\widehat A)) for the gcd of its maximal minors.
Expanding an augmented minor along (v), or reducing (A) to Smith
normal form, gives the second exact identity

\[
 \boxed{
 \gcd(G_1,\ldots,G_d) \sim\
 {\Delta_{N+1}(\widehat A)\over\Delta_N(A)}.}
\tag{2.2}
\]

The quotient is in (R).  Notes 1706--1708 show, under the active-set
Casoratian inequality, that both determinantal divisors have no
irreducible factor away from (Theta).  Hence (2.2) says that the
residual gcd of a primitive kernel basis is automatically a pure
(Theta)-power.  This is stronger and cleaner than trying to prove that
a particular chart's bordered minors are coprime.

The checker includes the exact toy calculation

\[
 A=(\Theta^2,\Theta,0),\quad
 C=\begin{pmatrix}-1&0\\ \Theta&0\\0&1\end{pmatrix},\quad
 v=(0,0,\Theta),
\tag{2.3}
\]

for which (Delta_1(A)=\Theta),
(Delta_2(\widehat A)=\Theta^2), and
(gcd(vC)=\Theta).

## 3. Why arbitrarily many short vectors can still miss saturation

The projection of (L) to (E) is

\[
 \Lambda_E=\{u\in R^d:A_Eu\in A_BR^N\}
 =\{u:\operatorname{adj}(A_B)A_Eu\equiv0\pmod {D_B}\}.
\tag{3.1}
\]

Already the one-row matrix

\[
 A=(\Theta,1,\ldots,1)
\tag{3.2}
\]

has

\[
 \Lambda_E=\{u:\textstyle\sum_i u_i\equiv0\pmod\Theta\}.
\tag{3.3}
\]

It contains (d-1) constant short directions
(e_i-e_d), but a basis needs the final direction (Theta e_d).  The
free-block determinant is (pm\Theta).  Adding arbitrarily many small
linear combinations does not help: every (d\)-minor of every such
oversampled family remains divisible by (Theta), by Cauchy--Binet.

This is not merely an artificial module example.  For the exact Hermite
packet

\[
 S=T=2,quad r=3,quad \alpha=\sqrt2,quad b=2,
\tag{3.4}
\]

with the four lowest-frequency columns as (B), exact computation gives

\[
 D_B=(4-\sqrt2)\Theta-4-2\sqrt2,
 \qquad \Delta_4(A)=1.
\tag{3.5}
\]

At the root

\[
 \tau={10+6\sqrt2\over7}
\tag{3.6}
\]

one has

\[
 \operatorname{rank}A_B(\tau)=3,qquad
 \operatorname{rank}A(\tau)=4,qquad
 \operatorname{rank}!left(operatorname{adj}(A_B)A_E\right)(\tau)=1.
\tag{3.7}
\]

Therefore (Lambda_E) is defined modulo (D_B) by one nonzero linear
congruence.  It has four constant residue directions and an exact basis
whose fifth direction is (D_Be_p).  Its free-block determinant is
exactly (D_B), as predicted by (1.2).  Many short directions coexist
with a genuine nonsaturation index.

## 4. What a short saturated family would actually have to prove

Let (C_*\) be a primitive kernel basis and let a selected short family be

\[
 C_0=C_*W,qquad W\in R^{d\times m}.
\tag{4.1}
\]

Its free block is (U_0=U_*W).  If (D_B/\Delta) is a nonunit, then
(U_0) can never have a polynomial right inverse: all its maximal minors
carry that fixed chart index.  This is expected and is not the relevant
obstruction.

The family spans the whole kernel module precisely when (W) is
row-unimodular, equivalently when its (d\)-minors generate the unit
ideal.  If (WV=I_d), then for the short residuals

\[
 F=vC_0=(vC_*)W=GW
\tag{4.2}
\]

one recovers

\[
 G=FV.
\tag{4.3}
\]

With coefficient sup-height (h(V)), degree (q_V), and (m) selected
columns, the elementary evaluation ledger is

\[
 \log\|G(\theta)\|_\infty
 \le \log\|F(\theta)\|_\infty+h(V)
      +q_V\log^+|\theta|+\log(m(q_V+1)),
\tag{4.4}
\]

up to the standard fixed number-field normalization.  Thus the exact
additional cost is the height and degree of the saturation certificate.
To preserve the intended estimate one needs this term on the additive
(B+q^2\log q) scale; an uncontrolled Smith/Hermite transformation can
consume the entire gain.

Thus a controlled-height right inverse **would** suffice, but it is a
right inverse of the coefficient matrix (W), not of the coordinate
block (U_0).  Siegel's lemma supplies many short vectors over the
fraction field or at selected places; it does not by itself show that
their (R)-span is (L), nor control a Bézout certificate (V).

Hermite/Popov kernel bases are the natural way to enforce module
saturation.  Their invariant-factor bookkeeping proves existence and
minimal-degree statements, but no argument presently gives the required
additive certificate-height bound on (V).  Localizing at (D_B/\Delta)
only hides the problem: evaluation introduces
(-\log|D_B(\theta)/\Delta(\theta)|), exactly the chart-conditioning cost
we were trying to avoid.

## 5. Status

The algebraic residual ideal is now clean after passing to a primitive
kernel basis: away from (Theta), the Casoratian results already remove
all common factors.  The remaining economical-base-change problem is
sharply reduced to:

> construct a primitive (or row-unimodularly oversampled) short kernel
> family and bound the height of its saturation/right-inverse certificate
> on the desired additive scale.

Shortness alone, even with (d-1) visibly short independent directions,
does not address this last requirement.

## Reproducibility

Run

```text
python tools/check-short-kernel-saturation.py
```

The script checks the generic congruence counterexample, all oversampled
maximal minors in a finite family, the exact Hermite ranks and basis, the
Plücker chart quotient, and formula (2.2) in a nonprimitive toy example.
