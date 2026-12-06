# Kummer branch invariants forget logarithmic products

## Status

- `THEOREM` computes the polynomial invariants of the independent Kummer
  branch translations.
- `BARRIER` proves that taking all branches, Galois norms, or symmetric
  polynomials cannot turn one relation \(xy\in\overline{\mathbb Q}\) into
  a branch-independent algebraic relation that still sees \(xy\).
- `TARGET` replaces the impossible raw invariant by a filtered determinant
  whose lower-weight translation terms cancel.

## 1. The deck action

Let \(x,y\in\mathbb C\) be logarithms of nonzero algebraic numbers
\(\alpha,\beta\).  Changing the two logarithm branches independently acts
by

\[
(x,y)\longmapsto(x+2\pi i m,y+2\pi i n),
\qquad (m,n)\in\mathbb Z^2.
\tag{1.1}
\]

For rational roots as in note 324, say

\[
\alpha=2^{a/b},\qquad\beta=3^{b/a},
\]

combining all algebraic conjugates with all logarithm branches gives the
finer orbit

\[
\mathcal O_{a,b}=
\left\{
\left(qu+\frac{2\pi i r}{b},\frac vq+\frac{2\pi i s}{a}\right):
(r,s)\in\mathbb Z^2
\right\}.
\tag{1.2}
\]

The residues modulo \(a,b\) select conjugates and the remaining multiples
select branches.

## 2. The full branch orbit is algebraically dense

**LEMMA.**  If \(c_1,c_2\ne0\), then

\[
\{(x_0+c_1m,y_0+c_2n):(m,n)\in\mathbb Z^2\}
\]

is Zariski dense in \(\mathbb A^2_{\mathbb C}\).

**Proof.**  Let \(P(X,Y)\) vanish on the displayed set.  For each fixed
integer \(m\), the one-variable polynomial

\[
P(x_0+c_1m,Y)
\]

has infinitely many roots \(y_0+c_2n\), hence is zero.  Every coefficient
of \(P\), viewed as a polynomial in \(Y\), therefore vanishes at infinitely
many \(x_0+c_1m\) and is itself zero.  Thus \(P=0\).  \(\square\)

Applying the lemma to (1.2) gives:

**THEOREM.**  For every reduced positive rational \(q=a/b\), the combined
conjugate-and-branch logarithmic orbit \(\mathcal O_{a,b}\) is Zariski dense
in the whole additive logarithm plane.  No proper algebraic subset of
\(\mathbb A^2\) contains every lift.

This is stronger than the single-sheet calculation of note 324.  There,
only one sheet lies on \(XY=uv\); here, requiring a condition on every
sheet destroys every nontrivial additive algebraic condition.

## 3. Exact invariant ring

Let the deck group \(\mathbb Z^2\) act on

\[
R=\mathbb C[X,Y,U^{\pm1},V^{\pm1}]
\]

by

\[
X\mapsto X+2\pi i m,quad
Y\mapsto Y+2\pi i n,quad
U\mapsto U,quad V\mapsto V.
\tag{3.1}
\]

Here \(U=e^X,V=e^Y\) are retained as formal torus coordinates.

**THEOREM (branch invariant ring).**

\[
R^{\mathbb Z^2}=\mathbb C[U^{\pm1},V^{\pm1}].
\tag{3.2}
\]

**Proof.**  Write an invariant \(F\) as a Laurent polynomial in \(U,V\)
with coefficients in \(\mathbb C[X,Y]\).  Since the Laurent monomials are
linearly independent, every coefficient is invariant under the two
independent translations.  A polynomial invariant under one nonzero
translation in \(X\) has degree zero in \(X\), by comparing its highest
finite difference; similarly it has degree zero in \(Y\).  Thus all
coefficients are constant.  The reverse inclusion is immediate.
\(\square\)

Therefore a branch-independent polynomial relation can see only the
algebraic exponential coordinates.  It forgets the logarithms and, in
particular, their product.

