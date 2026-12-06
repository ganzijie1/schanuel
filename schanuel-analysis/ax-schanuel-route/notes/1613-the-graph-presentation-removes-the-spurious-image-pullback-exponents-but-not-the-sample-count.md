# Note 1613. The graph presentation removes the spurious image--pullback exponents but not the sample count

## 1. Corrected uniform theorem

Let

\[
 G_n=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad V\subset G_n
\]

be an irreducible variety over a number field $K$.  Fix a standard
multiprojective compactification and write

\[
 r=\dim V,qquad \Delta=\deg V,qquad H=h_{\rm Ch}(V).
\]

For a reduced rational $q=m/d$, with $d>0$, put
$L=\max(|m|,d)$ and define

\[
 \mathcal P_{m,d}(V)=
 \overline{\left\{(x,y):
 \begin{array}{l}
 (v,w)\in V,\\
 dx_i=mv_i,\\
 y_i^d=w_i^m\quad(1\le i\le n)
 \end{array}\right\}}.                                  \tag{1.1}
\]

For $m<0$, the last equation is interpreted after clearing the Laurent
monomial, namely $y_i^dw_i^{|m|}=1$.  There is a constant $C_n$, depending
only on the compactification and height normalization, such that

\[
 \boxed{\deg\mathcal P_{m,d}(V)\le C_n\Delta L^n}        \tag{1.2}
\]

and

\[
 \boxed{
 h_{\rm Ch}(\mathcal P_{m,d}(V))
 \le C_nL^n\bigl(H^++\Delta\log(2L)\bigr).}             \tag{1.3}
\]

Here $H^+=H+C_n\Delta$ absorbs fixed compactification errors.  Both the full
packet and its equations are defined over $K$.  These are safe upper bounds;
they need not be sharp for a special $V$.

The packet is exactly the support called $T_{m,d}(V)$ in Note 1607:

\[
 \mathcal P_{m,d}(V)=[d]^{-1}([m]V).                    \tag{1.4}
\]

Thus Note 1607's $\Delta |m|^r d^n$ bound is valid but unnecessarily pays
for image and inverse image in two separate ambient steps.  The graph
calculation sees only the $n$ nonlinear binomials and removes the spurious
factor $|m|^r$.

## 2. Multiprojective graph proof

Work first in the product of a compactification of $V$ with a second copy of
the compactified group.  Let $\mathscr G_{m,d}$ be the closure of the graph
incidence in (1.1).  It is cut out over $V\times\overline G_n$ by

\[
 dx_i=mv_i,qquad y_i^d=w_i^m.                           \tag{2.1}
\]

After homogenization, the additive equations have bounded multidegree and
coefficient height at most $\log(2L)$.  Each toric binomial has multidegree
at most $L$ in its two relevant $\mathbf P^1$ factors and coefficient height
zero.  Multiprojective Bezout, applied to the $n$ toric equations, gives

\[
 \deg\mathscr G_{m,d}\le C_n\Delta L^n.                 \tag{2.2}
\]

The bounded-degree additive equations change only $C_n$.  Arithmetic Bezout
gives

\[
 h_{\rm Ch}(\mathscr G_{m,d})
 \le C_nL^n\bigl(H^++\Delta\log(2L)\bigr).              \tag{2.3}
\]

Coordinate projection from the Segre embedding is linear.  Degree cannot
increase under linear projection, and the standard Chow-height projection
inequality adds at most a fixed multiple of the degree.  Projecting
$\mathscr G_{m,d}$ to $(x,y)$ proves (1.2)--(1.3).

Set-theoretically, (2.1) says

\[
 [d](x,y)=[m](v,w),qquad(v,w)\in V,                    \tag{2.4}
\]

which proves (1.4).  Consequently the graph estimate is not estimating a
smaller selected branch; it improves the bound for the same full
$K$-rational packet.

The $d^n$ root choices are still present geometrically, but Bezout does not
multiply them by a second independent $|m|^r$ cost.  Selecting the component
containing the standard analytic root can still require a field extension
of degree at most $d^n$.

## 3. Reconciliation with Note 1606

Note 1606 stated

\[
 \deg\mathcal P_{m,d}(V)\le \Delta L^n,qquad
 h_{\rm Ch}(\mathcal P_{m,d}(V))
 \le L^n(H+C_n\Delta\log(2L)).                           \tag{3.1}
\]

Its exponents are correct.  Depending on the chosen Segre/product degree,
a compactification constant is required in front of the right sides; this
is the $C_n$ in (1.2)--(1.3).  No exponent depending on $r$ is needed.

For the consecutive grid of Note 1606,

\[
 q_j={Q+j\over Q},\qquad 0\le j<N,qquad L\le Q+N,      \tag{3.2}
\]

the union of the full packets therefore satisfies

