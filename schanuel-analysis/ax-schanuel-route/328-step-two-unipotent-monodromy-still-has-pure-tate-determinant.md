# Step-two unipotent monodromy still has a pure-Tate determinant

## Why this is the next candidate

Note 326 showed that the external product of two rank-two Kummer branch
systems has only a pure-Tate rectangular determinant.  The smallest
genuinely noncommutative replacement is the step-two unipotent fundamental
group of

\[
\mathbb P^1\setminus\{0,1,\infty\}.
\]

Its period coordinates contain two logarithms and the two orderings of a
length-two iterated integral.  The shuffle relation is

\[
XY=I_{01}+I_{10}.
\]

Thus the product of logarithms is present inside one nondecomposable mixed
Tate packet rather than as an external tensor product.  The question is
whether noncommutative monodromy leaves an endpoint-dependent determinant
after the universal Tate content is removed.

## Heisenberg branch action

Put (t=2\pi i).  Choose conventions in which a deck element of the
step-two Heisenberg lattice has integer coordinates ((m,n,k)) and acts by

\[
\begin{aligned}
X'&=X+mt,\\
Y'&=Y+nt,\\
I_{01}'&=I_{01}+ntX+kt^2.
\end{aligned}
\]

The shuffle relation then forces

\[
I_{10}'=I_{10}+mtY+(mn-k)t^2.
\]

Changing loop orientations or interchanging left and right monodromy only
changes signs and replaces (k) by (k+cmn); it does not affect the
determinant conclusion below.

For completeness, this action is the multiplication law of the
Heisenberg group

\[
g(x,y,z)=
\begin{pmatrix}
1&x&z\\
0&1&y\\
0&0&1
\end{pmatrix},
\qquad
g(x,y,z)g(a,b,c)=g(x+a,y+b,z+c+xb),
\]

after choosing an integral lift of the central coordinate.

## Exact five-column determinant

Use the weight-two filtered period vector

\[
W=(t^2,tX,tY,I_{01},I_{10}).
\]

Normalize

\[
x=X/t,qquad y=Y/t,qquad a=I_{01}/t^2,qquad
b=I_{10}/t^2=xy-a.
\]

At a branch labelled by ((m,n,k)), the row (t^{-2}W_{m,n,k}) is

\[
\bigl(1, x+m, y+n, a+nx+k, b+my+mn-k\bigr).
\]

Let (S=\{(m_j,n_j,k_j):1\le j\le5\}) be any five branch labels and let
(D_S) be the determinant of the five corresponding rows.  Column
operations with determinant one transform those rows to

\[
\bigl(1,m_j,n_j,k_j,m_jn_j\bigr).
\]

Indeed, relative to the label-function basis
((1,m,n,k,mn)), the five normalized period columns have coefficient
matrix

\[
\begin{pmatrix}
1&x&y&a&b\\
0&1&0&0&y\\
0&0&1&x&0\\
0&0&0&1&-1\\
0&0&0&0&1
\end{pmatrix},
\]

whose determinant is one.  Therefore

\[
\boxed{
D_S=t^{10}
\det\bigl(1,m_j,n_j,k_j,m_jn_j\bigr)_{j=1}^{5}.}
\]

This identity is exact.  In particular it contains no (X,Y,I_{01}), or
(I_{10}).

For the labels

\[
(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),
\]

the integer determinant is one, so (D_S=(2\pi i)^{10}).  If the central
coordinate is omitted, the orbit functions have rank at most four; the
central commutator supplies the missing rank, but supplies only a Tate
period.

## Interpretation

**THEOREM.**  The full step-two Heisenberg monodromy packet has a
basepoint-independent determinant.  After its universal Tate factor and
integer label determinant are divided out, the residual is one.

This strengthens the obstruction in note 326.  There the determinant was
pure Tate because the two Kummer systems decomposed as an external
product.  Here the monodromy is genuinely noncommutative and the central
coordinate couples the two logarithms, yet the same endpoint cancellation
persists.  Geometrically, translating a point of a unipotent torsor changes
the coordinate columns by a unipotent matrix of determinant one.

The product (XY) has not disappeared from the period algebra: it is the
shuffle sum (I_{01}+I_{10}).  What disappears is its ability to survive
in a determinant formed only from a complete deck orbit of the canonical
filtered coordinate vector.

## Consequence for dilogarithm identities

For example Euler's identity gives

\[
\operatorname{Li}_2(1/3)+\operatorname{Li}_2(2/3)
=\frac{\pi^2}{6}+\log2\log3-(\log3)^2.
\]

This embeds the target product into weight-two mixed Tate periods at
rational endpoints.  But the determinant identity above shows that merely
adjoining both length-two iterated integrals and all their monodromy
branches cannot yield an irrationality certificate: the normalized branch
determinant is independent of the endpoint values appearing in Euler's
identity.

## Revised target

**BARRIER.**  Neither decomposability nor commutativity is the fundamental
reason for the pure-Tate residual.  The deeper obstruction is using a
complete homogeneous coordinate vector of a unipotent torsor and only its
deck translations.

Any useful mixed-Tate determinant must therefore break at least one of
these conditions in an arithmetic, controlled way.  Concrete options are:

1. use endpoint evaluation at several distinct rational points linked by
   functional equations, rather than branches of one endpoint;
2. use a non-square filtered minor whose omitted coordinates create a
   residual, while proving that the omitted-coordinate denominator cost
   does not cancel the gain;
3. couple monodromy with Frobenius or another arithmetic operator that is
   not a translation inside the same complex unipotent torsor;
4. construct a Pade packet, as in note 327, whose rows are approximants
   rather than deck translates.

The first option is now the most geometric continuation: dilogarithm
functional equations relate distinct algebraic endpoints and may evade
the basepoint-translation determinant identity.  It must still overcome
the explicit endpoint height deficit found in note 327.