## 4. Why the product does not descend

The product transforms as

\[
\begin{aligned}
(X+2\pi i m)(Y+2\pi i n)-XY
={}&2\pi i(mY+nX)\\
&+(2\pi i)^2mn.
\end{aligned}
\tag{4.1}
\]

Thus its branch change contains two lower-degree logarithmic terms and a
Tate-square term.  It is neither invariant nor changed merely by an
algebraic constant.  Symmetrizing over a finite set of conjugates does not
fix this: the remaining arbitrary integers \(m,n\) still generate the
Zariski-dense orbit of Section 2.

In the tensor product of two Kummer period matrices, formula (4.1) is the
matrix form of changing the two Betti framings by independent unipotent
integral matrices.  The coefficient \(XY\) is a framed matrix entry, not
an intrinsic scalar period of the unframed pair.  Its associated-graded
class is meaningful only modulo the lower-weight terms displayed in
(4.1); algebraicity of one framed representative is not an invariant
statement in that quotient.

## 5. Norms do not repair the loss

Suppose \(XY=\xi\in\overline{\mathbb Q}\) on one chosen branch.  A raw
Galois norm would multiply expressions obtained from conjugate algebraic
points, but a logarithm has no algebraic Galois action independent of its
Betti path.  Allowing every compatible path gives (1.2), whose Zariski
closure is all of \(\mathbb A^2\).  Consequently:

**BARRIER.**  There is no nonzero polynomial in additive logarithm and
torus coordinates that

1. is invariant under independent changes of the two Kummer branches;
2. vanishes because one selected product \(XY\) is algebraic; and
3. retains nontrivial dependence on \(X\) or \(Y\).

Any norm expression satisfying condition 1 lies in the right-hand side of
(3.2), where condition 2 reduces to an already known algebraic relation
among \(\alpha\) and \(\beta\) and contains no information about \(XY\).

## 6. The viable replacement

The calculation does not rule out using a chosen Betti framing.  It says
that such a framing must enter the arithmetic construction and that the
result must transform covariantly, rather than invariantly, under (1.1).

**TARGET (filtered branch-covariant determinant).**  Construct a matrix of
tensor Kummer periods with enough rows of weights

\[
1,quad X,Y,2\pi i,quad XY,quad 2\pi iX,2\pi iY,quad(2\pi i)^2
\]

so that branch changes act by integral unipotent row operations of
determinant one.  Its top determinant would then be branch independent
even though no individual \(XY\) entry is.  To be useful it must also:

1. vanish or become exceptionally small when \(XY\in\overline{\mathbb Q}\);
2. retain a nonzero arithmetic minor after the universal unipotent/Tate
   factors are removed;
3. propagate that smallness to a positive proportion of coefficient-field
   embeddings.

This is the mixed-Tate analogue of the residual Plucker determinant in
notes 319--321.  The invariant-ring theorem proves that a scalar norm is
too small an object; a filtered determinant is the first possible size at
which branch dependence can cancel without erasing the logarithmic tensor.

**Later sharpening.**  Note 326 evaluates the minimal such four-dimensional
determinant on a Cartesian rectangle of branches and finds only the
universal factor \((\Delta m)^2(\Delta n)^2(2\pi i)^8\).  Thus a filtered
determinant is necessary but not sufficient: its packet must also be
nondecomposable across the two Kummer factors.

## Consequence

The reciprocal orbit has now exhausted both direct geometric upgrades:

- keeping one branch gives an expected-dimensional Ax--Schanuel curve;
- including all branches makes the additive orbit Zariski dense and
  erases the product from the invariant ring;
- the minimal filtered branch rectangle has pure Tate determinant.

The remaining opening is not another unframed orbit construction or a
Cartesian branch rectangle.  It is a nondecomposable branch-covariant,
weight-filtered arithmetic determinant whose total determinant is
intrinsic and whose residual factor detects the selected tensor relation.
