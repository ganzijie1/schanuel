# Note 2169. Adjacent-logarithm product moments share the same Hankel margin

## 1. Adjacent logarithmic kernels

For an integer (c\ge1), put
\[
 L_c=\log{c+1\over c},\qquad
 \phi_c(t)={t(1-t)\over c+t},\qquad d\mu_c(t)={dt\over c+t},
\]
and
\[
 I_{c,k}=\int_0^1\phi_c(t)^k\,d\mu_c(t).              \tag{1.1}
\]
After (u=c+t),
\[
 I_{c,k}=\int_c^{c+1}{(u-c)^k(c+1-u)^k\over u^{k+1}}\,du
 =A_{c,k}L_c+B_{c,k}.                                  \tag{1.2}
\]

## 2. The exact denominator theorem

Let
\[
 F_{c,k}(u)=(u-c)^k(c+1-u)^k=\sum_{j=0}^{2k}f_j u^j,
 \qquad C=c(c+1).
\]
The involution (u\mapsto C/u) interchanges the two roots and gives
\[
 F_{c,k}(C/u)=C^ku^{-2k}F_{c,k}(u).                    \tag{2.1}
\]
Comparing coefficients yields
\[
 \boxed{f_{k-q}=C^qf_{k+q}\qquad(0\le q\le k).}       \tag{2.2}
\]
The negative Laurent term belonging to (f_{k-q}), (q\ge1), integrates
to
\[
 f_{k-q}{(c+1)^{-q}-c^{-q}\over-q}
 =f_{k+q}{(c+1)^q-c^q\over q}.                         \tag{2.3}
\]
Thus its only denominator divides (q\).  Positive Laurent powers have
integration denominators at most (k), and the logarithmic coefficient
is (f_k\in\mathbf Z).  Therefore, uniformly in (c),
\[
 \boxed{A_{c,k}\in\mathbf Z,\qquad D_kB_{c,k}\in\mathbf Z,}
 \qquad D_k=\operatorname {lcm}(1,\ldots,k).           \tag{2.4}
\]
No exponential power of (c) or (c+1) is present.

## 3. Product moments

Let \({\boldsymbol\alpha}=(\alpha_1,\ldots,\alpha_r)\in
\mathbf N^r\), put \(\ell=|{\boldsymbol\alpha}|>0\), and choose adjacent
indices \(c_1,\ldots,c_r\).  Then
\[
 M_k=\prod_{a=1}^r I_{c_a,k}^{\alpha_a}                \tag{3.1}
\]
is the moment sequence of
\[
 \Phi=\prod_{a=1}^r\prod_{b=1}^{\alpha_a}
 \phi_{c_a}(t_{a,b})                                   \tag{3.2}
\]
against the corresponding product measure.  It is therefore a strictly
positive Hankel moment sequence.

The maximum is explicit:
\[
 \boxed{
 \rho_c:=\max_{[0,1]}\phi_c
 =(\sqrt{c+1}-\sqrt c)^2
 ={1\over(\sqrt{c+1}+\sqrt c)^2}.}                    \tag{3.3}
\]
It decreases with (c), so
\[
 0\le\Phi\le\prod_a\rho_{c_a}^{\alpha_a}le\rho_1^\ell,
 \qquad \rho_1=(\sqrt2-1)^2.                           \tag{3.4}
\]

Every (M_k) is a polynomial of total degree \(\ell\) in the adjacent
logs (L_{c_a}), and (D_k^\ell M_k\) has integral coefficients.  Hence
the column clearing and Andreief argument of Note 2168 apply verbatim:
for (n=\lambda m+O(1)), the cleared (m\)-by-(m) Hankel determinant
has normalized logarithm at most
\[
 -\ell\left((2\log(1+\sqrt2)-1)\lambda
 +2\log(1+\sqrt2)-{3\over2}\right)m^2+o(m^2).          \tag{3.5}
\]
Any occurrence of (c>1) only improves the selected-place decay.

## 4. The two-logarithm coordinate chart

For the concrete base pair,
\[
 \log2=L_1,\qquad \log3=L_1+L_2.                       \tag{4.1}
\]
Thus a hypothetical rational polynomial relation
\(P(\log2,\log3)=0\) becomes
\[
 \widetilde P(L_1,L_2):=P(L_1,L_1+L_2)=0             \tag{4.2}
\]
without changing rationality or total degree.  All monomial residuals in
the Taylor expansion of \(\widetilde P\) are products of the moment forms
covered by (3.1)--(3.5).

This closes the scalar analytic and ordinary-lcm part of HRP for the
\((\log2,\log3)\) chart.  What is still missing is determinant-level
selection: the signed Taylor sum of \(\widetilde P\) must be triangularized
by the Ferrers rows so that one product-moment alternant is the leading
nonzero block, while all other Taylor monomials enter only higher filtered
pieces.  Note 2134 supplies precisely the required local triangular order;
the unresolved work is to make its Cayley indices additive as
\(n+i+j\) in the global conjugate-tuple columns.

Run

    python tools/check-note2169-adjacent-log-product-moments.py

