# Note 1605. Bounded-degree envelopes are forced to break along a designed rational scalar sequence

## 1. Statement

Retain the minimal-counterexample setup of Note 1603 and write

\[
C_P(t)=(ta,e^{ta})\in G_n.
\]

Differential Ax--Schanuel gives

\[
\dim\operatorname{Zcl}_{\overline{\mathbf Q}} C_P\ge n+1. \tag{1.1}
\]

The fixed-envelope bridge can be strengthened from an infinite statement to
a sequence of finite obstructions.

### Theorem 1.1 (degree escape)

There is a sequence of distinct rational numbers $q_k\to1$ and indices
$M_1<M_2<\cdots$ such that, for every $D\ge1$, no
$\overline{\mathbf Q}$-subvariety $W\subset G_n$ satisfying

\[
\dim W\le n,\qquad \deg W\le D                         \tag{1.2}
\]

contains all the points $[q_k]P$ with $k\le M_D$.

Equivalently, the least degree of a dimension-$\le n$ algebraic envelope
of the first $M$ samples tends to infinity along a subsequence.

## 2. A finite analytic sampling lemma

Let $E$ be a finite-dimensional vector space of holomorphic functions on a
connected neighbourhood of a real interval $I$.  If restriction to $I$ is
faithful, there exist $dim E$ distinct rational points in $I$ for which
the evaluation map

\[
E\longrightarrow\mathbf C^{\dim E}                    \tag{2.1}
\]

is injective.

Indeed, choose points inductively.  If the evaluations already chosen have
rank $r<\dim E$, take a nonzero function in their common kernel.  Its zeros
cannot contain an interval, so a rational point outside its zero set raises
the rank.  Repeating gives (2.1).  The points can be chosen in an arbitrarily
small real interval around $1$.

Embed $G_n$ as the closed subvariety of $\mathbf A^{3n}$ with coordinates
$(x,y,u)$ and equations $y_i u_i=1$.  For an integer $R$, let $E_R$ be the
restrictions to $C_P(t)=(ta,e^{ta},e^{-ta})$ of ambient polynomials of degree
at most $R$, modulo the polynomials vanishing
identically on $C_P$.  It is finite-dimensional.  Applying the lemma gives
a finite rational set $S_R$ near $1$, of cardinality at most

\[
\binom{3n+R}{3n},
\]

such that

\[
F(C_P(q))=0\ (q\in S_R),\quad \deg F\le R
\quad\Longrightarrow\quad F|_{C_P}=0.                 \tag{2.2}
\]

## 3. Degree-bounded equations

The affine defining-equation theorem of Heintz says that an affine algebraic
variety of degree at most $D$ is set-theoretically defined by polynomials of
degree at most $D$.  Apply it in the fixed embedding
$G_n\hookrightarrow\mathbf A^{3n}$.  If $W$ has degree at most $D$ and does
not contain $C_P$, at least one degree-$\le D$ defining polynomial of $W$
restricts nontrivially to $C_P$.

Choose $S_D$ as in (2.2).  If $W$ contains every sampled point belonging
to $S_D$, then every degree-$\le D$ defining equation of $W$ vanishes on
those samples and hence on $C_P$.  The defining equations therefore imply

\[
C_P\subset W.                                           \tag{3.1}
\]

By (1.1), (3.1) forces $\dim W\ge n+1$.  Thus no $W$ satisfying (1.2) can
contain $S_{R_D}$.

## 4. Construction of one accumulating sequence

For each $D$, choose $S_D$ inside

\[
1-2^{-D}<q<1+2^{-D}
\]

and disjoint from the earlier finite sets.  Concatenate these blocks and let
$M_D$ be the endpoint of the $D$-th block.  The resulting rational sequence
tends to $1$.  Any variety containing its first $M_D$ points contains the
whole block $S_D$, so Section 3 proves Theorem 1.1.  The $D$-th block needs
at most $\binom{3n+D}{3n}$ samples.  What remains uncontrolled is the
denominator height required to find a nonsingular rational evaluation
minor.

## 5. Consequence for the remaining proof strategy

Theorem 1.1 rules out a bounded-degree version of arithmetic compression,
even before heights are considered.  The elementary envelope

\[
W_M=\bigcup_{k\le M}[q_k]V
\]

has dimension $n-1$, but its degree grows at least linearly before component
coincidences; the theorem shows that some degree escape is unavoidable for
the designed samples, regardless of how one replaces this union by another
low-dimensional envelope.

Therefore a successful height/Galois argument cannot seek one uniformly
bounded Chow family of dimension at most $n$.  It must instead prove that
the forced degree growth is arithmetically too slow or too cheap compared
with the number and closeness of the scalar samples, yielding a slope or
interpolation contradiction.  This is now a quantitative target:

\[
\text{lower bound on envelope degree/height from analytic sampling}
\quad\text{versus}\quad
\text{upper bound from the hypothetical defect-one locus}.  \tag{5.1}
\]

This note does not supply the upper bound in (5.1), and hence does not prove
Schanuel's conjecture.

The checker `tools/check-bounded-degree-envelope-escape.py` verifies the
finite evaluation-rank lemma on exact polynomial systems, the nested block
construction, and the dimension threshold ledger.

The defining-degree input is J. Heintz, *Definability and fast quantifier
elimination in algebraically closed fields*, Theoretical Computer Science
24 (1983), 239--277.
