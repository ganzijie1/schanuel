# Note 1609. The explicit rational grid has polynomial denominator, but the envelope exponents still miss

## 1. Correction to the quantitative scale

Notes 1605 and 1607 used blocks inside a radius $2^{-D}$ only as a simple
way to force accumulation at $1$.  That choice is unnecessarily expensive.
The exact determinant in Note 1606 permits a block of degree order $R$ in a
radius $1/R$, with denominator polynomial in $R$.

Use the affine embedding

\[
G_n\hookrightarrow\mathbf A^{3n},\qquad
(x,y)\longmapsto(x,y,y^{-1}),
\]

and restrict polynomials of total degree at most $R$ to

\[
C_P(t)=(ta,e^{ta},e^{-ta}).
\]

After equal frequencies are collected, an exact basis is

\[
t^k e^{(m\cdot a)t},\qquad
\|m\|_1\le R,\qquad 0\le k\le R-\|m\|_1.              \tag{1.1}
\]

Indeed a Laurent monomial of frequency $m$ has least toric degree
$\|m\|_1$, and the remaining degree can be spent on an additive monomial;
all additive monomials of the same total degree restrict to scalar
multiples of the same power of $t$.  Rational independence of the $a_i$
makes the frequencies distinct.  Hence

\[
N_R=\dim E_R=
\sum_{\substack{m\in\mathbf Z^n\\\|m\|_1\le R}}
       (R-\|m\|_1+1).                                  \tag{1.2}
\]

In particular $N_R=\Theta_n(R^{n+1})$.

## 2. A polynomial-denominator accumulating grid

For the frequencies in (1.1),

\[
\max_{m,m'}|(m-m')\cdot a|
 \le 2R\|a\|_\infty.                                  \tag{2.1}
\]

Choose

\[
Q_R>
\max\left\{R(N_R-1),\,{R\|a\|_\infty\over\pi}\right\}. \tag{2.2}
\]

Then Note 1606 shows that

\[
q_{R,j}=1+{j\over Q_R},\qquad 0\le j<N_R,              \tag{2.3}
\]

is unisolvent for $E_R$, and

\[
|q_{R,j}-1|<1/R.                                       \tag{2.4}
\]

Thus the concatenated blocks converge to $1$.  Moreover

\[
Q_R=O_{P,n}(R^{n+2}),                                  \tag{2.5}
\]

where the constant depends only on the fixed direction $a$ and $n$.
This replaces the exponential denominator forced by the optional radius
$2^{-R}$ in Note 1607.  It does not require an arithmetic lower bound for
the confluent determinant, because its exact factorization already proves
nonvanishing.

## 3. Comparison with the full correspondence envelope

For one grid point with numerator and denominator at most a constant
multiple of $Q_R$, use the graph presentation from Note 1606.  Its $n$
toric binomials have degree $O(Q_R)$ and its additive equations are linear.
Bezout followed by projection gives

\[
\deg T_q(V)\ll_{n}\deg(V)Q_R^n,                       \tag{3.1}
\]

and the corresponding Chow-height bound is

\[
h(T_q(V))\ll_{n,V}Q_R^n\log(2Q_R).                    \tag{3.2}
\]

Taking the union of the $N_R$ packets in the block yields

\[
\deg W_R
 =O_{P,n,V}\!\left(R^{\,n^2+3n+1}\right),             \tag{3.3}
\]

\[
h(W_R)
 =O_{P,n,V}\!\left(R^{\,n^2+3n+1}\log R\right).       \tag{3.4}
\]

The exponents follow from

\[
N_R=O(R^{n+1}),\qquad Q_R=O(R^{n+2}).                  \tag{3.5}
\]

By contrast, the sampling theorem proves only that every envelope of
dimension at most $n$ containing the block has degree greater than $R$.
Therefore the comparison is now polynomial against polynomial, but the
available universal upper exponent is much too large:

\[
R<\deg W_R\ll R^{\,n^2+3n+1}.                         \tag{3.6}
\]

There is no contradiction.

## 4. Exact target left by the exponent ledger

The exponential-scale mismatch in Note 1607 was an artefact of an overly
small neighbourhood.  The genuine obstruction is a power-saving problem.
Any one of the following would advance the proof:

1. compress the $N_R$ full correspondence packets to a dimension-$\le n$
   envelope of degree $O(R^{1-\eta})$ for some $\eta>0$;
2. strengthen analytic sampling so that a block of denominator
   $O(R^{n+2})$ excludes envelopes of degree comparable to the right side
   of (3.3);
3. exploit the common origin in one defect-one variety $V$ to replace the
   componentwise factor $Q_R^n$ by a bound uniform in $Q_R$;
4. retain one toric equation in an $(n+1)$-dimensional fixed envelope, as
   isolated in Note 1604.

Items 1 and 3 are arithmetic/exceptional-intersection compression
statements.  Item 2 is a substantially stronger zero estimate than ordinary
finite-dimensional unisolvence.  None follows from differential
Ax--Schanuel alone.

The checker `tools/check-polynomial-grid-envelope-exponents.py` verifies the
exact lattice count (1.2), its degree, the grid bounds, and the exponents in
(3.3)--(3.4).
