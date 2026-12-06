# Note 2094. The diagonal path biextension has a real linear jet but no holomorphic Tate linear jet

## 1. The exact Hain period formula

Let \(X\) be projective and let
\[
 C=\Lambda^2H_1(X)/\operatorname {im}\delta_X .
\]
For a real basis
\[
 \widetilde\Omega_j\in
 [\ker(H^1(X)^{\otimes2}\to H^2(X))
  \cap\Lambda^2H^1(X)]^{1,1}_{\mathbf R},
\]
choose real analytic real-valued functions \(f_j\), unique up to constants,
with \(i\partial\bar\partial f_j=\Omega_j\). If \(\kappa_j\) is the
dual basis in \(C_{\mathbf R}^{-1,-1}\), Hain's Section 6 formula is
\[
 \boxed{\Psi(p,q)=i\sum_j(f_j(q)-f_j(p))\kappa_j.}   \tag{1.1}
\]
It vanishes on the diagonal, but
\[
 \boxed{d_q\Psi_{(p,p)}(v)=i\sum_jdf_j(p)(v)\kappa_j} \tag{1.2}
\]
need not vanish. For an affine curve, Hain's formula also has the term
\[
 i\sum_k\operatorname {Im}\!\int_p^q\zeta_k\,e_k.
\]
Thus the expectation that the path-biextension period must begin in
degree two is false for the real splitting period.

## 2. Why this does not supply the marked exponential twist

The period (1.1) takes values in \(iC_{\mathbf R}^{-1,-1}\) and is only
real analytic. Each coordinate \(f_j(q)-f_j(p)\) is real valued. A
real-valued holomorphic germ is constant, so a nonzero derivative in
(1.2) is necessarily not a holomorphic scalar germ.

Note 2091 requires a holomorphic additive coordinate \(\nu\) in
\[
 T=T_0+\nu,\qquad Z=e^{T_0}.                         \tag{2.1}
\]
Substituting a real analytic height or Deligne splitting period into
(2.1) does not define a holomorphic exponential germ and cannot be used
in the Frobenius argument of Note 2085. This is a type obstruction.

## 3. The holomorphic Poincare biextension has zero first jet at the double-zero split point

Let \(\mathcal P\) be the holomorphic Poincare biextension over
\(J\times J^\vee\). Its rigidifications trivialize it on
\[
 \{0\}\times J^\vee,\qquad J\times\{0\}.             \tag{3.1}
\]
Choose local coordinates \(z,w\) at the origins and a local logarithm
\(\ell\) of the rigidified central section. Then
\[
 \ell(z,0)=0,\qquad \ell(0,w)=0,
\]
so in the completed local ring
\[
 \boxed{\ell\in (z_1,\ldots,z_g)(w_1,\ldots,w_g).}  \tag{3.2}
\]
For every holomorphic arc \(z(t)=O(t),w(t)=O(t)\),
\[
 \ell(z(t),w(t))=O(t^2),\qquad
 {d\over dt}\ell(z(t),w(t))\big|_{t=0}=0.           \tag{3.3}
\]

A compatible rigidified frame change adds another element of the same
product ideal. A rational Tate quotient, including the second center of
Note 2092, cannot lower the vanishing order. Thus the simultaneous-zero
point of both extension coordinates does not supply the ATJ requested in
Note 2092.

This argument must not be extended to the entire rigidified axis. At a
point \((0,w_0)\) with \(w_0\ne0\), an element of the product ideal can
have a term \(z\,w_0\), which is linear in the normal coordinate \(z\).
The issue there is different: that linear coefficient is changed
arbitrarily by compatible frame changes of the form
\(\ell\mapsto\ell+c zw\). It is not an intrinsic jet without an additional
canonical section or connection.

## 4. Corrected boundary target

\[
 \begin{array}{c|c|c}
 \text{object}&\text{diagonal first jet}&\text{usable in (2.1)}\\ \hline
 \text{real Deligne splitting period }\Psi&\text{possibly nonzero}&\text{no}\\
 \text{holomorphic rigidified central coordinate}&0&\text{yes, but zero}.
 \end{array}                                         \tag{4.1}
\]

The double-zero diagonal ATJ gate is therefore closed negatively. There
are two surviving possibilities. First, use a one-axis split point
\((0,w_0)\), but supply a geometrically canonical section whose normal
jet is invariant under rigidified frame changes and is not merely the
logarithmic derivative of an algebraic unit. Second, use a boundary
logarithmic degeneration where a regularized central residue survives.

Call the required input BHTR (boundary holomorphic Tate residue):

1. an algebraic one-parameter degeneration with a canonical logarithmic
   extension of the quotient biextension;
2. zero regularized central value at the marked boundary point;
3. a nonzero holomorphic logarithmic residue in the second Tate quotient,
   modulo the old excess line;
4. compatibility with the marked exponential incidence, so the residue is
   \([\theta_E]\) from Note 2085 rather than an independent product factor.

The ordered two-center split-Jacobian locus of Note 2092 remains useful
as the target of either the one-axis canonical-section construction or
the boundary residue.

## 5. Verification and reference

Run: python tools/check-note2094-diagonal-biextension-jet.py

Richard Hain, *Periods of Real Biextensions*, arXiv:2408.13997, Section 6,
version dated March 22, 2026.
