# Note 2145. Block exterior powers add the local quotient-collision gains

## 1. The correct multifiltration

For each exact interpolation center \((\mu,s)\), let \(J_c\) be the
fixed-center pure-exponential jet space after the Weyl reduction of
Note 2144.  It has a standard-monomial
basis
\[
e_{c,\gamma},\qquad X^{\tau_c}\nmid X^\gamma,
\]
filtered by \(\operatorname{wt}(e_{c,\gamma})=|\gamma|\).  Let
\(W_c(m)\) denote the sum of the \(m\) smallest basis weights.

The global space is the direct sum \(J=\bigoplus_cJ_c\), but it must retain
the exterior multidegree
\[
\mathcal E_{\mathbf m}
=\bigotimes_c\bigwedge^{m_c}J_c,qquad \sum_cm_c=M.    \tag{1.1}
\]
This is the allocation forced by prescribed local rows and the
kernel-adapted completion of Note 2136 **provided the row functions have
bounded polynomial-exponential thickness**.  Note 2147 shows why this
qualification is essential for the actual growing jet packet.

## 2. Exact additivity theorem

**Theorem 2.1.** Every nonzero standard wedge in
\(\mathcal E_{\mathbf m}\) has total weight at least
\[
\boxed{W(\mathbf m)=\sum_cW_c(m_c).}                  \tag{2.1}
\]
The bound is attained by taking, independently in each block, the \(m_c\)
lowest standard monomials.

This is immediate from the tensor decomposition (1.1), but it is the
point that fails if one forgets the multidegree and replaces the blocks by
the homogenized \(S\)-quotient of Note 2144.  With the multidegree fixed,
no cross-center Cauchy--Binet assignment can move a derivative slot into an
unpenalized power of the label \(s_c\).

If all blocks have \(n\) logarithmic variables and relation degree \(d_c\),
then
\[
W(\mathbf m)=\sum_c {n-1\over n}
\left({(n-1)!\over d_c}\right)^{1/(n-1)}
m_c^{1+1/(n-1)}+O(M).                                 \tag{2.2}
\]
For \(n=2\),
\[
\boxed{W(\mathbf m)=\sum_c{m_c^2\over2d_c}+O(M).}    \tag{2.3}
\]

## 3. A convergent determinant-tail bound

The standard-monomial degree generating function of one hypersurface block
is
\[
Z_c(q)=\sum_{\gamma\in\mathcal N_{\tau_c}}q^{|\gamma|}
={1-q^{d_c}\over(1-q)^n}.                             \tag{3.1}
\]
Let
\[
E_{c,m}(q)=\sum_{|A|=m}q^{\sum_{\gamma\in A}|\gamma|}\tag{3.2}
\]
where \(A\) runs through distinct standard indices.  For
\(0<q<q_0<1\),
\[
\boxed{
E_{c,m}(q)
\le {q_0^{W_c(m)}\over m!}
\left({1-(q/q_0)^{d_c}\over(1-q/q_0)^n}\right)^m.}   \tag{3.3}
\]
Indeed, every set has degree sum at least \(W_c(m)\), so split
\(q^w=q_0^w(q/q_0)^w\), and bound the elementary symmetric sum by the
\(m\)-th power sum divided by \(m!\).

Suppose the reduced Taylor coefficient at index \(\gamma\) is bounded in
norm by \(C_cR_c^{-|\gamma|}\), and the local interpolation displacement
has size at most \(r_c<R_c\).  Put \(q_c=r_c/R_c\).  Applying (3.3) to
the exterior Taylor expansion gives, for arbitrary
\(q_c<q_{0,c}<1\),
\[
\boxed{
\|\text{block determinant}_c\|
\le {C_c^{m_c}q_{0,c}^{W_c(m_c)}\over m_c!}
\left({1-(q_c/q_{0,c})^{d_c}
\over(1-q_c/q_{0,c})^n}\right)^{m_c}.}               \tag{3.4}
\]
The global multidegree component is bounded by the product of (3.4).
Thus the quotient collision gain is not merely a formal vanishing order;
it survives summation of the infinite analytic tail.

## 4. Interface with the Ferrers leading factor

Notes 2133--2134 identify the first prescribed local wedge as a Ferrers
determinant
\[
\det F_c=\kappa_c\varepsilon_c^{m_c},                 \tag{4.1}
\]
with known nonzero \(\kappa_c\) and sorting sign.  Note 2136 forces these
blocks into a global minor, and Note 2137 bounds the height of each
complement by one Pluecker height.

The remaining quantitative inequality is therefore explicit: choose the
center multiplicities, radii, and Ferrers shapes so that
\[
\sum_c W_c(m_c)|\log q_{0,c}|
\quad\text{exceeds}\quad
\text{all Pluecker, coefficient, label, and finite-place costs}. \tag{4.2}
\]
For two logarithms the left side is quadratic in each \(m_c\).  The next
ledger must determine whether the number of conjugate centers dilutes that
quadratic gain or whether balanced block sizes retain a strict surplus.

This note closes the formal block-additivity and analytic-tail issues.  It
does not yet establish the all-place inequality (4.2).

Run `python tools/check-note2145-block-exterior-collision.py`.
