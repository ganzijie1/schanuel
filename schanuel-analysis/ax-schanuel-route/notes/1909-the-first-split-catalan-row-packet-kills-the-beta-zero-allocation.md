# Note 1909. The first split Catalan row packet kills the beta zero allocation

## 1. Reflection gives an exact channel quota

Retain the split lift of Notes 1895--1896.  Its row matrix is

\[
 X=[U_P\;U_D],\qquad
 (U_P)_{r,m}=A(P_rt^m),\quad (U_D)_{r,m}=B(D_rt^m).
 \tag{1.1}
\]

For every reflected pair contained in the row interval,

\[
 P_{g-d}=P_{g+d},\qquad D_{g-d}=-D_{g+d}.              \tag{1.2}
\]

Replacing the two rows by their sum and difference separates the channels:

\[
 (P,D),(P,-D)\longmapsto (2P,0),(0,2D).               \tag{1.3}
\]

The determinant of this two-row operation is (2).  Thus every reflected
pair contributes one forced (P)-row, one forced (D)-row, and one exact
factor (2) to a nonzero mixed row minor.  In particular a pure (P)
allocation is zero as soon as one reflected pair is present.  This is a
support theorem, not a valuation estimate.

For a centred packet (n=2g+1), (1.3) gives the complete formula: a minor is
zero unless it selects (g+1) (P)-features and (g) (D)-features, and in
the nonzero case

\[
 \det X_S=\epsilon(S)2^g
 \det\bigl(A(P_dt^{m})\bigr)_{0\le d\le g,m\in M_P}
 \det\bigl(B(D_dt^{m})\bigr)_{1\le d\le g,m\in M_D}.   \tag{1.4}
\]

Here (epsilon(S)) is only the sign of the displayed row and column
permutations.  Formula (1.4) is the requested exact factorization of the
split Catalan row minors.  It also explains why studying the two square
determinants separately without imposing the reflection quota gives zero.

## 2. Exact first asymmetric packet

Take the first packet used by the finite lift audit,

\[
 n=4,quad g=h=1,quad L=8,quad C=L+g=9,quad b=q=0.  \tag{2.1}
\]

Rows (0,2) are the reflected pair, row (1) is the centre, and row (3)
is the one-sided tail.  Write (M_P,M_D\subset\{0,\ldots,7\}).  Exact row
elimination proves:

\[
 \det X_{M_P,M_D}=0\quad\hbox{unless}\quad |M_D|=1
 \text{ or }2,                                        \tag{2.2}
\]

and, with the natural increasing feature order,

\[
 \begin{aligned}
 |M_D|=1:\quad
 \det X_{M_P,M_D}
 &=2\det(U_P[0,1,3;M_P])\,U_D[0;M_D],\\
 |M_D|=2:\quad
 \det X_{M_P,M_D}
 &=-2\det(U_P[0,1;M_P])\det(U_D[0,3;M_D]).             \tag{2.3}
 \end{aligned}
\]

Thus the zero-surplus beta allocation from Note 1896,

\[
 M_P=\{4,5,6,7\},\qquad M_D=\varnothing,              \tag{2.4}
\]

does not occur in the split determinant: its matching row minor is exactly
zero.

## 3. Exhaustive two-adic result

Let (V) be the beta block with ((b,q)=(0,0)), and (W) its shifted block
with ((b,q)=(1,0)).  Put

\[
 Y=\begin{bmatrix}V\\W\end{bmatrix},\qquad
 \ell=\operatorname {lcm}(1,\ldots,12)=27720.          \tag{3.1}
\]

The upper limit (12) clears both blocks, including the shifted weight.
Exact enumeration of all \(\binom{16}{4}=1820\) feature sets gives 763 for
which both minors are nonzero.  For every such set,

\[
 \boxed{v_2\!\left(\ell^4\det X_S\det Y_S\right)\ge13.} \tag{3.2}
\]

Separated by channel count, the sharp minima are

\[
 \begin{array}{c|c|c|c}
 |M_D|&\#\{S:\det X_S\det Y_S\ne0\}&
 \min v_2(\det X_S)&
 \min v_2(\ell^4\det X_S\det Y_S)\\ \hline
 1&301&12&13\\
 2&462&14&16.
 \end{array}                                           \tag{3.3}
\]

Equality in (3.2) occurs, for example, at the combined feature set
(S=(4,5,7,9)), meaning (M_P=\{4,5,7\}), (M_D=\{1\}).  There

\[
 v_2(\det X_S)=12,qquad v_2(\det Y_S)=-11,qquad
 4v_2(\ell)=12.                                        \tag{3.4}
\]

## 4. Verdict

The specific zero-valuation beta set in Note 1896 is not a counterexample
to the split construction: reflection kills it before any valuation is
taken.  In the complete first packet the surviving row minors more than
repair every beta loss, with the sharp residual (2^{13}).

This is not yet an all-order surplus theorem.  Formula (1.4) reduces that
theorem to the two reflection-reduced determinants displayed there; packets
with one-sided tails additionally require their finite Laplace sum.  The
next arithmetic target is therefore an all-order lower bound for those
reduced (A(P))- and (B(D))-minors, rather than a bound for arbitrary beta
allocations divorced from their row support.

Run

    python tools/check-note1909-split-catalan-row-packet.py
