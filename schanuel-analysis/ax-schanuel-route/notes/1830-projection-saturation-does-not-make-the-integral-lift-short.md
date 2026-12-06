# Note 1830. Projection saturation does not make the integral lift short

## 1. Question and verdict

Note 1829 found an initially encouraging finite fact.  In the model

\[
 U(t)=e^{2t}-1,\qquad V(t)=-\log(1-t),\qquad
 p(t)=1-U(t),                                        \tag{1.1}
\]

the rectangular Hermite matrix for

\[
 p(t)U(t)^iV(t)^j,qquad 0\le i,j<D,                 \tag{1.2}
\]

has projection index one for \(B=1\) through much of the underdetermined
range \(T<D^2\).  Thus an integral solution of

\[
 M_{D,T}h=-e_0                                      \tag{1.3}
\]

exists.  This note asks whether such a solution can also be short.

The answer supplied by the finite model is negative near the square
endpoint, though it is not an asymptotic impossibility theorem.

* A correct column-Hermite construction gives one integer lift and the
  complete saturated integer kernel.
* LLL, exact-rational Babai nearest plane, and a finite local enumeration
  give reproducible upper bounds for the shortest lift.
* When the kernel has rank one, interval intersection and integer binary
  search solve the \(\ell_\infty\) closest-vector problem exactly.  The
  exact minima are \(204144\) at \((D,T)=(3,8)\) and about
  \(2.44\cdot10^{30}\) at \((D,T)=(4,15)\).
* For \(D=5\), the found upper bounds at \(T=17,18,19\) have
  \(\log\|h\|_\infty/T=1.300,1.381,1.460\), all well above
  \(\log2\).  They are upper bounds, not matching lower bounds.
* General Bombieri--Vaaler plus a covering-radius argument reaches the
  largest successive minimum.  It gives coefficient one in front of the
  kernel-lattice height, not the desired average divided by the kernel
  rank.  A balanced-successive-minima theorem specific to the Hermite
  kernel is still required.

This model comes from \(P(X,Y)=2-X\), which does not vanish at
\((e,\log2)\).  The data are a stress test for a uniform lift theorem,
not evidence about the unknown target relation.

## 2. The correct column-Hermite construction

Put

\[
 A=M_{D,T}^{\mathsf T}\in\mathbf Z^{D^2\times T}.
\]

Compute row Hermite normal form together with its unimodular transform:

\[
 H=UA.                                               \tag{2.1}
\]

Since \(A\) has rank \(T\), the first \(T\) rows of \(H\) form a
nonsingular square matrix \(H_{\rm top}\), and the remaining rows vanish.
The projection-index-one condition says that the left equation

\[
 xH_{\rm top}=-e_0^{\mathsf T}                       \tag{2.2}
\]

has an integral solution.  Then

\[
 h_0=xU_{\rm top}                                   \tag{2.3}
\]

satisfies (1.3).  Moreover, the rows of

\[
 K=U_{\rm bottom}                                   \tag{2.4}
\]

form a basis of the full saturated lattice

\[
 \ker_{\mathbf Z}M_{D,T}.
\]

Thus every integer lift is uniquely of the form

\[
 h=h_0+zK,qquad z\in\mathbf Z^{D^2-T}.              \tag{2.5}
\]

The orientation in (2.1)--(2.4) matters.  A raw row of \(U\), or a row
of \(H\), is not by itself a particular lift.  The checker verifies both
\(M h_0=-e_0\) and \(MK^{\mathsf T}=0\) exactly.

## 3. Finite closest-vector procedure

First LLL-reduce the rows of \(K\).  For the reduced basis
\(k_1,\ldots,k_q\), where \(q=D^2-T\), apply Babai nearest plane to the
target \(-h_0\).  All Gram--Schmidt products and rounding decisions in the
checker use exact rational arithmetic.  It then enumerates the coefficient
box of radius one around the Babai vector and retains the smallest
\(\ell_\infty\) norm found.

This produces a certified lift, hence a rigorous **upper bound**

\[
 \min_{Mh=-e_0}\|h\|_\infty\le R_{D,T}.              \tag{3.1}
\]

It does not prove equality when \(q>1\).  Neither LLL nor Babai is an
exact closest-vector algorithm in this norm, and a finite box around its
output is not a global enumeration.

When \(q=1\), write the solutions as

\[
 h(c)=a+cb,qquad c\in\mathbf Z.                     \tag{3.2}
\]

For a proposed radius \(R\), every coordinate gives an integer interval

\[
 -R\le a_j+cb_j\le R.                               \tag{3.3}
\]

The radius is feasible exactly when all these intervals have a common
integer.  Binary search on \(R\) therefore proves the global optimum,
with no floating-point or bounded-search assumption.

For every rank, the zeroth jet equation forces the coefficient of
\(U^0V^0\) to be \(-1\), so

\[
 \|h\|_\infty\ge1.                                  \tag{3.4}
\]

For \(q>1\), (3.4) is the only general lower bound asserted here.  It is
deliberately not compared with the much larger experimental upper bounds
as though they were exact minima.

## 4. Exact finite data

The following table uses \(D\) for the number of allowed exponents in
each direction, so the number of columns is \(D^2\).  The exponent
\(\alpha_{D,T}=\log T/\log D\) records the finite analogue of
\(T\asymp D^\alpha\).

