# Note 1747. One matrix-Christoffel clean star keeps rank two

## 1. Result

Note 1743 shows that a paired-jet Schur quotient replaces the scalar orbit
weight by a matrix-Christoffel transform.  This note computes the first
nontrivial adjacent star after one such transform.

Use the two previous bottom pivots

\[
 (x_0,y_0)=(0,1),\qquad (x_1,y_1)=(1,b),                \tag{1.1}
\]

and put a new `m=1` clean star on the unused consecutive indices `2,3`.
For every real `b>1` and every real irrational `alpha`, the two transformed
adjacent residuals are linearly independent over the coefficient field.
In fact the exact rank-drop locus in this calculation is

\[
 b=0,\quad b=1,\quad \alpha=-2,
 \quad\hbox{or}\quad (b,\alpha)=(-1/2,-1).              \tag{1.2}
\]

Thus one matrix-Christoffel step does not destroy the local two-column
rank.  It does increase the residual degree from one to two, so this result
alone does not stack the old and new blocks into a full global coefficient
minor.  The interface compatibility remains a separate problem.

## 2. General two-pivot matrix

For arbitrary pivots `(s_0,w_0),(s_1,w_1)` with `w_0!=w_1`, the normalized
degree-one matrix polynomial of Note 1743 is

\[
 Q(x)=\begin{pmatrix}
 x+{s_1w_0-s_0w_1\over w_1-w_0}&
       -{s_1-s_0\over w_1-w_0}\\[2mm]
 {w_0w_1(s_1-s_0)\over w_1-w_0}&
 x+{w_0s_0-w_1s_1\over w_1-w_0}
 \end{pmatrix}.                                         \tag{2.1}
\]

Its two rows have leading coefficient vectors `(1,0)` and `(0,1)`, and

\[
 Q(s_e)\binom1{w_e}=0,\qquad e=0,1.                    \tag{2.2}
\]

For (1.1), this specializes to

\[
 Q(x)=\begin{pmatrix}
 x+1/(b-1)&-1/(b-1)\\
 b/(b-1)&x-b/(b-1)
 \end{pmatrix}.                                         \tag{2.3}
\]

If

\[
 \binom{\rho_0(x,y)}{\rho_1(x,y)}=Q(x)\binom1y,        \tag{2.4}
\]

then, without introducing the rational quotient `rho_1/rho_0`, the
transformed `m=1` Hermite column is

\[
 C(x,y)=(\rho_0,x\rho_0,\rho_1)^t.                      \tag{2.5}
\]

This homogeneous form keeps every calculation polynomial.

## 3. The once-transformed clean star

Take the two high columns

\[
 H_2=(2+\alpha,b^2\Theta),\qquad
 H_3=(3+\alpha,b^3\Theta),                              \tag{3.1}
\]

and the two alternative low columns

\[
 L_2=(2,b^2),\qquad L_3=(3,b^3).                        \tag{3.2}
\]

Define

\[
 p_s(\Theta)=\det(C(H_2),C(H_3),C(L_s)),\qquad s=2,3,  \tag{3.3}
\]

and clear the common harmless normalization by

\[
 \widehat p_s={b-1\over b}p_s.                          \tag{3.4}
\]

Both `hat p_2` and `hat p_3` are polynomials of degree two.  Let

\[
 \mathcal C=( [\Theta^d]\widehat p_s)_
                 {0\le d\le2,\ s=2,3}.                 \tag{3.5}
\]

Write `D_ab` for the minor on coefficient rows `a,b`.  Direct determinant
algebra gives the two useful factorizations

\[
 \boxed{
 D_{02}=-4b^4(\alpha+2)(b-1)^2
             \bigl(\alpha(b-1)+3b\bigr),}              \tag{3.6}
\]

and

\[
 \boxed{
 D_{12}=2b^5(\alpha+2)(b-1)^2F(\alpha,b),}              \tag{3.7}
\]

where

\[
 F(\alpha,b)=(b-1)^2\alpha^2
 +(b-1)(b-5)\alpha+6.                                   \tag{3.8}
\]

The third minor also contains the common factor
`b(alpha+2)(b-1)^2`; its remaining factor is not needed for the real
nonvanishing proof.

## 4. Rank proof for `b>1`

Assume `b>1` and `alpha!=-2`.  If

\[
 \alpha(b-1)+3b\ne0,
\]

then (3.6) is nonzero.  If it vanishes, then

\[
 \alpha=-{3b\over b-1},
\]

and substitution into (3.8) gives

\[
 F\left(-{3b\over b-1},b\right)
 =3(b+2)(2b+1)>0.                                       \tag{4.1}
\]

Hence (3.7) is nonzero.  Therefore

\[
 \boxed{\operatorname {rank}\mathcal C=2
        \quad(b>1,\ \alpha\ne-2).}                     \tag{4.2}
\]

In particular (4.2) holds for every real irrational `alpha`.

The same elimination also gives the exact locus (1.2).  Away from the
three divisors, simultaneous vanishing of (3.6) and (3.7) forces
`alpha=-3b/(b-1)` and `(b+2)(2b+1)=0`.  The `b=-2` solution has
`alpha=-2`; the remaining solution is `(-1/2,-1)`.  Direct substitution in
the third minor confirms its vanishing there.

This is stronger than a generic calculation: it excludes every extra
positive-`b` specialization.  It also identifies exactly how the two
coefficient windows cooperate.  Neither `D_02` nor `D_12` alone is a
uniform pivot, but the pair is a two-chart cover of the real parameter
region.

## 5. The inherited collision factor

At `alpha=-2`, the new high abscissae `2+alpha,3+alpha` revisit the old
pivot abscissae `0,1`.  The two residuals collapse explicitly to

\[
 \widehat p_2=2(b^2\Theta-1)^2,qquad
 \widehat p_3=6(b^2\Theta-1)^2.                         \tag{5.1}
\]

Thus the common factor `alpha+2` in all coefficient minors is a genuine
previous-pivot collision, and the rank drops to one there.  Matrix-
Christoffel elimination therefore preserves the familiar principle that
exceptional factors come from orbit degeneracy and node collision, but the
collision set now remembers the pivot block already eliminated.

## 6. What this does and does not provide

The positive statement is concrete:

* one admissible matrix-Christoffel transform preserves the full local
  number of independent adjacent charts;
* the decisive minors have only the expected real exceptional factors;
* no new positive-`b` root occurs.

However, `hat p_2,hat p_3` live in `K[Theta]_{<=2}`, whereas the untransformed
`m=1` clean star occupied a two-dimensional degree window.  The new columns
have rank two but do not by themselves span the three-dimensional ambient
coefficient space.  To iterate globally one must show that the missing
coefficient direction is supplied by the retained interface from the
previous block and that its chosen minor matches one of `D_02,D_12` without
cancellation.

This suggests a precise next target: augment `mathcal C` by the actual
one-row interface covector produced by the first Schur step and factor the
resulting `3` by `3` determinant.  Local matrix-Christoffel rank is no
longer the obstruction in this smallest packet; interface gluing is.

## 7. Checker

`tools/check-once-christoffel-clean-star.py` derives the general two-pivot
matrix (2.1), constructs the four genuine orbit columns, verifies
(3.6)--(3.8), proves the fallback identity (4.1), checks the collision
collapse (5.1), and confirms the exact rank statement at rational sample
points.  No higher-`m` or global economic-window rank theorem is claimed.
