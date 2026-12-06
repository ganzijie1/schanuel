# Note 2168. Hankel amplification beats the complete symmetric-resolvent denominator

## 1. The symmetric moments

Put
\[
 \phi(t)={t(1-t)\over1+t},\qquad d\mu(t)={dt\over1+t},
 \qquad \rho=\max_{0\le t\le1}\phi(t)=(\sqrt2-1)^2.
\]
The optimal scalar forms of Note 2166 are
\[
 I_k=\int_0^1\phi(t)^k\,d\mu(t)=A_k\log2+B_k,
 \qquad A_k\in\mathbf Z,quad D_kB_k\in\mathbf Z,       \tag{1.1}
\]
where (D_k=\operatorname {lcm}(1,\ldots,k)).

For a fixed positive integer \(\ell\), define
\[
 \nu_k^{(\ell)}=I_k^\ell.
\]
This is again a positive moment sequence: on \([0,1]^\ell\),
\[
 \nu_k^{(\ell)}
 =\int \Phi({\bf t})^k\,d\mu^{\otimes\ell}({\bf t}),
 \qquad \Phi({\bf t})=\prod_{a=1}^\ell\phi(t_a),         \tag{1.2}
\]
and \(0\le\Phi\le\rho^\ell\).

## 2. An integral polynomial determinant

For integers \(m\ge1,n\ge1\), put
\[
 H_{m,n}^{(\ell)}(S)
 =\det_{0\le i,j<m}(A_{n+i+j}S+B_{n+i+j})^\ell.        \tag{2.1}
\]
Clear column \(j\) by
\[
 \delta_j=D_{n+m-1+j}^{\ell}.                            \tag{2.2}
\]
Because the lcm sequence is nested, \(D_{n+i+j}\mid D_{n+m-1+j}\),
so
\[
 \boxed{
 Q_{m,n}^{(\ell)}(S)
 :=\left(\prod_{j=0}^{m-1}\delta_j\right)
 H_{m,n}^{(\ell)}(S)\in\mathbf Z[S],
 \quad\deg Q_{m,n}^{(\ell)}\le\ell m.}                \tag{2.3}
\]

At \(S=\log2\), Andreief's identity gives
\[
 H_{m,n}^{(\ell)}(\log2)
 ={1\over m!}\int
 \prod_{a=1}^m\Phi({\bf t}_a)^n
 \prod_{a<b}(\Phi({\bf t}_b)-\Phi({\bf t}_a))^2
 \prod_a d\mu^{\otimes\ell}({\bf t}_a)>0.            \tag{2.4}
\]
Strict positivity follows because the pushforward of
\(\mu^{\otimes\ell}\) by \(\Phi\) has infinite support.

## 3. The complete all-place upper bound

Since every \(\Phi\) lies in \([0,\rho^\ell]\), (2.4) implies
\[
 \boxed{
 0<H_{m,n}^{(\ell)}(\log2)
 \le { (\log2)^{\ell m}\over m!}
 \rho^{\ell(mn+m(m-1))}.}                              \tag{3.1}
\]
Therefore
\[
 \begin{aligned}
 \log|Q_{m,n}^{(\ell)}(\log2)|
 \le{}&\ell\sum_{j=0}^{m-1}\psi(n+m-1+j)\\
 &+\ell m\log\log2-\log(m!)
 +\ell(mn+m(m-1))\log\rho,                            \tag{3.2}
 \end{aligned}
\]
where \(\psi(k)=\log D_k\).

Take \(n=\lambda m+O(1)\), \(\lambda\ge0\).  The prime number theorem
\(\psi(k)=k+o(k)\), together with
\(\log\rho=-2\log(1+\sqrt2)\), gives
\[
 {1\over\ell m^2}\log|Q_{m,n}^{(\ell)}(\log2)|
 \le
 (\lambda+\tfrac32)
 -2\log(1+\sqrt2)(\lambda+1)+o(1).                    \tag{3.3}
\]
The right side is strictly negative for every \(\lambda\ge0\), because
\[
 \boxed{
 2\log(1+\sqrt2)(\lambda+1)-(\lambda+\tfrac32)
 =(2\log(1+\sqrt2)-1)\lambda
 +2\log(1+\sqrt2)-\tfrac32>0.}                       \tag{3.4}
\]
The minimum margin is
\(2\log(1+\sqrt2)-3/2=0.262747\ldots\), at \(\lambda=0\).

Thus the determinant is exponentially small on the \(m^2\)-scale after
**all** column denominators have already been cleared.  No determinant
content is needed for this inequality.  The factor \(\ell\) multiplies
both sides and never destroys the strict margin.

## 4. Consequences and the corrected Ax--Schanuel interface

For \(\ell=1\), (2.3)--(3.4) give a self-contained Hankel proof that
\(\log2\) is irrational: if \(\log2=a/b\), then
\(b^mQ_{m,n}^{(1)}(a/b)\) is a nonzero integer, while (3.3) makes its
absolute value tend to zero.

More importantly for the nonlinear route, this corrects the interpretation
of Note 2166.  Its (11.8626\%\) Smith threshold is the threshold for an
entrywise/single-residual comparison.  Once a positive-density family of
residual factors is placed in the Hankel alternant (2.4), the Vandermonde
square supplies an additional \(\rho^{\ell m(m-1)}\), and the complete
column-lcm ledger is already strictly favorable.

The remaining global theorem is no longer an asymptotic content estimate.
It is the **Hankel realization problem (HRP)**:

> In the kernel-adapted conjugate-tuple minor of Notes 2134--2137, choose
> the positive-density Ferrers relation blocks so that their Cayley
> residual factors form a principal (or fixed Ferrers) minor of the
> product-moment sequence \((I_k^\ell)\), while the complementary quotient
> block retains the reference collision estimate.

If HRP holds, (3.3) replaces the entrywise inequality of Note 2166 and
closes the Cayley/lcm part for every fixed \(\ell\).  Note 2163 then
transfers the resulting determinant divisor/quotient split without cofactor
loss, and Notes 2154--2162 handle any attempted finite-place degeneration.
HRP is an exact row/column identification problem on one determinant line;
it is not yet proved here.

Run

    python tools/check-note2168-hankel-amplification.py

