# Note 1987. The static state is three-dimensional, but the N-shift adds seventy poles

## 1. Remove the harmless defect dressing first

Put

\[
 n=4N,\qquad A=62N+1,\qquad D=114N
\]

and write

\[
 h_N(z)={}_2F_2\!\left(
 \begin{matrix}-n,-n\\1,A\end{matrix};-z\right)
 =\sum_{r=0}^{4N}v_{N,r}z^r,
 \qquad
 v_{N,r}={(-1)^r\binom{4N}{r}^2\over(A)_r}.                 \tag{1.1}
\]

The endpoint polynomial is only the first-order dressing

\[
 f_N=(1+\theta/D)h_N.                                       \tag{1.2}
\]

If

\[
 m_s(N)=\theta^s h_N(1)=\sum_rv_{N,r}r^s,
 \qquad
 q_s(N)=\theta^sf_N(1),                                     \tag{1.3}
\]

then

\[
 q_s=m_s+{m_{s+1}\over D}.                                  \tag{1.4}
\]

Thus the defect factor should not be carried as an additional state.

## 2. The exact minimal ODE state has dimension three

The terminating `2F2` equation is

\[
 \boxed{
 \theta^2(\theta+A-1)h_N+z(\theta-n)^2h_N=0.}               \tag{2.1}
\]

Applying \(\theta^t\) and then setting \(z=1\) gives

\[
 \left[
 x^t x^2(x+A-1)+(x+1)^t(x-n)^2
 \right]_{x^j\mapsto m_j}=0.                               \tag{2.2}
\]

The coefficient of \(m_{t+3}\) is one.  Consequently every
\(m_3,m_4,\ldots\), hence all seven \(q_0,\ldots,q_6\), is an exact linear
form in

\[
 \boxed{(m_0,m_1,m_2).}                                     \tag{2.3}
\]

This is the natural minimal differential state: the underlying generic
hypergeometric equation has order three.  It recovers the ternary quartic
description of \(H_4\) in Note 1983.  In particular the seven-moment state
is redundant at fixed \(N\).

## 3. Exact one-step N-shift kernel

For \(0\leq r\leq4N\), direct cancellation of factorials gives

\[
 v_{N+1,r}=S_N(r)v_{N,r},                                   \tag{3.1}
\]

where

\[
 \boxed{
 S_N(r)=
 \left({(4N+1)_4\over(4N-r+1)_4}\right)^2
 {(62N+1)_{62}\over(62N+1+r)_{62}}.}                        \tag{3.2}
\]

There are also four new boundary coefficients
\(v_{N+1,4N+1},\ldots,v_{N+1,4N+4}\).  Therefore

\[
 m_s(N+1)=
 \sum_{r=0}^{4N}r^sS_N(r)v_{N,r}
 +\sum_{r=4N+1}^{4N+4}r^sv_{N+1,r}.                         \tag{3.3}
\]

Formula (3.3) is an exact inhomogeneous contiguous system, but it is not
closed on the old three moments.  Its denominator in \(r\) has

* 62 simple poles from \((62N+1+r)_{62}\);
* four double poles from \((4N-r+1)_4^2\).

Hence the one-step kernel has denominator degree

\[
 \boxed{62+2\cdot4=70.}                                     \tag{3.4}
\]

If one works directly with the dressed weights of \(f_N\), an unnecessary
additional factor \(114N+r\) appears and the count is 71.  Passing through
\(h_N\) is the optimal elementary simplification.

## 4. Why the raw moment state does not close

A transfer using only \((m_0,m_1,m_2)\) at the summand level would require
\(S_N(r)\) to lie in the quadratic polynomial span of \(1,r,r^2\) on the
support.  This already fails exactly at \(N=20\).

Indeed, if \(S_{20}(r)\) agreed with a quadratic for all
\(r=0,\ldots,80\), cross multiplication would produce a polynomial of
degree at most \(70+2=72\) with 81 roots.  It would vanish identically,
which is impossible because \(S_{20}\) has genuine poles.  The checker also
interpolates the first three values and finds exact failure at the fourth.

Thus the third-order ODE gives a three-dimensional **static** state, but it
does not by itself give a three-dimensional **N-transfer**.

## 5. Pole growth under repeated shifts

The exact \(k\)-step interior ratio is

\[
 {v_{N+k,r}\over v_{N,r}}=
 \left({(4N+1)_{4k}\over(4N-r+1)_{4k}}\right)^2
 {(62N+1)_{62k}\over(62N+1+r)_{62k}}.                       \tag{5.1}
\]

Its reduced denominator degree is

\[
 \boxed{8k+62k=70k.}                                        \tag{5.2}
\]

Accordingly, the canonical partial-fraction realization accumulates
\(62k\) simple bottom-parameter resolvents and \(4k\) double edge
resolvents, or \(70k\) coordinates counted with multiplicity.  This is the
precise source of state growth in a direct rational-moment construction.

This is not an absolute impossibility theorem for creative telescoping.
Consecutive linear factors are shift-equivalent, so an Abramov--Petkovsek or
Ore-algebra reduction can in principle identify coboundaries and compress
the state.  What (5.2) says is that such a compression must use genuine
summation-by-parts structure; ordinary moments or a fixed list of raw
resolvents cannot do it.

## 6. Consequence for the recurrence search

Since \(H_4\) is a quartic in a three-state vector, a hypothetical rational
first-order transfer for that vector acts on a symmetric fourth power of
dimension

\[
 \binom{3+4-1}{4}=15.                                       \tag{6.1}
\]

For this reason Note 1985 has been extended through scalar order 15.  The
raw and ground-normalized determinants still have full recurrence-matrix
rank for order at most 15 and coefficient degree at most 30, over two primes
and on both tested windows.  Therefore any compressed three-state transfer,
if it exists, must eliminate to coefficients of degree above 30 (or evade
the tested windows through singularities).  It is not a low-complexity
positive-induction mechanism.

The next legitimate computational-algebra experiment is now sharply
defined: apply hypergeometric reduction to the three sums in (3.3), modulo
exact forward differences, and measure the residual Ore-module rank.  The
70-pole raw representation is the baseline that this reduction must beat.

## 7. Reproducibility

Run

```text
python tools/check-note1987-contiguous-state-growth.py
```

The checker verifies the weight transfer and four boundary terms, the
third-order ODE reduction, the dressed-moment identity, the \(70k\) pole
count, and exact failure of raw three-moment closure.
