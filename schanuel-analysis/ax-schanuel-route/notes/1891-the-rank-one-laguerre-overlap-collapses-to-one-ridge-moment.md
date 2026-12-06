# The rank-one Laguerre overlap collapses to one ridge moment

## 1. The two flags

Write

\[
B(P)=Q_P(0),\qquad \Lambda_s(P)=sA(P)-B(P),
\]

and let

\[
\ell_j(x)=j!L_j(-x)
\]

be the monic integral Laguerre polynomials for \(B\). Thus

\[
B(\ell_i\ell_j)=(j!)^2\delta_{ij}.                       \tag{1.1}
\]

Fix \(n\ge1\), put \(m=n-1\), and use the two flags

\[
I=\{0,\ldots,m\},\qquad J=\{m,\ldots,2m\}.              \tag{1.2}
\]

Their \(B\)-Gram block has rank one: the only common degree is \(m\).
Define

\[
\mathcal D_n(s)=
\det\bigl(\Lambda_s(\ell_i\ell_j)\bigr)_
 {\,i\in I,\ j\in J},\qquad
F_n=\prod_{j=0}^{n-1}(j!)^2.                            \tag{1.3}
\]

## 2. Exact primitive determinant

The rank-one overlap gives the exact identity

\[
\boxed{
\mathcal D_n(s)
=F_n s^{n-1}\,
{\Lambda_s\!\left(x^{n-1}(1-x)^{n-1}\right)\over(n-1)!}.} \tag{2.1}
\]

There is no omitted sign in (2.1). Thus, after removing the common
Laguerre Smith factor \(F_n\) and the forced \(s^{n-1}\), the primitive
determinant is precisely the single ridge moment displayed in the
question.

We prove (2.1) with the translation matrix. Write

\[
\ell_r(x+1)=\sum_{q=0}^r C_{rq}\ell_q(x).
\]

The Laguerre connection formula gives

\[
C_{rq}={r!\over q!}L_{r-q}^{(-1)}(-1).                  \tag{2.2}
\]

Since
\[
A(P)=B(P(x+1)),
\]
the \(A\)-Gram matrix is \(CDC^t\), where
\(D=\operatorname {diag}((q!)^2)\). Cauchy--Binet and the triangularity
of \(C\) reduce the two required cross minors to

\[
\det C_{\{m,\ldots,2m\},\{0,\ldots,m\}}
=:\alpha_m
={A(x^m(1-x)^m)\over m!},                               \tag{2.3}
\]

\[
\det C_{\{m+1,\ldots,2m\},\{0,\ldots,m-1\}}
=:\beta_m
=(-1)^m{B(x^m(1-x)^m)\over m!}.                         \tag{2.4}
\]

For completeness, expanding (2.2), or applying Chu--Vandermonde
successively to the two adjacent minors, gives

\[
\alpha_m=\sum_{k=0}^m(-1)^k
 \binom mk{(m+k)!\over m!},\qquad
\beta_m=\sum_{k=0}^m
 \binom mk{(m+k)!\over m!}.                              \tag{2.5}
\]

These are exactly (2.3)--(2.4), since
\[
A(x^m(1-x)^m)
=\int_0^\infty t^m(1-t)^me^{-t}\,dt
\]
and
\[
B(x^m(1-x)^m)
=(-1)^m\int_0^\infty t^m(1+t)^me^{-t}\,dt.
\]

Now expand the determinant in its rank-one \(B\) part. The all-\(A\)
term is \(F_n\alpha_m\). The unique term using \(B\) contains its entry
\((m!)^2\), the complementary \(A\)-minor
\(F_{n-1}\beta_m\), and the cofactor sign \((-1)^m\). Therefore

\[
\mathcal D_n(s)
=F_ns^m\bigl(s\alpha_m-(-1)^m\beta_m\bigr),             \tag{2.6}
\]

which is (2.1).

## 3. Bessel-polynomial form

Let

\[
y_m(z)=\sum_{k=0}^m{(m+k)!\over k!(m-k)!}
\left({z\over2}\right)^k
\]

be the Bessel polynomial in this normalization. Then

\[
\alpha_m=y_m(-2),\qquad \beta_m=y_m(2).                 \tag{3.1}
\]

Set \(c_m=(-1)^m\alpha_m>0\). The Bessel recurrence gives

\[
c_0=c_1=1,\qquad
c_m=2(2m-1)c_{m-1}+c_{m-2}\quad(m\ge2).                 \tag{3.2}
\]

In particular,

\[
c_m\ge\prod_{r=1}^{m-1}(4r+2)
={ (2m)!\over2\,m!}\qquad(m\ge1),                       \tag{3.3}
\]

where the denominator in the last expression means \(2\cdot m!\).

## 4. The primitive determinant grows

At \(s=e+\pi\), put

\[
R_m:={\Lambda(x^m(1-x)^m)\over m!}.
\]

The original integral on \([0,1]\) gives

\[
e\alpha_m-(-1)^m\beta_m
={1\over m!}\int_0^1x^m(1-x)^me^x\,dx=:I_m>0.          \tag{4.1}
\]

Consequently

\[
R_m=(-1)^m\pi c_m+I_m.                                  \tag{4.2}
\]

For even \(m\), both terms have the same sign. For odd \(m\), use

\[
0<I_m\le {e\over m!}\int_0^1x^m(1-x)^m\,dx
={e\,m!\over(2m+1)!}\le {e\over6}.                      \tag{4.3}
\]

Equations (3.3)--(4.3) yield, uniformly for \(m\ge1\),

\[
\boxed{
|R_m|
\ge\left(\pi-{e\over6}\right)c_m
\ge\left(\pi-{e\over6}\right){(2m)!\over2\,m!}.}        \tag{4.4}
\]

Hence the primitive determinant does not decay. Stirling's formula gives

\[
\log|R_m|
\ge m\log m+(2\log2-1)m+O(\log m),                     \tag{4.5}
\]

so it grows at least factorially on the logarithmic scale
\(m\log m\). Restoring the forced factors in (2.1) only increases the
growth:

\[
|\mathcal D_n(e+\pi)|
=F_n(e+\pi)^{n-1}|R_{n-1}|.
\]

Thus the minimal rank-one overlap does not evade Note 1890's growth
obstruction. It collapses beautifully, but it collapses to a large ridge
moment rather than a small linear form.

## 5. Reproducibility

Run

    python tools/check-note1891-rank-one-laguerre-overlap.py

The checker verifies the complete determinant identity, both adjacent
translation minors, their factorial sums, and the Bessel recurrence
through \(n=8\).
