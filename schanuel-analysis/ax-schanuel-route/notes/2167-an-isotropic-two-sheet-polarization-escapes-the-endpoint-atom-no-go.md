# Note 2167. An isotropic two-sheet polarization escapes the endpoint-atom no-go

## 1. The scalar obstruction and the correct polarization

Put
\[
 W(x)=e^x+{4\over1+x^2},\qquad DQ=Q'+Q,
\]
and retain the product-compatible space
\[
 \mathcal V=\{q\in\mathbf Q[x]:q(0)=0,\ q(\pm i)=q(1),\ q'(\pm i)=0\}.
\]
For (q,r\in\mathcal V), Note 2161 gives
\[
 \Phi(qr):=\int_0^1D(qr)W
 =q(1)r(1)(e+\pi)+c(q,r),\qquad c(q,r)\in\mathbf Q.       \tag{1.1}
\]
The same functional at the actual real place is
\[
 \Phi(qr)=(e+2)q(1)r(1)+\int_0^1q(x)r(x)\rho(x)\,dx,
 \quad \rho(x)={4(1+x)^2\over(1+x^2)^2}>0.             \tag{1.2}
\]
Using (1.2) as an ordinary Gram pairing forces the endpoint atom (e+2).
Instead introduce the isotropic matrix
\[
 J=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
and, for vector polynomials ({\bf q}=(q_+,q_-)), define
\[
 \boxed{\ \mathbb B({\bf q},{\bf r})
 =\Phi(q_+r_-+q_-r_+).\ }                              \tag{1.3}
\]
Then
\[
 \mathbb B({\bf q},{\bf r})
 =a({\bf q})^TJa({\bf r})(e+\pi)+c_J({\bf q},{\bf r}),
 \qquad c_J\in\mathbf Q,                              \tag{1.4}
\]
where (a({\bf q})=(q_+(1),q_-(1))^T).  At the real place,
\[
 \mathbb B({\bf q},{\bf r})
 =(e+2)a({\bf q})^TJa({\bf r})
 +\int_0^1{\bf q}(x)^TJ{\bf r}(x)\rho(x)\,dx.          \tag{1.5}
\]
The form (J) is indefinite and its coordinate axes are isotropic.  Thus
the positive Schur-complement inequality of Note 2161 cannot be applied to
(1.5).

## 2. A rank-one period border with a signed interior channel

Let
\[
 q_*(x)=x(x^4-x^3+2x^2-2x+1),\qquad
 I(x)=x(x-1)(1+x^2)^2.                                 \tag{2.1}
\]
Then (q_*\in\mathcal V, q_*(1)=1), and
\(mathcal V_0=I\mathbf Q[x]\) is the zero-endpoint ideal.  Choose
\[
 \begin{aligned}
 {\bf q}_r&=(\alpha_rq_*+Ip_r,\ Ia_r),\\
 {\bf r}_k&=(Ib_k,\ \beta_kq_*+Is_k),
 \end{aligned}                                        \tag{2.2}
\]
with rational polynomials (p_r,a_r,b_k,s_k).  Equations (1.3)--(1.4)
give the exact affine entries
\[
 \boxed{
 \mathbb B({\bf q}_r,{\bf r}_k)
 =\alpha_r\beta_k(e+\pi)+C_{rk},\qquad C_{rk}\in\mathbf Q.} \tag{2.3}
\]
Hence the coefficient matrix of (e+\pi) is the outer product
\(\alpha\beta^T\).  Every square determinant built from (2.3) is therefore
an affine linear form in (e+\pi), regardless of its order.

At the real place the same entry is
\[
 \begin{aligned}
 \mathbb B({\bf q}_r,{\bf r}_k)
 ={}&\alpha_r\beta_k(e+2)\\
 &+\int_0^1(\alpha_rq_*+Ip_r)(\beta_kq_*+Is_k)\rho\,dx\\
 &+\int_0^1 I^2a_rb_k\rho\,dx.                       \tag{2.4}
 \end{aligned}
\]
The last line is a genuinely signed second-sheet correction.  It changes
the determinant while changing neither the period coefficient nor the
rank-one border.

## 3. The second sheet is an explicit Catalan--Hankel machine

The ideal generator cancels the rational denominator exactly:
\[
 \boxed{I(x)^2\rho(x)=4x^2(1-x^4)^2.}                  \tag{3.1}
\]
Consequently all second-sheet monomial moments are rational and explicit:
\[
 \boxed{
 h_n:=\int_0^1I(x)^2x^n\rho(x)\,dx
 =4\left({1\over n+3}-{2\over n+7}+{1\over n+11}\right).} \tag{3.2}
\]
Thus choosing (a_r,b_k) as Catalan/Chebyshev/Ferrers polynomial rows
inserts an explicit signed Hankel block ((h_{i+j})) into (2.4).  No new
period and no hidden irrational denominator is introduced.

This is the smallest exact mechanism presently known that simultaneously

1. retains an affine, rank-one (e+\pi) border;
2. evades the positive endpoint-atom no-go;
3. permits signed determinant cancellation; and
4. keeps a completely explicit rational Hankel kernel.

## 4. What remains open

The construction is not yet an irrationality proof.  The next packet must
choose proportional Ferrers flags in the four polynomial families of
(2.2), then prove all three ledgers together:

* nonvanishing of the resulting affine determinant on an infinite scale;
* negative Archimedean energy after optimizing the signed Hankel sheet;
* column denominators and primitive content, including the existing
  (2^{g^2}) reflected-core divisor.

The immediate computation is an exact low-order search over structured
Ferrers choices in (a_r,b_k), while (p_r,s_k) retain the one-jump
Chebyshev flags of Note 2075.  Unlike the positive packets excluded by
Note 2161, this family is not subject to (and cannot satisfy the hypotheses
of) its Schur-complement lower bound.

Run

    python tools/check-note2167-isotropic-two-sheet-polarization.py