\[
\begin{array}{c|c|c|c|c|c}
D&T&q&D\text{-exponent }\alpha_{D,T}&R_{D,T}
&\log R_{D,T}/T\\ \hline
3&4&5&1.262&2&0.1733\\
3&5&4&1.465&4&0.2773\\
3&6&3&1.631&36&0.5973\\
3&7&2&1.771&3000&1.1438\\
3&8&1&1.893&204144&1.5283\quad(\mathrm{exact})\\ \hline
4&8&8&1.500&48&0.4839\\
4&9&7&1.585&756&0.7364\\
4&10&6&1.661&14791&0.9602\\
4&11&5&1.730&316740&1.1514\\
4&12&4&1.792&1080682&1.1578\\
4&13&3&1.850&49607976&1.3631\\
4&14&2&1.904&47860925275680&2.2500\\
4&15&1&1.953&2442648909387584244128507325600
 &4.6647\quad(\mathrm{exact})\\ \hline
5&17&8&1.760&3956197008&1.2999\\
5&18&7&1.796&63026576354&1.3815\\
5&19&6&1.829&1121153473440&1.4603\\
5&20&5&1.861&5263520793410880&1.8100
\end{array}                                         \tag{4.1}
\]

Every non-exact entry in (4.1) is a found-vector upper bound.  A better
CVP algorithm can only lower it.  The exact rank-one rows nevertheless
show that projection saturation alone is compatible with enormous lift
height.  In this sample, \(B=1\) ceases to be projection-saturated at
\((D,T)=(5,21)\), even though it is saturated at \(T=20\).

The values below \(\log2\) at small \(T\) do not establish an asymptotic
window.  They omit the analytic boundary/degree costs, are not known to
persist with \(D\), and—except in rank one—are not exact minima.  What the
near-square rows show is the opposite trend: as the kernel dimension
shrinks, the observed lift rate rises rather than tending to zero.

## 5. Affine covering radius

Let

\[
 L=\ker_{\mathbf Z}M\subset E=\ker_{\mathbf R}M,
 \qquad q=\dim E,
\]

and assume the affine integer coset \(h_0+L\) is nonempty.  Let \(x_*\)
be the minimum-Euclidean-norm real solution of \(Mx=-e_0\).  Since
\(h_0-x_*\in E\), the definition of the Euclidean covering radius gives

\[
 \min_{h\in h_0+L}\|h\|_\infty
 \le
 \min_{h\in h_0+L}\|h\|_2
 \le \|x_*\|_2+\rho_2(L).                           \tag{5.1}
\]

For any basis \(b_1,\ldots,b_q\) of \(L\), reduction into its centered
fundamental parallelepiped gives

\[
 \rho_2(L)\le {1\over2}\sum_{i=1}^q\|b_i\|_2.       \tag{5.2}
\]

This converts a short **basis** theorem into an affine lift theorem.
Bombieri--Vaaler supplies full-rank independent integral vectors, hence a
basis of a finite-index sublattice, with a product-height bound of the form

\[
 \prod_{i=1}^q H(b_i)\le C_{N,q}{\cal H}(L).         \tag{5.3}
\]

Combining (5.2) and (5.3) only gives schematically

\[
 \log\rho_2(L)
 \le \log {\cal H}(L)+O(q\log N+q^2).              \tag{5.4}
\]

Indeed, a product bound does not stop one basis vector from carrying the
entire product.  Passing to a finite-index sublattice is harmless for this
upper-bound argument, since the full lattice is denser and has no larger
covering radius.  Equivalently, (5.2) is governed by the last successive
minimum \(\lambda_q(L)\), not by the geometric mean:

\[
 \rho_2(L)\ll q\,2^{O(q)}\lambda_q(L).              \tag{5.5}
\]

Minkowski's second theorem controls
\(\prod_i\lambda_i(L)\) by \(\det L\), but it does not bound
\(\lambda_q\) by \((\det L)^{1/q}\).  The elementary lattice

\[
 \mathbf Ze_1+\cdots+\mathbf Ze_{q-1}+\mathbf Z(De_q)
\]

has first \(q-1\) minima equal to one and last minimum \(D\).  Therefore
the coefficient-one dependence in (5.4) is unavoidable for general
lattices.

For a primitive full-row-rank integer matrix, the kernel determinant is
expressible through the Gram determinant and the gcd \(\Delta_M\) of the
full-row minors:

\[
 \det L={\sqrt{\det(MM^{\mathsf T})}\over\Delta_M}.  \tag{5.6}
\]

Hadamard plus (5.4) is thus a cofactor-scale estimate.  It does not
recover the ordinary homogeneous Siegel factor \(1/q\), and it does not
give the \(o(T)\) lift height required in Note 1823.

## 6. Exact remaining theorem

The projection-index question and the lift-height question are now
separated.

1. Smith saturation proves that the affine coset is nonempty.
2. To make the route work, one additionally needs a special orbit--Hermite
   theorem such as
   \[
    \lambda_q(\ker_{\mathbf Z}M)=\exp(o(T)),          \tag{6.1}
   \]
   or directly
   \[
    \min_{Mh=-e_0}\log\|h\|_\infty=o(T).             \tag{6.2}
   \]
3. Bombieri--Vaaler, LLL, and a general covering-radius inequality do not
   imply (6.1) or (6.2).  They reach the last minimum at full lattice-height
   scale.

The next useful structural object is therefore the last Smith/Forney
direction or a balanced basis for the mixed Hermite kernel, rather than
the projection index alone.

## 7. Finite audit

Run

    python tools/check-shortest-integral-affine-lift.py

The checker constructs (2.1)--(2.4), verifies the equations exactly,
reproduces selected upper bounds in (4.1), proves both rank-one optima by
exact interval feasibility, and verifies the saturation transition at
\((D,T)=(5,20),(5,21)\).  It certifies the finite calculations, not an
asymptotic lower bound for a hypothetical relation polynomial.
