# Note 1761. The real exponential ECT system makes every new pivot pair legal

## 1. Result

Let `b>0`, `b!=1`, let `alpha` be real irrational, and put

\[
 \theta=b^\alpha,\qquad
 x_{i,j}=i+\alpha j,\qquad
 y_{i,j}=b^i\theta^j=b^{x_{i,j}}.                      \tag{1.1}
\]

Fix `k>=0` and consider

\[
 \mathcal E_k=
 \{A(x)+b^xB(x):\deg A,\deg B\le k\}.                 \tag{1.2}
\]

This note proves:

> **Exponential ECT pivot theorem.**  Every nonzero member of
> `mathcal E_k` has at most `2k+1` distinct real zeros.  Consequently,
> after any `2k` distinct grid columns have been eliminated, the two
> transformed columns at any two further distinct grid points are linearly
> independent at the true specialization `Theta=theta`.

In particular their determinant is a nonzero rational function of the
symbolic variable `Theta`.  Hence the next degree-one matrix-Christoffel
factor always exists over `Qbar(Theta)`; no additional genericity
assumption or positive-anchor exclusion is needed.

Combined with Note 1760, this closes the **legality** part of row-to-row
elimination: transformed pivot pairs never collapse, while terminal
adjacent high wedges lose at most one candidate degree per completed row.
It does not yet prove that all resulting residual coefficient windows form
one global square full-rank minor.

## 2. Elementary zero bound

Put `c=log b`, so `c!=0`.  Suppose

\[
 f(x)=A(x)+e^{cx}B(x),\qquad \deg A,\deg B\le k.       \tag{2.1}
\]

If `f` has `2k+2` distinct real zeros, repeated Rolle gives at least
`k+1` distinct zeros of `f^(k+1)`.  But

\[
 f^{(k+1)}(x)=e^{cx}(D+c)^{k+1}B(x),                  \tag{2.2}
\]

and `(D+c)^(k+1)B` is a polynomial of degree at most `k`.  It cannot have
`k+1` distinct zeros unless it is zero.  On polynomials of degree at most
`k`, the operator `D+c` is upper triangular with nonzero diagonal `c`, so
it is invertible.  Therefore `B=0`.  Then `A` has `2k+2` zeros and degree
at most `k`, so `A=0`.

This proves the claimed zero bound.  Equivalently, the ordered functions

\[
 1,x,\ldots,x^k,e^{cx},xe^{cx},\ldots,x^ke^{cx}       \tag{2.3}
\]

form an extended complete Chebyshev system on the real line.

## 3. Kernel evaluation proves transformed-pair independence

Let `p_1,...,p_(2k)` be distinct old grid points and define

\[
 \mathcal K={f\in\mathcal E_k:f(p_a)=0\ (1\le a\le2k)\}. \tag{3.1}
\]

The zero theorem implies that the old evaluation conditions are
independent, so `dim K=2`.  Choose a basis

\[
 f_0=A+B b^x,\qquad f_1=C+D b^x,                       \tag{3.2}
\]

and put

\[
 S(x)=\begin{pmatrix}A(x)&B(x)\\C(x)&D(x)\end{pmatrix}. \tag{3.3}
\]

For two new distinct points `q_0,q_1`, their transformed columns are

\[
 S(q_h)(1,b^{q_h})^t=(f_0(q_h),f_1(q_h))^t.           \tag{3.4}
\]

If these two columns were dependent, the evaluation map

\[
 \mathcal K\longrightarrow\mathbb R^2,qquad
 f\longmapsto(f(q_0),f(q_1))                           \tag{3.5}
\]

would have a nonzero kernel.  Such an `f` would vanish at the `2k` old
points and both new points, contradicting Section 2.  Thus (3.4) is always
independent.

Now return to the symbolic grid, where the same construction is performed
over the rational-function field in `Theta`.  Its transformed-pair
determinant specializes at `Theta=theta` to the nonzero real determinant
in (3.4).  It therefore cannot be the zero rational function.  This proves
the algebraic legality of every next pivot pair.

## 4. Consequence for the rowwise state

Take any ordering of distinct grid labels and eliminate them two at a
time.  At every stage the old kernel has dimension two and Section 3
allows any two unused labels to be the next pivots.  Hence one may process
whole horizontal intervals and obtain the matrix `S` assumed in Note
1760.

For `s<r`, Note 1760 then supplies at least `r-s` adjacent starts in the
next row whose terminal high-wedge coefficient determinant is nonzero.
The two facts have different roles:

1. the ECT theorem makes every chosen **pivot pair** legal;
2. the rowwise Casoratian divisor selects a **terminal adjacent pair**
   transverse to the retained interface.

What remains is a global associated-graded theorem showing that the local
coefficient windows obtained at successive stages can be assembled into
one square minor after all layer variables are identified.  ECT legality
does not itself rule out cancellation between different coefficient
windows, and no such global rank claim is made here.

## 5. Exact checker

`tools/check-exponential-ect-pivot-legality.py` constructs exact kernel
bases for up to three horizontal rows at the specialization
`b=8, alpha=1/3, theta=2` (where `theta=b^alpha`), verifies all old
annihilations, and checks that every pair of unused sample points has
nonzero transformed determinant.  The checker is finite evidence for the
linear-algebra translation; the all-`k` zero theorem is the Rolle argument
of Section 2.

