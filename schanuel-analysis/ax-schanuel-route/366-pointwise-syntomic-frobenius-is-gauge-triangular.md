# Pointwise syntomic Frobenius is gauge-triangular

## The extension classification

Let $K$ be an unramified $p$-adic field and let $D=K(1)$.  Yamashita
uses the standard presentation

\[
\operatorname{Ext}^1_{\mathrm{MF}_K^f}(K(0),D)
\cong
\operatorname{coker}
\left(
D\xrightarrow{a\mapsto(\bar a,(1-\varphi_D)a)}
(D/\operatorname{Fil}^0D)\oplus D
\right).
\]

Write a representative as $(x,y)$.  In a basis $d,e_0$, its extension
has filtration generated in degree zero by $e_0+xd$, while

\[
\varphi(d)=\lambda d,
\qquad
\varphi(e_0)=e_0+yd,
\qquad
\lambda=p^{-1}\sigma.
\]

For $K=\mathbb Q_p$, one may read $\lambda=p^{-1}$; the semilinear
calculation over an unramified $K$ is identical with
$1-p^{-1}\sigma$ in place of $1-\lambda$.

## Exact gauge calculation

Replace the lift by

\[
e_0'=e_0+ad.
\]

The two coordinates become

\[
x'=x-a,
\qquad
y'=y-(1-\lambda)a.
\]

Therefore

\[
r=y-(1-\lambda)x
\]

is gauge-invariant.  This is precisely the quotient coordinate used by
the syntomic regulator.  Since $1-p^{-1}\sigma$ is invertible, taking

\[
a=(1-\lambda)^{-1}y
\]

makes $y'=0$: the Frobenius matrix becomes diagonal and the whole class
moves into the filtration.  Conversely, $a=x$ makes $x'=0$ and moves
the class into the Frobenius off-diagonal entry $r$.

Thus an off-diagonal Frobenius coefficient at one point is not a canonical
arithmetic integer or lattice index.  It is a choice of splitting.

## Two Kummer classes

For the classes of 2 and 3, write

\[
F_i=
\begin{pmatrix}
1&0\\
y_i&\lambda
\end{pmatrix}.
\]

Then

\[
\det F_i=\lambda,
\qquad
\det(F_2\otimes F_3)=\lambda^4,
\]

independently of $y_2,y_3$.  After the simultaneous diagonal gauges,
every full Frobenius determinant is pure Tate.  This is the filtered
$\varphi$-module analogue of the pure-Tate branch determinants in Notes
326 and 328.

The symbolic identities are checked by
`check-kummer-filtered-phi-gauge.py`.

## Consequence for the ERH transfer

Yamashita's exact formula

\[
r_1(z)=-(1-p^{-1})\log_p z
\]

does provide a canonical syntomic extension class.  It does not provide a
canonical nonunit Frobenius cofactor.  At a numerical point the class can
always be placed entirely in the Hodge filtration, leaving diagonal
Frobenius, or entirely in the Frobenius offset, changing the apparent
minor by a gauge choice.

**BARRIER.**  Pointwise syntomic Frobenius on the two Kummer extensions
cannot be the missing ERH-style weight-changing operator.  Its full
determinant contains only Tate eigenvalues, while its extension-dependent
non-square minors are not splitting-invariant.

This also shows why the complex hypothesis

\[
(\log2)(\log3)\in\overline{\mathbb Q}
\]

does not constrain $(\log_p2)(\log_p3)$: the two regulator values belong
to different realization coordinates, and the filtered-$\varphi$
classification supplies no relation-transport functor between their
numerical kernels.

## What survives

The gauge can fail to exist *horizontally in a family*.  For a relative
polylogarithm sheaf, a gauge must also respect the connection, endpoint
singularities, and integral structure.  Hence the next viable object is
not a specialized filtered $\varphi$-module but a relative
$(\varphi,\nabla)$-module whose Frobenius gauge obstruction is measured
before evaluating at the putative exceptional point.

That distinction returns directly to the Ax--Schanuel route: functional
nontriviality is available in the family, while the unresolved step is to
force a numerical exceptional point into a positive-dimensional atypical
component on which the horizontal obstruction persists.
