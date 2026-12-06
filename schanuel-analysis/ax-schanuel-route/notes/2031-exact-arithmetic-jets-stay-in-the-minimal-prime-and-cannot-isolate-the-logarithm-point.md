# Note 2031. Exact arithmetic jets stay in the minimal prime and cannot isolate the logarithm point

## 1. Question and verdict

Let $K$ be a number field containing
$\beta=(\beta_1,\ldots,\beta_n)$, let $e^{a_i}=\beta_i$, and suppose that
$a$ is the generic point of the irreducible hypersurface

\[
 B=Z(F),\qquad F\in K[X_1,\ldots,X_n],\qquad
 \ker(K[X]\to K(a))=(F).                                \tag{1.1}
\]

In the full-torus branch, Note 2026 excludes a *fixed* Laurent equation
through infinitely many cyclic graph points.  An auxiliary-function method
is not fixed: its degree, support, derivative order, denominators, and
height may all grow.  Could Hermite jets therefore evade that no-go and
feed a Philippon--Nesterenko--Waldschmidt criterion?

There is a larger exact-zero obstruction.  At every finite scale, every
algebraic-coefficient jet that vanishes exactly at the selected point
specializes to a polynomial in the prime ideal $(F)$.  Arbitrarily many
such jets still have a common zero set containing $B$; they cannot isolate
$a$ locally and cannot supply the transverse auxiliary ideal required by an
algebraic-independence criterion.  This remains true with unbounded degree,
frequency support, derivative order, height, denominator, and finitely many
multiplication times.

The escape threshold is correspondingly sharp: one needs at least $n-1$
controlled, nonzero normal-form remainders modulo $(F)$, transverse to $F$,
together with a winning two-sided value/height estimate.  Exact jets alone
never produce those remainders.

## 2. The universal jet specialization

Take a Laurent auxiliary polynomial

\[
 A(X,Y)=\sum_{\nu,u}c_{\nu,u}X^\nu Y^u
 \in K[X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}].     \tag{2.1}
\]

Write $\theta_i=Y_i\partial/\partial Y_i$.  For an integer time $m\ne0$
and multi-indices $r,s$, define

\[
 Q_{m,r,s}(X)=
 \left[(\partial_X^r\theta_Y^sA)(Z,Y)
 \right]_{Z=mX,\,Y=\beta^m}\in K[X].                    \tag{2.2}
\]

Then

\[
 Q_{m,r,s}(a)=
 (\partial_X^r\theta_Y^sA)(ma,\beta^m).                 \tag{2.3}
\]

Consequently genericity gives the exact equivalence

\[
 Q_{m,r,s}(a)=0
 \quad\Longleftrightarrow\quad
 Q_{m,r,s}\in(F).                                       \tag{2.4}
\]

Finite differences, confluent rows, and graph-direction derivatives do not
escape (2.4).  After expanding them and clearing powers of $m$, they are
finite $K$-linear combinations of polynomials of the form (2.2).

### Exact-jet no-isolation theorem

Let $\mathcal J_N$ be any finite set of times and jet indices, allowed to
depend arbitrarily on $N$.  If all corresponding selected jets vanish,
then

\[
 I_N=(Q_{m,r,s}:(m,r,s)\in\mathcal J_N)\subseteq(F),
 \qquad B\subseteq Z(I_N).                               \tag{2.5}
\]

Thus $\dim_a Z(I_N)\ge n-1$.  No number of exact jet equations can make
$a$ an isolated zero.  If $Q=FR$, then at a smooth generic point

\[
 dQ_a=R(a)dF_a,                                         \tag{2.6}
\]

so all exact first-order conormals have rank at most one.  Higher
multiplicity does not repair the radical: $\sqrt{I_N}\subseteq(F)$.

This theorem is different from Note 2026.  It permits a different
$A_N$ at every scale and only finitely many times at each scale.  Its
obstruction is the minimal prime and local isolation, not recurrence of one
fixed Laurent equation.

