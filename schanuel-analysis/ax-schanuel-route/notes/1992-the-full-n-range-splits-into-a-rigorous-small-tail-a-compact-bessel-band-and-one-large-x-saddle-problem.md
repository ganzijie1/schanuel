# Note 1992. The full n-range splits into a rigorous small tail, a compact Bessel band, and one large-x saddle problem

## 1. Parameters and the point of this audit

Fix

\[
 K=66N,\qquad B=118N,\qquad4\leq n\leq4N,
\]

and put

\[
 A=K-n+1,\qquad D=B-n,\qquad
 x={n^2\over A}.                                             \tag{1.1}
\]

The existing two-saddle notes specialize immediately to \(n=4N\).  That
specialization is not enough: no monotonicity theorem says that the upper
endpoint is the worst value of \(n\).  This note keeps \((n,N)\) free and
separates the proof into three ranges of the actual Bessel parameter \(x\).

The conclusion is:

1. a nontrivial small-\(x\) range is already rigorously positive for every
   \(N\);
2. every fixed compact \(x\)-band is rigorously positive for all
   sufficiently large \(N\);
3. the only asymptotic gap is therefore \(x\to\infty\), where the compact
   double-circle method remains applicable with explicit general
   \((n,N)\) parameters.

## 2. Exact partition expansion at d=4

Let

\[
 m=n-3,\qquad C=K-n+4=A+3.
\]

After division by the positive ground-defect summand, Notes 1977--1978 give

\[
 {H_4\over G_4}=1+\sum_{\varnothing\ne\lambda\subseteq m^4}
 (-1)^{|\lambda|}W_\lambda,                                \tag{2.1}
\]

where

\[
 W_\lambda=
 {(-m)_\lambda^2(D+4)_\lambda\over
  (D+3)_\lambda(C)_\lambda h_\lambda^2}>0.                 \tag{2.2}
\]

The positivity of \(G_4\) is worth recording.  Its four original particles
are \(n-3,n-2,n-1,n\), whose parity is
\((-1)^{4n-6}=1\); every remaining ground factor is positive.

## 3. A rigorous small-x theorem

For a box \((i,j)\in\lambda\), with \(1\leq i\leq4\) and
\(1\leq j\leq m\),

\[
 |-m+j-i|\leq m+3=n,                                      \tag{3.1}
\]

\[
 C+j-i\geq C-3=K-n+1=A,                                   \tag{3.2}
\]

and

\[
 {D+4+j-i\over D+3+j-i}
 =1+{1\over D+3+j-i}\leq1+{1\over D}.                    \tag{3.3}
\]

Consequently

\[
 W_\lambda\leq{\bar x^{|\lambda|}\over h_\lambda^2},
 \qquad
 \boxed{\bar x=x\left(1+{1\over D}\right).}               \tag{3.4}
\]

The hook-length formula and the regular representation of \(S_q\) give

\[
 \sum_{\lambda\vdash q}{1\over h_\lambda^2}={1\over q!}.  \tag{3.5}
\]

Dropping both the four-row and rectangular restrictions only enlarges the
absolute tail.  Hence

\[
 \sum_{\lambda\ne\varnothing}W_\lambda
 \leq e^{\bar x}-1,
\]

and therefore

\[
 \boxed{{H_4\over G_4}\geq2-e^{\bar x}>0
 \quad\text{whenever}\quad
 {n^2\over66N-n+1}\left(1+{1\over118N-n}\right)<\log2.}    \tag{3.6}
\]

This is a strict all-\(N\) theorem, not an asymptotic statement.

There is also a convenient square-root subregion.  If

\[
 n\leq {13\over2}\sqrt N,                                  \tag{3.7}
\]

then the target range gives \(A\geq62N+1\), \(D\geq114N\), and

\[
 \bar x< {169\over248}{115\over114}
 ={19435\over28272}<{69\over100}<\log2.                    \tag{3.8}
\]

The last strict inequality has the rational certificate

\[
 \log2=2\sum_{k\geq0}{1\over(2k+1)3^{2k+1}}
 >2\left({1\over3}+{1\over81}\right)
 ={56\over81}>{69\over100}.                                \tag{3.9}
\]

Thus every integer

\[
 4\leq n\leq\min\left(4N,\left\lfloor{13\over2}\sqrt N\right\rfloor\right)
                                                                    \tag{3.10}
\]

is rigorously settled.

