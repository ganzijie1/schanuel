# Note 1784. The second Smith layer is a short orthogonal-lattice vector

## 1. Result

After Note 1780, write the remaining exact system as

\[
 L_nx=c_+={v\over q},                                  \tag{1.1}
\]

where `v in Z^n`, `q>0`, and `gcd(q,v_1,...,v_n)=1`.
This note proves an unconditional second-layer cancellation.

Choose a primitive vector

\[
 \lambda\in\Lambda(v):=
 \{w\in\mathbf Z^n:w^Tv=0\}.                          \tag{1.2}
\]

Put

\[
 r^T=\lambda^TL_n,qquad
 C_{n,2}=\gcd(r_1,\ldots,r_n),qquad a^T=r^T/C_{n,2}.  \tag{1.3}
\]

Since `L_n` is invertible, `r` is nonzero, and `a` is primitive.  There
are unimodular row and column transformations giving

\[
 U L_nV=
 \begin{pmatrix}C_{n,2}&0\\ *&L_{n,2}\end{pmatrix},
 \qquad Uv=\binom0{v_2}.                               \tag{1.4}
\]

Consequently the correct weighted augmented content satisfies

\[
 \boxed{
 \widehat\Delta_n(L_n,v/q)
 =|C_{n,2}|\widehat\Delta_{n-1}(L_{n,2},v_2/q).}       \tag{1.5}
\]

Thus the second Smith layer cancels from the primitive affine tuple for
every `n`.  This is an existence and exact-minor theorem.  The generic
Euclidean completion is too large, but Section 5 records why this is an
algorithmic defect rather than a one-layer obstruction.

## 2. Proof of the exact cancellation

Because `lambda` is primitive, it extends to a matrix
`U in GL_n(Z)` whose first row is `lambda^T`.  Equation (1.2) makes the
first coordinate of `Uv` zero.  The first row of `UL_n` is `r^T`.

Since `a` is primitive, Bezout gives `V in GL_n(Z)` with

\[
 a^TV=(1,0,\ldots,0).                                  \tag{2.1}
\]

This proves (1.4).  Replacing the first column by `Uv` gives determinant
zero.  Every other replacement minor and the base coordinate
`q det(UL_nV)` contain `C_(n,2)`.  Expansion along the first row gives
(1.5), exactly as in Note 1780.  Unimodular row and column operations only
apply unimodular combinations to the homogeneous Cramer coordinates, so
their gcd is unchanged.

This proves a genuine second replacement-column cancellation, not merely
divisibility of `det L_n`.

## 3. A short annihilator exists

Take `v` primitive after removing its integer gcd.  The orthogonal lattice
`Lambda(v)` has rank `n-1` and determinant `||v||_2`.  Minkowski's first
theorem gives a nonzero primitive `lambda` with

\[
 \log\|\lambda\|_\infty
 \le {\log\|v\|_2\over n-1}+O(\log(n+1)).             \tag{3.1}
\]

The collision jets, the fixed two-by-two inverse, and the transformations
of Note 1778 give

\[
 h(v)=O(n^2(\log(n+1)+h(b))).                          \tag{3.2}
\]

Therefore a shortest second-layer annihilator satisfies

\[
 \boxed{
 h(\lambda)=O(n(\log(n+1)+h(b))).}                    \tag{3.3}
\]

Moreover the entries of `L_n` have quadratic height, so

\[
 h(r),h(a)=O(n^2(\log(n+1)+h(b))).                    \tag{3.4}
\]

The unresolved issue is not the annihilator or primitive row.  A single
low-height completion is available from the primitive-matrix completion
theorem recalled in Section 5.  What remains is uniform control of the
whole flag, or equivalently of the one-dimensional kernel in the
simultaneous collapse below.

## 4. Exact packets through `n=6`

At `b=3`, LLL-shortened exact annihilators for the second layer have the
following sizes.  `V_E` denotes the straightforward sequential extended-
Euclid completion of the primitive row `a`.

\[
\begin{array}{c|rrrrr}
n&2&3&4&5&6\\ \hline
h_2(\lambda)&7&13&21&26&34\\
h_2(C_{n,2})&28&37&54&66&91\\
h_2(a)&5&22&37&64&88\\
h_2(V_E)&5&34&93&220&395.
\end{array}                                             \tag{4.1}
\]

For example, at `n=2`,

\[
 \lambda=(-111,-5),qquad
 \lambda^TL_2=156764160(29,-14),                       \tag{4.2}
\]

and

\[
 156764160=2^{11}3^7\,5\,7.
\]

