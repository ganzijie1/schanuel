# Note 2156. p-adic linear osculation of a power orbit forces a toric degeneracy

## 1. Exponential polynomial on one residue class

Let \(K/\mathbf Q_p\) be finite and
\[
F(M)=\sum_{j=1}^J c_j\lambda_j^M,qquad
c_j\in K,\quad\lambda_j\in\mathcal O_K^\times.        \tag{1.1}
\]
Choose \(q\) killing all residue-field/Teichmuller parts of the
\(\lambda_j\). On a class \(M=r+qz\),
\[
F(r+qz)=\sum_jc_j\lambda_j^r
\exp\bigl(z\log(\lambda_j^q)\bigr)=:F_r(z),           \tag{1.2}
\]
which is analytic on a fixed finite-index ball of \(\mathbf Z_p\).

## 2. Linear valuation forces analytic identity

Assume \(M_ell=r+qz_ell\to\infty\) in the ordinary sense and
\[
\max_{z_0\in Z(F_r)}v_p(z_ell-z_0)=o(M_ell)         \tag{2.1}
\]
for the finite zero set of any nonzero \(F_r\). If
\[
v_p(F(M_ell))\ge\kappa M_ell                       \tag{2.2}
\]
for some \(\kappa>0\) and infinitely many \(\ell\), then
\[
\boxed{F_r\equiv0.}                                  \tag{2.3}
\]

Indeed, a nonzero one-variable \(p\)-adic analytic function has finitely
many zeros on a compact ball. Near a zero \(z_0\) of multiplicity \(m_0\),
Weierstrass preparation gives
\[
v_p(F_r(z))=m_0v_p(z-z_0)+O(1).                       \tag{2.4}
\]
Away from those neighborhoods its valuation is bounded. Equations
(2.1) and (2.4) give \(v_p(F(M_\ell))=o(M_\ell)\), contradicting (2.2).

For the prime-power scales \(M_\ell=p^\ell\), every fixed
\(z_0\in\mathbf Z_p\) satisfies
\[
v_p(M_\ell-z_0)=O(\ell)=O(\log M_\ell)               \tag{2.5}
\]
unless the sequence is eventually equal to the zero, so (2.1) holds.

## 3. Identity implies a toric coincidence

Group the \(\lambda_j\) by equality modulo roots of unity. After the
choice of \(q\), distinct groups have distinct logarithms
\(\log(\lambda_j^q)\). Differentiating (1.2) at zero gives a Vandermonde
system. Hence (2.3) implies, in each group,
\[
\boxed{
\sum_{j:\lambda_j^q=\lambda^q}c_j\lambda_j^r=0.}     \tag{3.1}
\]
In particular, a nontrivial identity requires at least two monomials whose
power-orbit eigenvalues have root-of-unity quotient. This is a toric
degeneracy.

## 4. Application to an initial form

For a unit power orbit \(u_N=(a_1^N,\ldots,a_n^N)\),
\[
P_e(u_N)=\sum_{\alpha\in F_e}f_\alpha
\left(a^\alpha\right)^N.                              \tag{4.1}
\]
Combining Note 2155 with the theorem above shows:

\[
v_p(P_e(u_{p^m}))\ge\kappa p^m\ \text{infinitely often}
\Longrightarrow
\exists\alpha\ne\beta\in F_e:
\left(a^{\alpha-\beta}\right)^q=1.                  \tag{4.2}
\]
Thus IDD is proved for pure unit power orbits.

For the actual Cayley packet, odd-lcm quotients and homogeneous scaling
must still be factored from the leading units. The remaining bridge is to
show that, on each homogeneous initial face, those extra factors are common
or vary only subexponentially in \(p\)-adic valuation. Once this is done,
(4.2) supplies the required toric descent.

Run `python tools/check-note2156-power-orbit-vandermonde.py`.

