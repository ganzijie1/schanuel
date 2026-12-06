# Note 1546. The `t`-generating function collapses before exponential ECT and least space

The proposed exponential-system route contains a useful generating identity,
but its apparent distinct exponentials cancel before the Ferrers coefficients
are formed.  The resulting functions are ordinary polynomials in `t`, not a
nondegenerate confluent exponential system.  Their polynomial Wronskians
restate characteristic-zero rank; they do not control the arithmetic Fitting
ideal.  The related de Boor--Ron least-space formulation is exact as a dual
rephrasing, but its constraint space is not `D`-invariant and its Hilbert
function is the original tail-rank computation.

## 1. Fixed-fibre generating function

Fix a fibre `s`, put

\[
 m=D-s+1,qquad Q_s(K)=\prod_{k=0}^s(K-k)^m,
\]

and let \(L_{s;k,j}(K)\), \(0\le k\le s\), \(0\le j<m\), be the
confluent cardinal polynomials normalized by

\[
 L_{s;k,j}(u+z)\equiv
 \delta_{ku}{z^j\over j!}\pmod {z^m}.                \tag{1.1}
\]

The periodic rows of Note 1530 are

\[
 H_{s,r}(K)=\sum_{k=0}^sL_{s;k,r}(K),                \tag{1.2}
\]

so their generating function is

\[
 \boxed{
 H_s(t,K)=\sum_{r=0}^{m-1}H_{s,r}(K)t^r
          =\sum_{k=0}^s\sum_{j=0}^{m-1}
             t^jL_{s;k,j}(K).}                       \tag{1.3}
\]

It satisfies exactly

\[
 H_s(t,k+z)\equiv e^{tz}\pmod {z^m}.                \tag{1.4}
\]

Most importantly,

\[
                         \deg_tH_s<m.                 \tag{1.5}
\]

Thus the node condition does not produce an infinite exponential function
of `t`; it produces its finite jet polynomial.

## 2. Where the apparent exponentials go

The same cardinal formula can be written suggestively as

\[
 H_s(t,K)=\sum_{k=0}^s\sum_{j=0}^{m-1}
 e^{-kt}\left.
 {\partial^j\over\partial X^j}e^{tX}\right|_{X=k}
 L_{s;k,j}(K).                                      \tag{2.1}
\]

But each purported exponential coefficient is identically

\[
 e^{-kt}\left.\partial_X^je^{tX}\right|_{X=k}=t^j. \tag{2.2}
\]

Equation (2.1) therefore collapses term by term to (1.3).  This is stronger
than cancellation after taking a determinant: the different exponents never
survive as functions of `t`.

The smallest nontrivial confluent example is already `s=1,m=2`.  Direct
cardinal interpolation gives

\[
 H_1(t,K)=1+t(2K^3-3K^2+K).                          \tag{2.2a}
\]

The apparent four-dimensional system
\(\{1,t,e^{-t},te^{-t}\}\) has collapsed to the two-dimensional polynomial
space spanned by `1,t`.  Thus failure of the multi-exponential ECT
interpretation occurs before any high-tail truncation or Newton gluing.

Distinct exponential-polynomial blocks are linearly independent over
polynomials.  Hence a polynomial \(F(t)\) cannot have a nontrivial identity

\[
 F(t)=\sum_{k=0}^sA_k(t)e^{-kt}                     \tag{2.3}
\]

with polynomial \(A_k\), unless \(A_k=0\) for every \(k>0\).  The only
honest exponential multi-index left by (1.3) is the one-block index at
exponent zero.

## 3. Global Newton transport and the high coefficients

Let \(\sigma_0,\ldots,\sigma_D\) be the central fibre ordering and

\[
 C_v(S)=\prod_{u<v}(S-\sigma_u).
\]

By linearity, Note 1509's recursion may be applied directly to (1.3):

\[
\begin{aligned}
c_v(t,K)&\equiv
{H_{\sigma_v}(t,K)-\sum_{u<v}c_u(t,K)C_u(\sigma_v)
 \over C_v(\sigma_v)}
 \pmod {Q_{\sigma_v}(K)},\\
P_t(K,S)&=\sum_{v=0}^Dc_v(t,K)C_v(S).                \tag{3.1}
\end{aligned}
\]

All operations in (3.1) are `t`-independent linear maps.  Consequently

\[
 P_t=\sum_{r=0}^DP_r(K,S)t^r                         \tag{3.2}
\]

is still polynomial in `t`.  For every Ferrers cell,

\[
 \boxed{
 F_{q,w}(t):=[K^qS^w]P_t
 =\sum_{r=0}^D [K^qS^w]P_r\,t^r.}                  \tag{3.3}
\]

Combining (2.1) and (3.1) gives an explicit, though redundant,
exponential-polynomial display

\[
 F_{q,w}(t)=
 \sum_{v,u,k,j}\alpha_{q,w;v,u,k,j}
 e^{-kt}\left.\partial_X^je^{tX}\right|_{X=k}
 =\sum_{v,u,k,j}\alpha_{q,w;v,u,k,j}t^j,            \tag{3.4}
\]

where the rational constants \(\alpha\) are obtained by the displayed
remainder recursion (3.1) and the explicit cardinal polynomials (1.1).
Their denominators are products of factorials and node differences, hence
have prime support at most `D`.  Formula (3.4) is the requested explicit
representation, and also shows why it is not a genuine multi-exponential
system.

## 4. ECT and normal multi-indices

The classical family

\[
 \{t^ae^{-kt}:0\le k\le s,\ 0\le a<m_k\}           \tag{4.1}
\]

with distinct real exponents is an extended complete Chebyshev system on
the real line.  It is not the system occurring in (3.3): all blocks with
`k>0` have vanished.  At a fixed fibre the data occupy only the diagonal
`m`-dimensional subspace