## 4. Uniform compact-x convergence

The defect polynomial is

\[
 f_{n,N}(z)=\sum_{r=0}^n(-1)^r{\binom nr^2\over(A)_r}
 \left(1+{r\over D}\right)z^r.                            \tag{4.1}
\]

Relative to the Bessel coefficient \((-1)^rx^r/(r!)^2\), its multiplier is

\[
 R_{n,N}(r)=\left(1+{r\over D}\right)
 \prod_{j=0}^{r-1}{(1-j/n)^2\over1+j/A}.                   \tag{4.2}
\]

For \(r\leq n\),

\[
 0\leq R_{n,N}(r)\leq1+{r\over D}
 \leq1+{n\over D}\leq{59\over57};                         \tag{4.3}
\]

for \(r>n\), set it equal to zero.

Fix \(0<\delta<M<\infty\).  If \(\delta\leq x\leq M\), then

\[
 n^2\geq\delta A\geq62\delta N,
\]

so \(n,A,D\to\infty\) uniformly as \(N\to\infty\).  For every fixed
\(r\), (4.2) tends uniformly to one.  For \(0\leq j\leq6\), all moment
terms are dominated by the summable majorant

\[
 {59\over57}{M^r r^j\over(r!)^2}.                           \tag{4.4}
\]

Uniform dominated convergence therefore gives

\[
 \theta^jf_{n,N}(1)\longrightarrow
 \theta^jF(x),
 \qquad
 F(x)=J_0(2\sqrt x),                                       \tag{4.5}
\]

uniformly over all admissible \((n,N)\) in the compact band.

The Bessel determinant has the exact certificate

\[
 H_4^{\rm Bes}(x)=x^2
 \left[4x(xF^2+FG+G^2)^2+G^4\right]>0,
 \quad G=\theta F.                                         \tag{4.6}
\]

It has a positive minimum on \([\delta,M]\).  Since a determinant is a
polynomial in its seven entries, (4.5) proves:

> **Compact-band theorem.** For every
> \(0<\delta<M<\infty\), there is an \(N_0(\delta,M)\) such that
> \(H_4(n,N)>0\) for every \(N\geq N_0\),
> \(4\leq n\leq4N\), and \(\delta\leq x(n,N)\leq M\).

This theorem is qualitative: an effective \(N_0\) has not yet been
extracted.  Once it is, the remaining \(N<N_0\) cases are finite exact
rational computations.

Combining it with (3.6) shows that, for each fixed \(M\), all admissible
points with \(x\leq M\) are eventually positive.  Indeed failure of the
small-tail condition implies

\[
 x\geq{57\over59}\log2>0,                                  \tag{4.7}
\]

which supplies the required compact-band lower endpoint.

## 5. General compact double-circle formula

Only \(x\to\infty\) remains asymptotically.  Put

\[
 R=A-1=66N-n,\qquad
 \varepsilon=R^{-1/2},\qquad
 \lambda={n\over\sqrt R},\qquad
 \alpha={n\over R}.                                       \tag{5.1}
\]

Uniformly on the entire target triangle,

\[
 R\geq62N,\qquad0<\alpha\leq{2\over31}.                  \tag{5.2}
\]

Define

\[
 P_n(y)=\sum_{r=0}^n\binom nr^2y^r,
 \qquad
 F_{n,N}(z)=\sum_{r=0}^n{\binom nr^2\over(A)_r}z^r.
\]

Exactly as in Note 1989, but without putting \(n=4N\),

\[
 F_{n,N}(z)={\Gamma(A)\over2\pi i}
 \oint_{|u|=R}e^uu^{-A}P_n(z/u)\,du.                       \tag{5.3}
\]

At \(z=-1\), set

\[
 u=Re^{i\theta},\qquad w=R^{-1/2}e^{i\phi}.
\]

Then

\[
 F_{n,N}(-1)={\Gamma(A)R^{1-A}\over(2\pi)^2}
 \int_{-\pi}^{\pi}\!\int_{-\pi}^{\pi}
 e^{Re^{i\theta}-iR\theta}
 (1+\varepsilon e^{i\phi})^n
 (1-\varepsilon e^{-i(\theta+\phi)})^n
 \,d\phi\,d\theta.                                       \tag{5.4}
\]

This is compact and exact for every admissible \((n,N)\).  The dressing
\(1+\theta_z/D\) and the six further Euler derivatives only insert
explicit amplitudes; they do not change the phase.

