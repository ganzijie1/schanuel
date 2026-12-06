# Note 1675. The first extra jet is a Schur complement of the divided-difference matrix

## 1. The exact first-layer map

Put

\[
 Q(X)=\prod_{n=1}^S(X-x_n),\qquad N=ST,
\]

and let \(h_\beta\), of degree below \(N\), be the confluent Hermite
representative of \(X^\beta\) modulo \(Q^T\).  The remainder formula is

\[
 X^\beta-h_\beta(X)=Q(X)^T d_\beta(X),\qquad
 d_\beta(x_n)=D_n(\beta),                                      \tag{1.1}
\]

where

\[
 D_n(\beta)=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\beta .     \tag{1.2}
\]

Consequently, if \(c=(c_\beta)\) is an actual orbit--Hermite kernel
vector,

\[
 \sum_\beta c_\beta h_\beta=0,
\]

then its first surviving layer is exactly

\[
 {\sum_\beta c_\beta X^\beta\over Q(X)^T}\bigg|_{X=x_n}
 =\sum_\beta c_\beta D_n(\beta).                              \tag{1.3}
\]

The Euler jet of order \(T\) differs from (1.3) by the explicit nonzero
row factor

\[
 T!\bigl(x_nQ'(x_n)\bigr)^T.                                  \tag{1.4}
\]

Thus the matrix \(D=(D_n(\beta))\) is not merely analogous to the
primitive mixed cancellation problem: it is the first graded map on the
Hermite kernel, before integral content is chosen.

## 2. Pivoting gives a literal Schur complement

Let \(M_T\) be the \(N\)-row matrix of the first \(T\) jets and let
\(E\) be the next \(S\) Euler-jet rows.  Choose \(N\) pivot columns
\(P\), write the remaining columns as \(R\), and suppose
\(B=(M_T)_P\) is invertible.  Then a field-valued kernel frame is

\[
 C=\begin{pmatrix}-B^{-1}(M_T)_R\\ I\end{pmatrix},
\]

and the first extra-jet matrix is the Schur complement

\[
 \mathcal S=EC=E_R-E_PB^{-1}(M_T)_R.                            \tag{2.1}
\]

For \(k\) selected extra rows and \(k\) nonpivot columns, Sylvester's
identity gives

\[
 \det\!\left((\det B)\mathcal S_{A,R'}\right)
 = (\det B)^{k-1}
 \det\begin{pmatrix}B&(M_T)_{R'}\\E_{A,P}&E_{A,R'}\end{pmatrix}.
                                                                    \tag{2.2}
\]

If the pivots are the polynomial frequencies \(0,1,\ldots,N-1\), then
their Hermite errors vanish identically.  After removing the row factors
(1.4), (2.1) is precisely

\[
 \mathcal S_{n,\beta}=D_n(\beta).                               \tag{2.3}
\]

This proves the desired determinant correspondence over the field.  It
does **not** identify the integral primitive determinant automatically.
Clearing \(B^{-1}\) inserts powers of \(\det B\), while saturation may
remove only the gcd shared by all relevant maximal minors.  Equality
between that Fitting content and the visible confluent Vandermonde is a
separate arithmetic statement.

## 3. The jet-ideal normal form gives the same map

Let \(H=H_{S,T}\) be the Hermite representative of \(X^\alpha\).  Note
1665 gives

\[
 I_T=(Q^T,Y-H).
\]

Writing

\[
 P=Q^TA+(Y-H)B_1
\]

and restricting to \(Y=X^\alpha\) gives at the first extra layer

\[
 {P(X,X^\alpha)\over Q(X)^T}\bigg|_{x_n}
 =A(x_n,x_n^\alpha)+D_n(\alpha)B_1(x_n,x_n^\alpha).             \tag{3.1}
\]

For a monomial \(X^iY^j\), the representative
\(X^iH^j\bmod Q^T\) therefore has residual

\[
 i,j\text{-residual at }x_n
 =j x_n^{i+(j-1)\alpha}D_n(\alpha)                              \tag{3.2}
\]

up to the algebraic \(Q^T\)-multiple used to reduce its degree below
\(N\).  That last multiple is exactly what turns (3.2) into the canonical
\(D_n(i+j\alpha)\).  Hence the apparently rank-one formula (3.2) does
not collapse the canonical mixed matrix; its reduction term is the
Schur-complement correction in (2.1).

## 4. Two centres: the first mixed square factors explicitly

Take \(T=1\), \(x_1=b,x_2=b^2\), \(t=b^\alpha\), polynomial pivots
\(1,X\), and nonpivots \(X^\alpha,X^{\alpha+1}\).  Direct elimination
gives

\[
 \det\bigl(D_n(\alpha+j)\bigr)_{n=1,2;\,j=0,1}
 ={t^2\{b(t-1)^2-\alpha^2t(b-1)^2\}
 \over b^4(b-1)^3}.                                             \tag{4.1}
\]

Writing \(b=e^L\), the brace divided by \(bt\) is

\[
 4\{\sinh^2(\alpha L/2)-\alpha^2\sinh^2(L/2)\}.                \tag{4.2}
\]

It is strictly negative for \(0<\alpha<1\).  Thus the first square is
nonzero with a controlled sign.  Equation (4.1) is also exactly the
Schur determinant of the four-by-four value/Euler-derivative alternant,
divided by \(\prod_n x_nQ'(x_n)\).

## 5. Three centres: a genuine second factor already appears

For \(T=1\), \(x_n=b^n\), polynomial pivots \(1,X,X^2\), and nonpivots
\(X^\alpha,X^{\alpha+1},X^{\alpha+2}\), put

\[
 F_1=-\alpha b^2t+\alpha t+bt^2-b
\]

and

\[
\begin{split}
 F_2={}&\alpha^2b^3t-\alpha^2b^2t-\alpha^2bt+\alpha^2t\\
 &+\alpha b^2t^2-\alpha b^2-\alpha bt^2+\alpha b\\
 &-2b^2t^2+4b^2t-2b^2-2bt^2+4bt-2b.
\end{split}
\]

Then exact symbolic elimination yields

\[
 \det\bigl(D_n(\alpha+j)\bigr)_{n=1,2,3;\,j=0,1,2}
 ={t^4F_1F_2\over b^{10}(b-1)^6(b+1)^3}.                        \tag{5.1}
\]

The first factor is

\[
 F_1=2bt\{\sinh(\alpha L)-\alpha\sinh L\}.                     \tag{5.2}
\]

The new factor \(F_2\) is the first explicit warning that the
three-centre primitive residual is not just a product of the elementary
two-centre factors.  For \(0<\alpha<1\), nonvanishing of the complete
confluent alternant follows from the extended Chebyshev property of the
six distinct real frequencies.  More precisely, interleaving the three
value/derivative row pairs costs sign \((-1)^3\), and changing the column
order

\[
 (0,1,2,\alpha,\alpha+1,\alpha+2)
 \longmapsto(0,\alpha,1,\alpha+1,2,\alpha+2)
\]

costs the same sign.  The complete alternant and its Schur determinant
are therefore positive.  Since
\(\prod_nx_nQ'(x_n)<0\), (5.1) is negative; in particular (5.2) is
negative and \(F_2>0\) in this chamber.  Formula (5.1), however, is a
factorization at one layer, not a uniform arithmetic lower bound for its
primitive part.

## 6. What total positivity would and would not finish

Suppose one proves that the normalized first-layer matrix \(D) is
strictly totally positive (or sign regular) for the needed frequency
order.  This would prove:

1. every square first-layer Schur minor in that chamber is nonzero;
2. the corresponding kernel directions cannot survive one more complete
   jet layer;
3. their signs are stable under real specialization.

It would still not by itself prove the selected-place estimate.  Three
additional inputs remain:

1. **Quantitative minors.** Strict positivity permits arbitrarily small
   determinants.  To bound an arbitrary primitive kernel vector one
   needs a lower bound for the relevant smallest singular value, or for
   a determinant together with uniform upper bounds for all cofactors.
2. **Primitive content.** The field identity (2.2) retains
   \((\det B)^{k-1}\).  One must prove exactly which collision,
   factorial, and frequency-Vandermonde factors disappear under integral
   saturation.  Otherwise the familiar quadratic logarithmic loss
   remains.
3. **Higher layers.** If the kernel has more than \(S\) directions, the
   first extra layer cannot be injective.  Iterating the Schur complement
   introduces higher repeated-node divided differences and minors of the
   preceding residual blocks.  Total positivity of the single matrix
   \((D_n(\beta))\) does not control this tower automatically.

The exact gain is therefore finite but real: the actual first primitive
cancellation problem has been reduced to a Schur minor of \(D\), modulo
one explicit Fitting-content question.  For two centres this minor has a
closed sign formula; for three centres the first square has the exact
factorization (5.1).  The remaining bridge is a quantitative,
content-aware theorem for the whole iterated Schur tower, not merely
nonvanishing or sign of the first \(D\)-matrix.

`tools/check-first-extra-jet-schur.py` verifies (1.1)--(1.4) in small
cases, the block determinant identity, and the exact formulas (4.1) and
(5.1).