Equation (4.2) is an explicit second-layer replacement row; its content
cancels by (1.5).

The first three rows of (4.1) are compatible with the quadratic target.
The last row is not: the naive completion already costs 395 bits at
`n=6`.  If one applies generic Euclid recursively to every remaining
zero-right-side row, the largest transformation coefficient has bit size

\[
 4, 39, 189, 666, 1732
 \quad(n=2,3,4,5,6).                                   \tag{4.3}
\]

The corresponding primitive affine heights are only

\[
 39, 61, 93, 128, 171.                                \tag{4.4}
\]

Thus generic recursive Hermite/Euclid elimination is demonstrably the
wrong height invariant.  These finite values do not prove an asymptotic
lower bound for every completion; they are a strict counterexample to the
specific sequential algorithm.

## 5. What completion theory closes, and what it does not

Chen--Feng--Liu--Wu prove that a primitive `k` by `n` integer matrix `A`
can be completed by a Las Vegas algorithm to a unimodular matrix `U` with

\[
 \|U\|\le n^{O(1)}\|A\|,                              \tag{5.1}
\]

in expected softly `O(n^omega log ||A||)` bit operations; see
[arXiv:2105.05383](https://arxiv.org/abs/2105.05383) and the theorem on
page 47 of the authors' presentation.  Applied to a reduced primitive
basis of `ker_Z(a)`, this gives a matrix whose transpose is a `V` in
(2.1), with

\[
 h(V)=O(h(a)+\operatorname{polylog}(n)).               \tag{5.2}
\]

Thus **the single second-layer completion is not open**.  The large
values in the last row of (4.1) diagnose only sequential extended Euclid.

There is also an exact simultaneous collapse.  Put `g=gcd(v)`.  Since
`v/g` is primitive, choose `U in GL_n(Z)` such that

\[
 Uv=g e_n.                                             \tag{5.3}
\]

The first `n-1` rows `A` of `UL_n` have rank `n-1`.  If `w` is the
primitive generator of `ker_Z(A)`, complete `w` to the last column of a
unimodular `V`.  Then

\[
 UL_nV=\begin{pmatrix}H&0\\ *&c\end{pmatrix},
 \qquad Uv=(0,\ldots,0,g)^T,                           \tag{5.4}
\]

and the complete weighted Cramer tuple is, up to signs and ordering,

\[
 \det(H)(qc,0,\ldots,0,g).                            \tag{5.5}
\]

Hence every layer except the final one cancels at once:

\[
 \widehat\Delta_n(L_n,v/q)
 =|\det H|\gcd(qc,g).                                  \tag{5.6}
\]

This does not yet prove the desired height bound.  Indeed

\[
 \mathbf Qw=L_n^{-1}\mathbf Qv,                       \tag{5.7}
\]

so `w` is exactly the primitive numerator direction of the special
solution.  Bounding the last column of `V`, or the final scalar `c`, at
quadratic height is equivalent to the particular-solve problem; using a
generic cofactor bound costs an extra factor `n`.  Thus (5.4) is a sharp
one-dimensional reformulation, not a shortcut around the missing lemma.

## 6. Full primitive data and the remaining candidate

Using local Taylor coefficients instead of the full `q` polynomial gives
the special solutions through `n=6`.  Their transformed primitive
denominator coordinates at `b=3` are

\[
\begin{array}{c|rrrrrr}
n&1&2&3&4&5&6\\ \hline
h_2&19&39&61&93&128&171,\\
\text{denominator}
&2^{11}3^5
&2^{23}3^{10}
&2^{35}3^{16}
&2^{52}3^{24}5
&2^{68}3^{33}5^3
&2^{92}3^{42}5^4 7.
\end{array}                                             \tag{6.1}
\]

There is still no cubic primitive obstruction.

The viable all-`n` candidate can be stated in either equivalent form:

> **Balanced flag / final-kernel lemma.**  The successive short orthogonal
> rows admit a cumulative completion of logarithmic height
> `O(n^2(log(n+1)+h(b)))`; equivalently, the primitive generator `w` in
> (5.7) and the scalar `c` in (5.4) have that height.

Note 1784 proves the second cancellation and the shortness of its
annihilator, and existing completion theory closes each isolated layer.
It does not prove the cumulative/final-kernel lemma.

## 7. Exact checker

`tools/check-second-layer-orthogonal-cancellation.py` computes the local
collision jets without constructing the full `q` polynomial, recovers the
special solutions through `n=6`, verifies the second-layer annihilators
and exact block/minor cancellation, verifies the simultaneous collapse,
and audits (4.1) and (6.1).