## 6. General saddle geometry

With \(\psi=\phi+\theta/2\), the central expansion is

\[
 2i\lambda e^{-i\theta/2}\sin\psi
 -{n\over R}e^{-i\theta}\cos(2\psi)
 +O\!\left({n\over R^{3/2}}\right).                        \tag{6.1}
\]

The two inner saddles remain

\[
 \psi_\sigma=\sigma{\pi\over2},\qquad\sigma=\pm1,          \tag{6.2}
\]

with inner width \(\lambda^{-1/2}\).  The joint outer saddles are

\[
 \theta_\sigma=\sigma{\lambda\over R}+O(R^{-1})
 =\sigma{n\over R^{3/2}}+O(R^{-1}),                        \tag{6.3}
\]

with Gaussian width \(R^{-1/2}\).  The order-one amplitude correction per
branch is now

\[
 \exp\left({n\over R}+{n^2\over2R^2}\right)
 =\exp(\alpha+\alpha^2/2),                                 \tag{6.4}
\]

not the endpoint-specific constant.  The endpoint value
\(\alpha=2/31\) recovers \(\exp(64/961)\).

No assertion that \(n=4N\) is worst is needed: all contour constants must
be uniform for the compact slope interval \(0\leq\alpha\leq2/31\).

## 7. A uniform large-x contour partition

In the remaining regime

\[
 x\to\infty,\qquad
 \lambda^2={n^2\over R}=x(1+R^{-1})\to\infty.              \tag{7.1}
\]

A parameter-correct version of the Note 1989 partition is:

1. **Remote outer arcs:**
   \(|\theta|\geq4\sqrt{\lambda/R}\).  The normalized absolute bound
   \[
   \exp\left[-{2R\theta^2\over\pi^2}+2\lambda\right]
   \leq\exp\left[-2\left({16\over\pi^2}-1\right)\lambda\right]
   \tag{7.2}
   \]
   is exponentially small in \(\lambda\).
2. **Intermediate outer arcs:**
   \(R^{-1/2}\log(2+\lambda)\leq|\theta|<
   4\sqrt{\lambda/R}\).  Uniform two-point stationary phase in \(\phi\)
   must give the required \(e^{-c\log^2(2+\lambda)}\) bound.
3. **Core outer arc:**
   \(|\theta|<R^{-1/2}\log(2+\lambda)\).
4. **Inner nonstationary region:** outside
   \[
   |\psi-\sigma\pi/2|\leq
   \lambda^{-1/2}\log(2+\lambda),                          \tag{7.3}
   \]
   use repeated periodic integration by parts.
5. **Two saddle boxes:** use the coordinates
   \[
   \sqrt R(\theta-\theta_\sigma),
   \qquad
   \sqrt\lambda(\psi-\sigma\pi/2),                         \tag{7.4}
   \]
   and expand all seven Euler moments simultaneously.

The first item is already rigorous.  Items 2--5 are the remaining analytic
lemmas.  Their estimates must be uniform in \(0\leq\alpha\leq2/31\), and
the determinant remainder must be compared with the phase-free Bessel
lower asymptotic

\[
 H_4^{\rm Bes}(x)={4x^4\over\pi^2}(1+O(x^{-1/2})).          \tag{7.5}
\]

## 8. Unified proof route

The full target can now be organized without any endpoint-worst-case
assumption:

1. Use (3.6) for the exact small-tail chamber.  This already contains the
   explicit strip (3.10).
2. Choose a fixed large \(M\).  Make the dominated-convergence proof in
   Section 4 effective on
   \([(57/59)\log2,M]\), producing an explicit \(N_0(M)\), and check the
   finitely many smaller \(N\) exactly.
3. Prove the five-region compact-contour estimates uniformly for \(x\geq M\)
   and \(0\leq\alpha\leq2/31\).  Choose \(M\) so that the correlated
   remainder is less than half the positive main term (7.5).

The previously studied endpoint \(n=4N\) is one boundary value
\(\alpha=2/31\) of Step 3.  It is neither assumed nor presently proved to
control the interior.

## 9. Reproducibility

Run

```text
python tools/check-note1992-full-n-range-audit.py
```

The checker verifies the boxwise partition bound, the hook-mass identity,
the rational certificate for the square-root strip, the uniform transition
majorant, and the general compact-contour parameter identities.