\[
 \deg\bigcup_{j<N}\mathcal P_{Q+j,Q}(V)
 \le C_nN\Delta(Q+N)^n,                                 \tag{3.3}
\]

\[
 h_{\rm Ch}\left(\bigcup_{j<N}\mathcal P_{Q+j,Q}(V)\right)
 \le C_nN(Q+N)^n
 \bigl(H^++\Delta\log(2(Q+N))\bigr).                   \tag{3.4}
\]

The height statement uses an $L^1$ Chow norm, under which the Chow form of a
union is a product.  Passing to a usual projective norm adds at most
$C_n\deg$ times a logarithmic combinatorial factor, absorbed by enlarging
$C_n$ and the logarithm in (3.4).

## 4. What a common denominator does and does not share

For packets with one denominator $d$, one may form the common Kummer cover

\[
 \widetilde V_d=\{(v,u):(v,u^d)\in V\}.                 \tag{4.1}
\]

It is defined over $K$ and satisfies

\[
 \deg\widetilde V_d\le C_n\Delta d^n,qquad
 h(\widetilde V_d)\le C_nd^n(H^++\Delta\log(2d)).       \tag{4.2}
\]

Every selected analytic sample is represented on the same cover by

\[
 (v,u)\longmapsto\left({m_j\over d}v,u^{m_j}\right).    \tag{4.3}
\]

This shares the field of definition, the root choices, and the source cover.
It does **not** remove the factor $N$ from the degree or Chow height of the
union of the target images.  Degree is additive on distinct top-dimensional
components, and Chow forms multiply.

The obstruction is already exact for $n=1$.  Let

\[
 V_c=\{x=c\}\subset G_1,qquad 0\ne c\in K.             \tag{4.4}
\]

For distinct reduced fractions $m_j/d$,

\[
 \mathcal P_{m_j,d}(V_c)=\{x=m_jc/d\}.                  \tag{4.5}
\]

These are distinct degree-one vertical curves, so

\[
 \deg\bigcup_{j=1}^N\mathcal P_{m_j,d}(V_c)=N.          \tag{4.6}
\]

Thus no universal target-union estimate can replace the factor $N$ in
(3.3) by a constant merely because the denominators agree.  Its Chow form
contains

\[
 \prod_{j=1}^N(dx-m_jc),                                \tag{4.7}
\]

so its coefficient height also generally accumulates with $N$.  A common
incidence parameter can make the presentation compact, but imposing the
finite numerator set uses the degree-$N$ polynomial
$\prod_j(T-m_j)$; the same cost has only moved to the parameter equation.

Allowing the numerator parameter to vary freely removes that equation, but
raises the envelope dimension by one.  Note 1602's parameter tax and Note
1605's dimension threshold then prevent this from being the required
dimension-$\le n$ compression.

## 5. Revised comparison with the sampling bound

For the minimal-counterexample locus, Notes 1606 and 1609 supply an explicit
unisolvent block of $N_R$ consecutive fractions with denominator $Q_R$,
where

\[
 N_R=\Theta_n(R^{n+1}),\qquad
 Q_R=O_{P,n}(R^{n+2}),\qquad
 |q_{R,j}-1|<1/R.                                      \tag{5.1}
\]

The corrected graph estimate gives

\[
 \deg W_R\le C_nN_R\Delta(Q_R+N_R)^n
 =O_{P,n,V}(R^{n^2+3n+1}),                             \tag{5.2}
\]

and the corresponding union-height estimate is

\[
 h_{\rm Ch}(W_R)
 =O_{P,n,V}(R^{n^2+3n+1}\log R).                       \tag{5.3}
\]

This improves Note 1607's coarse image--pullback exponent and also replaces
its optional radius $2^{-D}$ by Note 1609's polynomial-denominator radius
$1/R$.  The comparison is therefore polynomial against polynomial.  But
the sampling lower bound is only

\[
                             \deg W_R>R,                 \tag{5.4}
\]

so the exponents still miss:

\[
 R<\deg W_R\ll_{P,n,V}R^{n^2+3n+1}.                   \tag{5.5}
\]

There is no contradiction.  The old exponential mismatch was an artefact
of an unnecessarily small sampling radius; the genuine remaining gap is a
power-saving problem.

The remaining positive target is correspondingly sharper: prove a
defect-one-specific compression that cancels most of the $Q_R^n$ Kummer
branches and most of the $N_R$ target components while retaining the
standard exponential roots, or prove an arithmetic lower bound strong enough
to beat (3.3)--(3.4).  Ordinary graph Bezout and common-denominator sharing
do neither.

The checker `tools/check-rational-packet-graph-complexity.py` verifies the
equality of the graph and image--pullback packets, the exponent comparison,
the consecutive-grid bounds, and the unavoidable common-denominator sample
factor in exact models.
