# Translation-cyclic closure can expand from the defect rank to the ambient rank

## 1. Exact structure of the cyclic closure

Work in

\[
 A=K[x_1,\ldots,x_n,y_1^{\pm1},\ldots,y_n^{\pm1}]
\]

with the translation action of `(G_a times G_m)^n`.  Let `S_D subset A` be
any finite-dimensional source space, for example the span of
`f^beta` with `|beta|<=D`.  Every element has a unique finite expansion

\[
                         F=\sum_{b\in\mathbb Z^n}P_b(x)y^b. \tag{1.1}
\]

Let `C_D` be the smallest translation-stable `K`-space containing `S_D`.
Then

\[
 \boxed{
 C_D=\bigoplus_b
 \operatorname {span}_K\{
   \partial_x^\alpha P_b:
   P_b y^b\text{ occurs in an element of }S_D,\ \alpha\in\mathbb N^n
 \}\,y^b.}                                               \tag{1.2}
\]

Indeed, torus translation diagonalizes the finitely many distinct
characters `y^b`, so Vandermonde interpolation separates their coefficient
polynomials.  Additive translation is
`P_b(x+z)=sum_alpha (partial^alpha P_b)(x)z^alpha/alpha!`, so its cyclic
span is exactly the space of all partial derivatives.  Formula (1.2) is an
apolar/inverse-system description, not merely a support bound.

In particular,

\[
 \dim C_D=\sum_b
 \dim_K\operatorname {span}\{\partial^\alpha P_b\}.       \tag{1.3}
\]

It is bounded above by the number of monomials in the componentwise
downward closure of the supports, but equality need not hold because
different derivatives can remain dependent.

## 2. Sparse and dense codimension-three models

Take `n=2`, so the ambient affine coordinate count is four, and use three
algebraically independent linear equations.  The source of products of
degree at most `D` has dimension

\[
                         N_D={D+3\choose3}=\Theta(D^3).    \tag{2.1}
\]

For the sparse packet

\[
                         x_1,\quad x_2,\quad y_1-1,        \tag{2.2}
\]

the translation closure remains the degree-`D` part of
`K[x_1,x_2,y_1]`.  Hence

\[
                         \dim C_D={D+3\choose3}.           \tag{2.3}
\]

For the dense packet

\[
 x_1+y_1,\quad x_2+y_2,\quad x_1+x_2+y_1+2y_2,            \tag{2.4}
\]

torus separation first recovers the individual `y_1,y_2` directions, and
the additive pieces then recover `x_1,x_2`.  For every tested degree, and
in fact in every degree, the cyclic closure is the full
degree-`D` ambient space:

\[
                         \dim C_D={D+4\choose4}=\Theta(D^4). \tag{2.5}
\]

Here is a direct all-degree argument, rather than an extrapolation from
the table.  Subtracting the first two generators from the third gives
`y_2`; hence `x_2` is also recovered.  Torus translation of
`(x_1+y_1)^d`, for `0<=d<=D`, and Vandermonde separation in the first
torus parameter recover every `x_1^(d-j)y_1^j`.  Multiplying these by the
already separated powers of `x_2,y_2` and applying the same character
separation recovers every monomial of total degree at most `D`.  Thus the
closure contains, and plainly cannot exceed, the full degree-`D` ambient
space.

The exact ranks through `D=5` are

\[
\begin{array}{c|ccccc}
D&1&2&3&4&5\\ \hline
N_D&4&10&20&35&56\\
\dim C_D\text{ for (2.2)}&4&10&20&35&56\\
\dim C_D\text{ for (2.4)}&5&15&35&70&126.
\end{array}                                               \tag{2.6}
\]

Thus codimension and algebraic independence alone do not control cyclic
closure growth.

## 3. Consequence for the Schanuel dimensions

In the defect-one minimal model, the chosen equation algebra has
`n+1` algebraically independent generators, so its degree-`D` source has

\[
                         N_D=\Theta(D^{n+1}).              \tag{3.1}
\]

The ambient group has dimension `2n`; a dense translation closure can have

\[
                         M_D=\Theta(D^{2n}).               \tag{3.2}
\]

For `n>1`, the ratio can therefore grow as

\[
                         {M_D\over N_D}=\Theta(D^{n-1}).   \tag{3.3}
\]

The balanced cyclic Wronskian of Note 1395 remains algebraic and nonzero,
but if it is built on all `M_D` columns, its determinant degree, factorial
content, and number of required rows are charged at the ambient scale.
That destroys the original advantage of having only `N_D` normal
monomials.  The one-dimensional case `n=1` is the unique exponent-level
edge where (3.1) and (3.2) have the same power, agreeing with the formal
edge isolated in Note 1390.

## 4. The refined target

The positive construction of Note 1395 becomes arithmetically useful only
under one of two genuinely new statements.

1. **Sparse cyclic closure:** for a carefully chosen presentation of the
   actual minimal locus, prove
   `dim C_D=O(D^(n+1))` together with a primitive Ferrers basis and height
   control.
2. **Relative bordered quotient:** avoid the full stable closure by proving
   that a fixed covector annihilates all unwanted translation descendants,
   as in Note 1394, while retaining only `O(D^(n+1))` source columns.

The second formulation is stronger and more intrinsic to the existing
cofactor/Ferrers programme.  It asks for a primitive bordered matrix
coefficient, not for stability of the entire equation algebra.

Ax--Schanuel alone does not imply either support-growth estimate.  Its role
can begin after failure of the relative bordered quotient has been linked
to a positive-dimensional non-special exponential germ.  The immediate
computational target is now precise: compute the derivative/apolar closure
of the actual cofactor/Ferrers packet and look for an annihilating top
covector before completing it to the ambient module.

## 5. Verification

`tools/check-translation-cyclic-closure-growth.py` implements (1.2)
exactly, computes rational ranks for (2.2)--(2.4), and verifies the sparse
and ambient Hilbert functions through degree five.