## 3. Radial Hermite capacity

Restrict (2.1) to the continuous graph line:

\[
 g(t)=A(ta,e^{ta})
 =\sum_{u\in U}P_u(ta)e^{(u\cdot a)t}.                  \tag{3.1}
\]

If $\deg P_u\le D_u$, put

\[
                         L=\sum_{u\in U}(D_u+1).         \tag{3.2}
\]

The frequencies $u\cdot a$ are distinct for distinct $u$, by rational
linear independence of the coordinates of $a$.  The functions

\[
 t^q e^{(u\cdot a)t},\qquad u\in U,\quad 0\le q\le D_u,
\]

have a nonzero confluent-Vandermonde Wronskian.  Hence

\[
 g\ne0\quad\Longrightarrow\quad
 \operatorname {ord}_{t=t_0}g\le L-1.                  \tag{3.3}
\]

Therefore a claimed order-$J$ Hermite gain with $J\ge L$ makes the radial
auxiliary function identically zero.  It is an identity packet, not a
small nonzero value.  A nontrivial growing Hermite construction must pass
the exact capacity inequality

\[
                         \boxed{J_N<L_N}.                \tag{3.4}
\]

If $g\equiv0$, exponential-polynomial independence gives
$P_u(ta)\equiv0$ for every $u$.  These coefficients lie in the homogeneous
ideal of the radial closure.  In the nonhomogeneous hypersurface case that
closure is generically all of $\mathbf A^n$ (the scale projection of Note
2019), so the coefficients are zero; in the conical case they merely
repackage the homogeneous relation.

## 4. Height and denominator ledger

Let

\[
 |\nu|\le D,\quad \lVert u\rVert_1\le U,quad |m|\le M,
 \quad |r|+|s|\le J,
\]

and let $H_A$ bound the logarithmic coefficient heights and denominators of
$A$.  Directly from (2.2), a coarse number-field coefficient bound is

\[
 \begin{split}
 h(Q_{m,r,s})\ \le\ H_A
 &+MUh(\beta)+D\log\max(2,M)\\
 &+J\log(D+U+J+2)+\log C_A+O_K(1),                     \tag{4.1}
 \end{split}
\]

where $C_A$ is the number of monomials.  The terms have transparent
origins: $\beta^{mu}$, the substitution $mX$, derivative factorials and
Kummer powers, and the final coefficient sum.  Reducing $Q$ modulo a fixed
monic Groebner basis for $(F)$ adds at most

\[
                         O_F(D(h(F)+\log(D+2)))           \tag{4.2}
\]

to a standard coarse height ledger.  Exact constants depend on the chosen
term order and number field, but all terms are computable.

This arithmetic control does not create selected gain.  If the jet is
zero, its normal-form remainder is exactly zero.  Siegel's lemma may make
the coefficients of an exact solution small, but it cannot turn the zero
remainder into a transverse small nonzero value.  Conversely, centering at
$a$ would make the interpolation matrix transcendental and removes the
number-field hypothesis of Siegel's lemma, as in Note 2011.

For a coefficientwise construction over $K$, let $C_N$ be the number of
unknown coefficients, $R_N$ the rank of the algebraic interpolation
conditions, and $\sigma_N=C_N-R_N>0$.  The usual Siegel ledger has the
shape

\[
 h(c_N)\ \lesssim\ {R_N\over\sigma_N}
       (B_N+\log C_N),                                  \tag{4.3}
\]

where $B_N$ contains (4.1)--(4.2).  A construction with
$\sigma_N\downarrow0$ pays an exploding coefficient-height factor.  This
cost must be charged before any analytic smallness is compared.

## 5. The transverse-remainder threshold

Fix a normal-form map $\operatorname {NF}_F:K[X]\to K[X]$ modulo $(F)$.
For terminal jet combinations $Q_{j,N}$ write

