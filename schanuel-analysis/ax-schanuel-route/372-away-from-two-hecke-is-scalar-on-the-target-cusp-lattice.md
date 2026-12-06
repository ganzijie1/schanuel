# Away-from-two Hecke is scalar on the target cusp lattice

## The cusp representation of X(2)

The compactified modular curve $X(2)$ has three cusps, identified in the
Legendre coordinate with

\[
C=\{0,1,\infty\}.
\]

Its deck group over $X(1)$ is

\[
G=\operatorname{PSL}_2(\mathbb F_2)\cong S_3,
\]

acting transitively on $C$.  The two modular-unit directions are the
degree-zero cusp divisors

\[
\operatorname{div}(\lambda)=[0]-[\infty],
\qquad
\operatorname{div}(1-\lambda)=[1]-[\infty].
\]

They span the rank-two standard constituent of the permutation module on
the three cusps.

## Hecke action

Let $p$ be an odd prime.  The away-from-level correspondence $T_p$
commutes with the deck action of $G$.  At the standard cusp, the usual
cusp formula is

\[
T_p[c]=(p+\langle p\rangle)[c].
\]

At level two the diamond operator is trivial, because
$p\equiv1\pmod2$.  Hence

\[
T_p[c]=(p+1)[c].
\]

Transitivity and commutation now give, for every cusp $gc$,

\[
T_p[gc]=gT_p[c]=(p+1)[gc].
\]

Therefore $T_p$ acts as the scalar $p+1$ on the entire cusp permutation
module and in particular on its degree-zero rank-two lattice.  The
elementary $S_3$-centralizer calculation is checked in
`check-x2-cusp-hecke-action.py`.

## Consequence for modular units

Let $\operatorname{Nm}_p$ denote the multiplicative norm along the Hecke
correspondence.  Divisors satisfy

\[
\operatorname{div}(\operatorname{Nm}_p u)
=T_p\operatorname{div}(u).
\]

Since $X(2)\cong\mathbb P^1$, two rational functions with the same divisor
differ by a constant.  It follows that

\[
\operatorname{Nm}_p(\lambda)=c_p\lambda^{p+1},
\qquad
\operatorname{Nm}_p(1-\lambda)=d_p(1-\lambda)^{p+1}
\]

for algebraic nonzero constants $c_p,d_p$.  When logarithmic integrals are
taken between the two fixed endpoints, these constants cancel between the
endpoint evaluations.  Thus

\[
\int_\gamma d\log\operatorname{Nm}_p(\lambda)
=(p+1)\int_\gamma d\log\lambda,
\]

and similarly for $1-\lambda$.

The exact two-letter target packet is therefore scaled uniformly by
$p+1$.  Its quadratic symmetric product is scaled by $(p+1)^2$; no new
direction or degree-lowering boundary appears.

## Elliptic-polylogarithm boundary

The elliptic polylogarithm has nontrivial higher Eisenstein components in
symmetric powers of the Gauss--Manin local system.  Those components carry
genuinely richer Hecke eigenvalues and norm relations.  But the projection
to the scalar modular units $\lambda,1-\lambda$ lands in the cusp lattice
computed above, where Hecke is scalar.

Hence a higher component has only two possibilities:

1. its target-boundary projection vanishes, so it contributes new elliptic
   periods but no logarithm-product relation;
2. it projects to the scalar cusp constituent, where its Hecke action
   reduces to the common factor $p+1$.

**THEOREM.**  Every away-from-two Hecke operator acts by $p+1$ on both
modular-unit divisor directions carrying the exact logarithm target.

**BARRIER.**  The high-rank elliptic-polylogarithm representation does not
descend to a nontrivial orbit of the target Kummer pair.  At the boundary
needed for $\log2,\log3$, it collapses to uniform Euler scaling.

**CONSEQUENCE.**  The remaining elliptic route would have to use an
interior Eisenstein period together with an independent algebraic identity
eliminating that new period after specialization.  Ordinary Hecke norm
compatibility on the boundary cannot provide the missing coideal descent.