\[
 (t^j)_{k,j},\qquad 0\le j<m,                       \tag{4.2}
\]

inside the full `(s+1)m`-dimensional confluent node space.  Therefore the
putative multi-index `(m,m,...,m)` is not normal data for this problem.  At
most one has the ordinary polynomial index `(m,0,...,0)`.

For the actual rows `r=1,...,R`, choose `R` high columns and divide their
truncated generating functions by the common factor `t`.  If their
coefficient matrix is \(A=(a_{rj})_{0\le r<R}\), then

\[
 G_j(t)=\sum_{r=0}^{R-1}a_{rj}t^r,
\qquad
 W(G_1,\ldots,G_R)=det(A)\prod_{r=0}^{R-1}r!.       \tag{4.3}
\]

The checker verifies (4.3) symbolically for `D=8,12`.  Thus any already
nonsingular selected minor becomes a polynomial ECT basis.  This is an
equivalence, not a proof of that minor: declaring the columns normal is
exactly declaring \(\det A\ne0\).

Without division by `t`, all selected `r>=1` functions have a common zero:

\[
 W(tG_1,\ldots,tG_R)=t^R W(G_1,ldots,G_R).          \tag{4.4}
\]

They are not an ECT system on an interval containing zero in that raw
normalization.

## 5. What Note 1535's sign failure means

There are two different questions.

Over `R`, the failure of entrywise or total positivity in Note 1535 is
partly a basis phenomenon.  Once an `R`-minor is known nonzero, arbitrary
real row and column changes can turn it into the identity, and (4.3) gives
the standard polynomial ECT space.

For the arithmetic theorem it is a substantive obstruction.  The allowed
changes must preserve the chosen Ferrers prefix and be unimodular over
\(A_D=\mathbf Z[1/D!]\).  Such changes preserve the maximal-minor Fitting
ideal.  At `D=21` the first square high-tail Wronskian is nonzero over
`Q` and `R`, yet its determinant has `23`-adic valuation one; the first six
maximal minors still generate `(23)` in `A_21`.  No real ECT argument sees
or removes this vertical prime.

Hence Note 1535 is not evidence that the underlying characteristic-zero
space lacks a good basis.  It is evidence that the natural integral prefix
does not inherit the sign-regular basis needed to deduce an arithmetic unit
minor.

## 6. The de Boor--Ron least-space proposal

Index the full triangular node functionals by `(s,k,i)`.  Their exponential
symbols are

\[
                         X^i e^{kX+sY}.                \tag{6.1}
\]

Let `E` be their span.  The diagonal jet vectors are

\[
 U_r(s,k,i)=\delta_{ir},\qquad 1\le r\le R,
\]

and let

\[
 C=\left\{\sum a_{s,k,i}X^ie^{kX+sY}:
       \sum_{s,k}a_{s,k,r}=0\quad(1\le r\le R)\right\}. \tag{6.2}
\]

This is indeed the codimension-`R` annihilator of the diagonal jet space.
For the full evaluation isomorphism, the desired statement has the exact
dual form

\[
 W_R\cap\Pi_{<T}=0
 \quad\Longleftrightarrow\quad
 C\text{ is total on }\Pi_{<T}.                      \tag{6.3}
\]

So the least-term filtration of `C` can compute the missing dimension.
However `C` is not `D`-invariant.  For example, when the indicated nodes
exist,

\[
 g=X-Xe^{X+Y}\in C,
\qquad
 \partial_Xg=1-(1+X)e^{X+Y}\notin C,                \tag{6.4}
\]

because the sum of the `i=1` coefficients changes from zero to `-1`.
Likewise `Y`-differentiation introduces node-weighted sums.  Thus `C` is
not a direct sum of lower multiplicity spaces at the nodes, and the usual
confluent least-space Hilbert function cannot be read from the multiplicity
diagram.

One may still form the least terms of `C`.  In degree cutoff `T`, their
dimension is the rank of the Taylor coefficient matrix

\[
 \left(
 {q!\over(q-i)!}k^{q-i}s^v
 \right)_{a\in C,\ q+v<T},                           \tag{6.5}
\]

after imposing the sum-zero relations (6.2).  But (6.5) is the transpose
dual of the same periodic-Hermite tail matrix.  Computing its Hilbert
function is therefore an exact reformulation of the missing rank, not a
shortcut around it.

For `D=5,8` the checker constructs `C` and verifies that (6.5) has full
column rank below the prescribed `T`; on the full Ferrers space its defect
is exactly `R`.  These are finite audits only.  A useful least-space theorem
would still have to prove a new weighted-totality statement for the globally
coupled, non-`D`-invariant space (6.2).

## 7. Which route is worth continuing

The complete Newton normal form is the stronger primary route.  It preserves
the actual Ferrers prefix, the `A_D` lattice, forced row contents, and the
maximal-minor Fitting ideal; it also retains the global cross-fibre correction
which is invisible in a one-fibre ECT model.  Its next computational-algebra
target is a parameterized cofactor recurrence or Bezout/subresultant identity
for consecutive high columns.

Least interpolation remains useful as a dual diagnostic: its pivot degrees
can reveal where missing dimensions first occur and may suggest an initial
module.  But because `C` is not `D`-invariant, proving its required Hilbert
function currently amounts to proving the original Newton tail-rank theorem.
It should therefore support, rather than replace, the full Newton recursion.

`tools/check-generating-function-ect-least-space.py` verifies (1.1)--(2.2),
the small-degree Wronskians (4.3)--(4.4), the `D=21` arithmetic obstruction,
the finite totality checks, and the failure (6.4).
