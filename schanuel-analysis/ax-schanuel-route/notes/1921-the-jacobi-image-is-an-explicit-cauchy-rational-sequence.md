# Note 1921. The Jacobi image is an explicit Cauchy--rational sequence

## 1. Remove the beta-function notation

Let

\[
 b=7N,\qquad q=4N,\qquad n=48N,\qquad L=59N.
\]

For a polynomial \(X(s)=\sum_{k=0}^{n-1}x_ks^k\), put

\[
 Y(s)=(1-s)^qX(s)=\sum_{m=0}^{n+q-1}y_ms^m.             \tag{1.1}
\]

If \(c=Hx\), then direct expansion of the beta integral gives

\[
\begin{aligned}
 c_r
 &=\sum_{k=0}^{n-1}x_kB(r+b+k+1,q+1)\\
 &=\int_0^1s^{r+b}(1-s)^qX(s)\,ds\\
 &=\boxed{\sum_{m=0}^{n+q-1}{y_m\over r+b+m+1}},
 \qquad0\le r\le L.                                  \tag{1.2}
\end{aligned}
\]

Thus \(\operatorname {im}H\) is an \(n\)-dimensional subspace of a
\((n+q)=52N\)-pole Cauchy evaluation space.  Its only extra condition is

\[
 \boxed{(1-s)^q\mid Y(s).}                             \tag{1.3}
\]

The \(q\) conditions in (1.3) leave exactly \(n\) degrees of freedom.

## 2. A single scalar transform

Define

\[
 Q_X(t)=\sum_{r=0}^Lc_rt^r
 =\int_0^1s^b(1-s)^qX(s)K_L(st)\,ds,                 \tag{2.1}
\]

where

\[
 K_L(z)=1+z+\cdots+z^L={1-z^{L+1}\over1-z}.           \tag{2.2}
\]

Notes 1920 and 1921 now give an exact scalar counterexample criterion:
the leading determinant vanishes if and only if there is a nonzero
\(X\), \(\deg X<n\), for which \(Q_X\) satisfies

\[
\begin{cases}
 \displaystyle\int t^aQ_X(t)\,d\mu_A(t)=0,
   &19N\le a\le63N-1,\\[3pt]
 \displaystyle\int t^a(Q_X(t)-Q_X(0))\,d\mu_B(t)=0,
   &59N-1\le a\le63N-2.
\end{cases}                                           \tag{2.3}
\]

No determinant or basis choice remains in this statement.

## 3. Polynomial-over-a-fixed-denominator form

Put \(M=n+q=52N\) and

\[
 D(R)=\prod_{m=0}^{M-1}(R+b+m+1).                     \tag{3.1}
\]

Equation (1.2) is equivalent to

\[
 \boxed{D(r)c_r=P(r),\qquad \deg P<M,}                \tag{3.2}
\]

where

\[
 P(R)=\sum_{m=0}^{M-1}y_m{D(R)\over R+b+m+1}.         \tag{3.3}
\]

The Cauchy residues recover \(y_m\) uniquely:

\[
 y_m={P(-b-m-1)\over
 \displaystyle\prod_{j\ne m}(j-m)}.                 \tag{3.4}
\]

Consequently the remaining all-scale theorem is a finite polynomial
resultant problem:

1. \(P/D\) must have residues whose polynomial \(Y\) is divisible by
   \((1-s)^{4N}\);
2. the first \(L+1\) evaluations \(c_r=P(r)/D(r)\) must satisfy the
   endpoint moment equations (2.3);
3. prove that these conditions force \(P=0\).

This is the exact recurrence/elimination interface promised in Note 1917.
It also identifies the relevant complexity: the pole packet has width
\(52N\), while the unused coefficient codimension is only \(11N+1\).

Run

    python tools/check-note1921-cauchy-rational-image.py

