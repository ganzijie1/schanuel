# High-order core continuant for the first non-two-attachment packet

The `(s,n)=(6,5)` packet is the first place where the universal two-attachment
ordering fails.  It nevertheless has a precise higher-order continuant after
the four degree-two outer vertices are peeled.

## 1. Reordered packet

Use the packet rows in the order

\[
r_0=(57,2),\quad r_2=(59,6),\quad
r_1=(58,4),\quad r_3=(60,6),\quad r_4=(61,7),
\]

and columns in the order

\[
c_3=(1,0,0,1),\quad c_4=(1,0,0,2),\quad
c_0=(1,2,0,0),\quad c_1=(1,1,0,0),\quad c_2=(1,1,0,1).
\]

The support-compatible matrix has the exact form

\[
M=\begin{pmatrix}
b&0&0&a&0\\
h&i&0&0&0\\
f&g&c&d&e\\
0&0&j&k&\ell\\
0&0&m&n&o
\end{pmatrix}.
\]

The first two columns/rows form the outer degree-two shell, while

\[
C=\begin{pmatrix}c&d&e\\j&k&\ell\\m&n&o\end{pmatrix}
\]

is the irreducible (3\times3) core.  The outer-to-core coupling is rank one.

## 2. Exact high-order continuant identity

Direct symbolic elimination gives

\[
\boxed{
\det M=b,i\,\det C
 +a(fi-gh)\det C_{(0,1)}.}                 \tag{1}
\]

Here (C_{(0,1)}) is the (2\times2) minor obtained by deleting row zero and
column one of (C):

\[
C_{(0,1)}=\begin{pmatrix}j&\ell\\m&o\end{pmatrix}.
\]

This is the correct replacement for the two-term bordered recurrence.  It is
still a two-term recurrence, but one term contains a genuine (3\times3)
continuant rather than a recursively peelable ladder block.

The exact checker is
`tools/check-s6n5-core-continuant.py`.

## 3. A usable nonvanishing/sign proposition

Let (K) be an ordered field.  Suppose, after row/column sign gauges, that

\[
b,i,a>0,
\qquad fi-gh\ge0,
\qquad \det C>0,
\qquad \det C_{(0,1)}\ge0.                         \tag{2}
\]

Then (1) gives (det M>0) provided either (det C>0) or the second term is
strictly positive.  In particular, no cancellation between the two bordered
branches is possible under (2).

A symmetric version allows both terms to be negative after the same global
gauge.  Thus the all-page sign problem can be reduced to sign-regularity of
the core (C), its indicated (2\times2) minor, and the boundary cross
minor (fi-gh).  Entrywise positivity is not required; the required input is
only a two-level total-positivity condition.

## 4. Interpolation leading coefficient

Suppose each entry is a polynomial in an interpolation parameter (T), and
write (deg x) for its degree and (operatorname{lc}(x)) for its leading
coefficient.  Formula (1) separates the leading determinant into two
candidate weights:

\[
 W_1=\deg b+\deg i+\deg\det C,
\]

\[
 W_2=\deg a+\deg(fi-gh)+\deg\det C_{(0,1)}.       \tag{3}
\]

If (W_1>W_2), then

\[
\operatorname{lc}_T(\det M)
 =\operatorname{lc}(b)\operatorname{lc}(i)
  \operatorname{lc}(\det C)\ne0.                    \tag{4}
\]

If (W_2>W_1), the analogous statement uses the second branch.  If
 (W_1=W_2), the only possible leading cancellation is the explicit scalar
 equation

\[
\operatorname{lc}(b)\operatorname{lc}(i)\operatorname{lc}(\det C)
 +\operatorname{lc}(a)\operatorname{lc}(fi-gh)
  \operatorname{lc}(\det C_{(0,1)})=0.                \tag{5}
\]

Thus a leading-coefficient proof need not control all ten permutation terms of
the (5\times5) determinant.  It suffices to prove a strict weight gap, or
the sign-regular version of (2) in the equal-weight case.

## 5. Arithmetic norm input needed for Ax--Schanuel

The interpolation determinant only becomes an arithmetic contradiction after
three additional inputs:

1. **Algebraic coefficient field:** all normalized entries and the cleared
   determinant must lie in a fixed number field (K), with an explicit common
   denominator (D).
2. **Nonzero algebraic leading term:** (4), (5), or the sign proposition must
   prove that the cleared determinant 
   (\Delta\in\mathcal O_K\) is nonzero.
3. **Norm lower bound:**
   \[
   |N_{K/\mathbf Q}(\Delta)|\ge1.                       \tag{6}
   \]
   Combined with an upper bound for every archimedean conjugate from the
   interpolation remainder, this yields the usual product-formula contradiction
   when the upper product is (<1).

The local continuant identity supplies item 2 only.  It does not by itself
give the norm lower bound, because the normalized (Q_L^{-1}) entries have
large rational denominators and the Ax--Schanuel periods may live in a larger
period field.  A complete bridge must therefore state the denominator-clearing
ideal and bound its norm before invoking the determinant estimate.

## 6. Corrected global candidate

The false universal claim was:

> every central DM packet recursively peels by two-attachment borders.

The viable replacement is:

> peel the maximal outer low-degree shell; represent the residual DM core by a
> finite higher-order continuant; prove its leading coefficient by a strict
> interpolation weight gap or a core sign-regularity certificate; then perform
> denominator clearing and the arithmetic norm step.

For `(6,5)`, the residual core is exactly (C), and (1)--(5) provide the
required local algebra.  What remains globally is a uniform bound on the core
size/shape and a uniform source of either strict weight gaps or sign-regular
core minors.  Those are the genuine inputs still missing for an all-page
Ax--Schanuel bridge.
