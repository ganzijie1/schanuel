# The Pell-conic pullback loses at the conjugate endpoints

## Simultaneously squaring both logarithmic letters

The exceptional rational pullback suggested by the two logarithms is

\[
1+\phi=R^2,
\qquad
1+2\phi=S^2.
\]

Eliminating \(\phi\) gives the Pell conic

\[
S^2-2R^2=-1.
\]

Parametrizing through \((R,S)=(1,1)\) gives

\[
R(t)=\frac{t^2-2t+2}{t^2-2},
\qquad
S(t)=-\frac{t^2-4t+2}{t^2-2},
\]

and

\[
\phi(t)=-\frac{4t(t-1)(t-2)}{(t^2-2)^2}.
\]

At the rational base point \(t=2\),

\[
R(2)=S(2)=1,
\qquad
\phi(2)=0,
\qquad
\phi'(2)=-2.
\]

Thus

\[
\log(1+\phi)=2\log R,
\qquad
\log(1+2\phi)=2\log S
\]

on the selected local branches.  This is the strongest elementary
candidate for reducing the logarithmic denominator depth by ramifying over
both singular divisors.

## It is an etale cover of the same hyperbolic curve

Direct differentiation gives

\[
\phi'(t)=
\frac{4(t^2-4t+2)(t^2-2t+2)}{(t^2-2)^3}.
\]

Moreover,

\[
\phi+1=\frac{(t^2-2t+2)^2}{(t^2-2)^2},
\]

and

\[
\phi+\frac12
=\frac{(t^2-4t+2)^2}{2(t^2-2)^2}.
\]

Hence every critical point lies over \(-1\), \(-1/2\), or \(\infty\).
After removing these fibres, \(\phi\) is an unramified degree-four cover of
the original thrice-punctured sphere.

Let \(R_{\log}\) be the conformal radius at \(z=0\) of
\(\mathbb P^1\setminus\{-1,-1/2,\infty\}\).  Covering invariance and
\(|\phi'(2)|=2\) give the exact radius at \(t=2\):

\[
R_t=\frac{R_{\log}}2.
\]

Thus the Pell parametrization has not created a larger universal cover; it
has only changed its local coordinate.

## The target endpoint and all of its conjugates

The target \(\phi=1\) has four preimages.  For the principal real branch,

\[
t_*=\frac{\sqrt3-1}{\sqrt2-1},
\qquad
u_*=t_*-2=-0.2326730120\ldots .
\]

The four values of \(u=t-2\) satisfy

\[
u^4+12u^3+32u^2+24u+4=0.
\]

This polynomial is irreducible over \(\mathbb Q\), all roots are real, and

\[
\operatorname{Norm}_{K/\mathbb Q}(u_*)=4,
\qquad [K:\mathbb Q]=4.
\]

Normalize the endpoint by \(u=\sigma(u_*)w\) in every real embedding
\(\sigma:K\hookrightarrow\mathbb R\).  The corresponding conformal radius
is

\[
R_\sigma=\frac{R_{\log}}{2|\sigma(u_*)|}.
\]

Therefore the normalized average log-radius is exactly

\[
\begin{aligned}
\frac14\sum_\sigma\log R_\sigma
&=\log R_{\log}-\log2
-\frac14\log|\operatorname{Norm}(u_*)|\\
&=L_{\max}-\frac32\log2\\
&=0.4366151951\ldots .
\end{aligned}
\]

The large radius in the principal embedding is paid for by the other three
real embeddings.  This is the exact product-formula cost that a
single-embedding picture misses.

## The odd-prime layers remain

Write \(u=t-2\).  The pullback logarithms are

\[
\begin{aligned}
L_1(u)&=2\log\frac{u^2+2u+2}{u^2+4u+2},\\
L_2(u)&=2\log\frac{2-u^2}{u^2+4u+2}.
\end{aligned}
\]

For a rational power series \(L(u)=\log H(u)\) with \(H(0)=1\) and good
reduction at an odd prime \(p\), Frobenius gives

\[
p[u^p]L(u)\equiv [u]L(u)\pmod p.
\]

Here

\[
[u]L_1=-2,
\qquad
[u]L_2=-4.
\]

For \(C_n=[u^n](L_1L_2)\), the only double-endpoint contributions give

\[
pC_{p+1}\equiv2(-2)(-4)=16\not\equiv0\pmod p
\]

and

\[
p^2C_{2p}\equiv(-2)(-4)=8\not\equiv0\pmod p
\]

for every \(p\geq5\).  Hence

\[
v_p(C_{p+1})=-1,
\qquad
v_p(C_{2p})=-2.
\]

Since \(u_*\) is an algebraic integer of norm \(4\), scaling
\(u=u_*w\) does not alter these valuations at primes above odd \(p\).
The normalized denominator rate is therefore still at least

\[
\vartheta(N)+\vartheta(N/2)\sim\frac32N.
\]

## Consequence

**THEOREM.**  Simultaneously extracting square roots of both logarithmic
letters produces an exact Pell-conic modular cover, but it is etale over
the genuine analytic domain.  After the algebraic endpoint is normalized,
the product formula lowers the average analytic log-radius to
\(L_{\max}-3\log2/2\), while the mandatory odd-prime cost remains \(3/2\).

**BARRIER.**  Ramifying over the logarithmic divisors can make one complex
embedding look much better, but the conjugate endpoints erase the gain in
the number-field height.  This rules out the simplest symplectic/conic
escape from the direct logarithm deficit.

**TARGET.**  A viable algebraic cover would need an arithmetic orbit whose
conjugate conformal radii are simultaneously large, not merely one small
endpoint conjugate.  Equivalently, it must beat the norm identity behind
the endpoint scaling, which an etale pullback cannot do.
