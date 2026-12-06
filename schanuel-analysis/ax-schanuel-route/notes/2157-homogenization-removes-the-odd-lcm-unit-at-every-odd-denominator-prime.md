# Note 2157. Homogenization removes the odd-lcm unit at every odd denominator prime

## 1. One surviving summand modulo an odd prime

Let \(x_i=a_i/c_i\) be reduced and put \(M=2N-1=p^m\) for an odd prime
\(p\). With
\[
L_N=\operatorname{lcm}(1,3,\ldots,M),
\]
define the cleared Cayley numerator
\[
A_{i,N}=2\sum_{k=0}^{N-1}a_i^{2k+1}c_i^{M-(2k+1)}
{L_N\over2k+1}.                                      \tag{1.1}
\]
Among the odd integers at most \(M=p^m\), only \(M\) has \(p\)-valuation
\(m\). Hence every term but the last is divisible by \(p\), and
\[
\boxed{
A_{i,N}\equiv\kappa_m a_i^M\pmod p,qquad
\kappa_m=2{L_N\over M}\in\mathbf Z_p^\times.}        \tag{1.2}
\]
This holds whether or not \(p\mid c_i\).

## 2. Common projective clearing

Let \(C=\operatorname{lcm}(c_1,\ldots,c_n)\),
\[
D_N=C^ML_N,qquad Z_{0,N}=D_N,qquad
Z_{i,N}=D_NR_{i,N}=A_{i,N}(C/c_i)^M.                  \tag{2.1}
\]
Let \(E=v_p(C)\), \(e_i=v_p(c_i)\), and write
\[
C=p^EC_0,qquad c_i=p^{e_i}c_{i,0}.
\]
After removing the tropical powers of \(p\), (1.2) gives unit coordinates
of the form
\[
\begin{aligned}
Z_{0,N}^{\rm unit}&={\kappa_m\over2},C_0^M,\\
Z_{i,N}^{\rm unit}&=\kappa_m
\left(a_i{C_0\over c_{i,0}}\right)^M.
\end{aligned}                                         \tag{2.2}
\]

## 3. Homogeneous initial forms become pure power orbits

Let \(\widetilde P(X_0,ldots,X_n)\) be the degree-\(d\) homogenization of
\(P\), and let \(\widetilde P_w\) be the initial form for the projective
valuation vector
\[
w=(E,E-e_1,\ldots,E-e_n).                             \tag{3.1}
\]
Every monomial of \(\widetilde P_w\) has total degree \(d\). Substituting
(2.2), the factor \(\kappa_m^d\) is common, and
\[
\boxed{
\widetilde P_w(Z_N^{\rm unit})
=\kappa_m^d\sum_{\gamma\in F_w}
f_\gamma2^{-\gamma_0}\lambda_\gamma^M,}             \tag{3.2}
\]
where
\[
\lambda_\gamma=C_0^{\gamma_0}
\prod_{i=1}^n\left(a_i{C_0\over c_{i,0}}\right)^{\gamma_i}. \tag{3.3}
\]
The irregular odd-lcm unit has disappeared from the projective initial
equation. The remaining expression is exactly the pure exponential
polynomial treated in Note 2156.

## 4. Odd-prime IDD is closed

If the scaled residual has valuation at least \(\kappa M\) along infinitely
many cutoffs \(M=p^m\), Notes 2155--2156 and (3.2) imply
\[
\exists\gamma\ne\gamma'\in F_w:
(\lambda_\gamma/\lambda_{\gamma'})^q=1               \tag{4.1}
\]
for some \(q\ge1\). Thus every odd denominator prime with linear content
forces a toric degeneracy of the homogeneous initial form.

The remaining finite-place problem is \(p=2\). There the odd lcm is a
unit and all odd denominators have the same 2-adic valuation, so more than
one summand can survive in (1.1). A separate parity/finite-state reduction
is required, exactly as in the Catalan determinant machine.

Run `python tools/check-note2157-odd-lcm-homogenization.py`.