\[
 Q_{j,N}=F S_{j,N}+R_{j,N},
 \qquad R_{j,N}=\operatorname {NF}_F(Q_{j,N}).           \tag{5.1}
\]

The following is a strict, finite, checkable entrance condition for a
Philippon/Nesterenko-style route.

> **Transverse remainder auxiliary packet (TRAP).**  At arbitrarily large
> scales, construct $n-1$ terminal remainders $R_{1,N},\ldots,R_{n-1,N}$
> such that:
>
> 1. every $R_{j,N}$ is nonzero modulo $(F)$ and
>    $R_{j,N}(a)\ne0$ is certified;
> 2. the conormal determinant is nonzero,
>    \[
>    dF_a\wedge dR_{1,N,a}\wedge\cdots\wedge
>    dR_{n-1,N,a}\ne0;                                  \tag{5.2}
>    \]
> 3. degrees, denominators, and heights include the full costs
>    (4.1)--(4.3);
> 4. there are proved two-sided value estimates, and the analytic gain
>    $S_N=-\log\max_j|R_{j,N}(a)|$ strictly exceeds the arithmetic cost
>    required by the chosen independence criterion;
> 5. if the gain is obtained from a radial Hermite zero of order $J_N$,
>    then $J_N<L_N$ as in (3.4).

Condition (5.2) is a concrete local-isolation test; a criterion may demand
a stronger resultant or ideal-multiplicity estimate.  The important point
is that all exact selected jets have $R_{j,N}=0$ and fail TRAP at item 1,
before asymptotics begin.

TRAP is not asserted to exist.  It identifies what a genuinely non-fixed
arithmetic coupling must accomplish: construct transverse *small nonzero
remainders*, not more exact multiples of the already known $F$.

## 6. Audit of Notes 2000--2022

The preceding threshold explains the earlier failures in one ledger.

| earlier mechanism | failure at the TRAP gate |
|---|---|
| Notes 2000--2002 signed Catalan/Ferrers packets | exact integral and denominator ledgers exist, but the audited primitive energies give no scale-indexed winning smallness; fixed phase weights do not track the saddle |
| Notes 2003--2007 moving cycles and jets | formal constancy packages moving data, while the marked orbit retains its dimension; it supplies no transverse remainder |
| Note 2011 lattice Hermite determinants | translation jets have no algebraic height; multiplication jets factor away the $a$-dependence, and selected exact zeros remain in $(F)$ |
| Note 2013 Philippon/Waldschmidt audit | the theorems accept an isolating two-sided auxiliary family but do not construct TRAP; general $TLM_2$ is already open |
| Note 2017 completed-square jets | translation is determinant one and the exponential correction is a transcendental gauge, not an algebraic remainder |
| Notes 2019 and 2026 | homogenization retains the scale; a fixed infinite arithmetic slice is automatic on the orbit closure |
| Note 2022 small translation/Ferrers minors | the only gains are fixed scalar approximations or their products; no asymptotic gain after degree and content charges |

The new no-go is the exact-jet row of this table: it is uniform in all
complexity parameters and is not a bounded search.  The surviving route is
TRAP plus a criterion with a verified winning slope.

## 7. Verdict

Growing Hermite packets do evade the literal hypothesis of Note 2026, but
not automatically its arithmetic obstruction.  If their terminal
information consists only of exact vanishing jets, genericity puts every
equation in $(F)$, conormal rank stays at most one, and local dimension
stays at least $n-1$.  Heights and denominators can be completely controlled
without changing that fact.

A serious auxiliary-function continuation must now exhibit the five TRAP
items.  In particular, reporting a high vanishing order, a small Siegel
solution, or a large determinant is insufficient unless the normal-form
remainders are nonzero, transverse, two-sidedly estimated, and arithmetically
cheaper than their analytic gain.

Run

    python tools/check-note2031-arithmetic-jet-trap.py

to verify the jet specialization, prime-ideal divisibility model, conormal
rank, confluent-Wronskian capacity, height terms, and a symbolic TRAP example.
