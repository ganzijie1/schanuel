# Note 1674. Exact search supports, but does not prove, normalized mixed total positivity

## 1. The object searched

Keep the notation of Notes 1668 and 1671.  Let

\[
 D_n(\beta)=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\beta,
 \qquad c_N(\beta)=\binom{\beta}{N},\qquad N=ST,
\]

and form the column-normalized matrix

\[
 M_{n,j}={D_n(\beta_j)\over c_N(\beta_j)}.
\]

Equation (1.1) of Note 1671 says

\[
 M_{n,j}=S\int u_nL(u)^{\beta_j-N}\,d\mu_T(u)>0.       \tag{1.1}
\]

The entries are positive, but entrywise positivity does not determine the
sign of \(\det M\) when \(S\geq3\).  Indeed, Note 1671 exhibits both signs
in the unsymmetrized Andreief integrand at \(S=3\).  The present note asks
the narrower computational question whether the *integrated* determinant
can nevertheless be negative or zero.

## 2. Exact arithmetic protocol

The checker uses the standard confluent divided-difference table.  If the
expanded node list is \(z_0,\ldots,z_N\), its recursion is

\[
 Q_{i,j}=\begin{cases}
 \binom{\beta}{j}z_i^{\beta-j},&z_i=z_{i-j},\\[2mm]
 \dfrac{Q_{i,j-1}-Q_{i-1,j-1}}{z_i-z_{i-j}},&z_i\ne z_{i-j}.
 \end{cases}                                               \tag{2.1}
\]

To keep every operation rational, a common denominator \(q\) is fixed,
the frequencies lie in \(q^{-1}\mathbb Z\), and each node is a perfect
\(q\)-th power, \(x_m=a_m^q\).  Thus
\(x_m^{p/q}=a_m^p\) exactly.  Gaussian elimination and every sign test use
arbitrary-precision rational arithmetic; there is no numerical sign
decision.

The deterministic search covers:

\[
\begin{array}{c|c|c}
S&q&(a_1,\ldots,a_S)\\ \hline
3&2&(1,2,3),(1,2,4)\\
3&3&(1,2,3)\\
4&2&(1,2,4,8),(1,2,3,4)
\end{array}
\]

for every \(T=1,2,3\).  The tuples \(\beta_1<\cdots<\beta_S\) are drawn
from \([-3,N+4]\cap q^{-1}\mathbb Z\), omitting
\(0,1,\ldots,N-1\), where \(c_N\) vanishes.  The sampling deliberately
includes tuples wholly below zero, wholly above \(N-1\), and tuples crossing
the exceptional block.  It checks 3330 ordered parameter tuples.

## 3. Result: no negative or zero determinant was found

Every tested determinant satisfied

\[
                 \boxed{\det(M_{n,j})_{1\leq n,j\leq S}>0.} \tag{3.1}
\]

Two exact mixed-range examples retained by the checker are

\[
\begin{aligned}
 &(S,T,q,a,\beta)=
 (3,2,2,(1,2,4),(-3/2,13/2,15/2)),\\
 &\det M={1763242726507597376\over1095170209674556640625}>0,
                                                               \tag{3.2}\\
 &(S,T,q,a,\beta)=
 (4,1,2,(1,2,3,4),(-3/2,-1/2,9/2,11/2)),\\
 &\det M={695971204932044\over544027738947451171875}>0.
                                                               \tag{3.3}
\end{aligned}
\]

These cases are useful stress tests because their frequencies lie on both
sides of the exceptional integer block.  Column normalization removes the
changing signs of \(c_N(\beta_j)\), so (3.1) is not an artefact of choosing
all falling factorials with the same sign.

## 4. The conjectural total-positivity statement isolated by the search

The finite evidence suggests the following precise candidate.

> For \(0<x_1<\cdots<x_S\), \(T\geq1\), and nonexceptional real
> \(\beta_1<\cdots<\beta_S\), the matrix
> \(D_n(\beta_j)/c_{ST}(\beta_j)\), with rows in increasing node order, has
> positive determinant.

An even stronger claim would ask that all minors obtained by increasing
subsets of node rows and frequency columns have the corresponding strict
total-positive sign.  The search checks only the full square determinant,
not that stronger assertion.

Formula (1.1) indicates a possible route: disintegrate the Dirichlet measure
along \(L=\ell\), put

\[
 w_n(\ell)=\mathbb E(u_n\mid L=\ell),
\]

and prove that the conditional barycentric functions
\((w_1,\ldots,w_S)\), after the correct row convention, form a strict
Chebyshev system on \((x_1,x_S)\).  Composition with the strictly totally
positive kernel \(\ell^{\beta-N}=e^{(\beta-N)\log\ell}\) would then explain
the integrated sign despite cancellation in the raw simplex Andreief
integrand.  In spline language, this asks for a totally positive transition
matrix for the extra-knot Dirichlet-spline weights.  Establishing that
identification remains the real theorem needed here.

## 5. What the search does not establish

The 3330 cases are finite evidence, not a proof of total positivity.  They
do not give a uniform lower bound for \(\det M\), identify its primitive
arithmetic content, or control the larger mixed jet cofactors of the
orbit-Hermite kernel.  In particular, even a proof of the conjecture in
Section 4 would still need a quantitative determinant estimate before it
could supply the selected-place bound of Note 1663.  This note therefore
does not prove the anchored Gel'fond statement or Schanuel's conjecture.

The checker
`tools/check-normalized-mixed-determinant-search.py` reproduces (3.2)--(3.3)
and the complete deterministic exact search.

