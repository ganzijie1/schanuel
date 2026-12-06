# Note 1933. The alternating factorial moments have a large STP Hankel wall

## 1. A signed finite sum becomes two Gamma measures

Put

\[
 L=59N,\qquad s=7N,
\]

and define

\[
 m_q=\sum_{r=1}^{L}(-1)^{L-r}(r+s+q)!.
\]

The finite geometric polynomial is

\[
 S_L(x)=\sum_{r=1}^L(-1)^{L-r}x^r
 ={x^{L+1}+(-1)^{L-1}x\over1+x}.                    \tag{1.1}
\]

Consequently

\[
 m_q=\int_0^\infty x^q\,d\rho_N(x),
\]

where

\[
 d\rho_N(x)={e^{-x}\over1+x}
 \left(x^{66N+1}+(-1)^{N-1}x^{7N+1}\right)dx.       \tag{1.2}
\]

For odd \(N\), this is already a positive measure.  For even \(N\), it
is a high-exponent Gamma measure minus a low-exponent one.

## 2. Laguerre control of the low-exponent part

Let

\[
 \alpha=66N+1+q,\qquad \beta=7N+1+q,
 \qquad d\le10N.
\]

For \(P\in\operatorname{Pol}_{\le d}\), write

\[
 H(P)=\int_0^\infty{e^{-x}x^\alpha\over1+x}P(x)^2dx,
 \qquad
 B(P)=\int_0^\infty{e^{-x}x^\beta\over1+x}P(x)^2dx.
\]

Use the ordinary Laguerre norm

\[
 \|P\|_\alpha^2=\int_0^\infty e^{-x}x^\alpha P(x)^2dx.
\]

The largest Rayleigh quotient of multiplication by \(x\) on this
polynomial space is at most

\[
 R_{\alpha,d}=\alpha+2d+1
 +2\sqrt{(d+1)(d+\alpha+1)}.                         \tag{2.1}
\]

Jensen's inequality therefore gives

\[
 H(P)\ge{\|P\|_\alpha^2\over1+R_{\alpha,d}}.        \tag{2.2}
\]

For the Laguerre reproducing kernel, the coefficient bound

\[
 |L_k^{(\alpha)}(x)|
 \le\binom{\alpha+k}{k}
       \exp\left({kx\over\alpha+1}\right)
\]

gives

\[
 B(P)\le\eta_{\alpha,\beta,d}\|P\|_\alpha^2,       \tag{2.3}
\]

where

\[
 \eta_{\alpha,\beta,d}
 ={\beta!\over\alpha!}
 \sum_{k=0}^d\binom{\alpha+k}{k}
 \left(1-{2k\over\alpha+1}\right)^{-(\beta+1)}.   \tag{2.4}
\]

All denominators are positive because \(2d<\alpha+1\).

## 3. Uniform domination at the Catalan ratios

The worst shift is \(q=0\).  Using \(d\le10N\),

\[
 {\beta!\over\alpha!}\le(7N+2)^{-59N},\qquad
 \binom{\alpha+d}{d}\le2^{76N+1},
\]

and

\[
 1-{2d\over\alpha+1}>{23\over33},
 \qquad 1+R_{\alpha,d}<245N.
\]

It follows that

\[
 (1+R_{\alpha,d})\eta_{\alpha,\beta,d}
 <245N(10N+1){2^{81N+3}\over(7N+2)^{59N}}<1.       \tag{3.1}
\]

The final expression is already below \(10^{-27}\) at \(N=1\) and
decreases thereafter.  Equations (2.2)--(3.1) prove, also for even \(N\),

\[
 H(P)-B(P)>0\qquad(0\ne P,\ \deg P\le10N).          \tag{3.2}
\]

For completeness, the same conclusion holds uniformly after any common
moment shift \(q\ge0\).  Indeed, using

\[
 \left(1-{2d\over\alpha+1}\right)^{-(\beta+1)}
 \le \exp(2d),
\]

one bounds the product of (2.4) and (2.1), up to an absolute linear
factor, by

\[
 (d+1)e^{2d}{(\alpha+d)^{d+1}\over(\beta+1)^{59N}}.
\]

As \(q\) increases, this decreases because
\(59N>d+1\) and \(\alpha=\beta+59N\).  Hence \(q=0\) is indeed the
worst case.

## 4. Strict total positivity of the Hankel wall

Every solid Hankel minor of order at most \(10N+1\) is the Gram
determinant of \(1,x,\ldots,x^{r-1}\) for a shifted form (3.2), hence is
strictly positive.  The solid-minor/Neville criterion yields

\[
 \boxed{(m_{i+j})_{0\le i\le10N,\ j\ge0}
 \text{ is strictly totally positive}.}             \tag{4.1}
\]

This does not yet prove the high-packet determinant: integration by parts
introduces a double-alternant connection depending on both row and column
indices.  It does prove that the continuous moment wall behind that
connection has much more positivity than the required \(4N\) order.  The
remaining task is to factor the adjoint connection through (4.1) by
totally nonnegative triangular arrays.

Run

    python tools/check-note1933-alternating-factorial-hankel-wall.py
