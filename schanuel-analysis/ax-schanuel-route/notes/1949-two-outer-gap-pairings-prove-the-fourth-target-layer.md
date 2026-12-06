# Note 1949. Two outer-gap pairings prove the fourth target layer

## 1. The four-particle sign uses only the two outer gaps

Write an ordered four-point configuration as

\[
 k_0=k,\quad k_1=k+d,\quad k_2=k+d+e,
 \quad k_3=k+d+e+f,
 \qquad d,e,f\geq1.
\]

Since \(\binom42=6\), the sign in the Cauchy--Binet expansion of
(E_4(r)) is

\[
 (-1)^{k_0+k_1+k_2+k_3}=(-1)^{d+f}.              \tag{1.1}
\]

Let (A_{k,d,e,f}(r)>0) denote the product of the four endpoint
weights, the (r)-th power of the four endpoint nodes, and the squared
Vandermonde.  Then

\[
 {E_4(r)\over a_M^4}
 =\sum_{k,d,e,f}(-1)^{d+f}A_{k,d,e,f}(r).         \tag{1.2}
\]

As before, set

\[
 Q_N={L+2\over(s+2)(L+1)},\qquad L=59N,quad s=7N.
                                                               \tag{1.3}
\]

## 2. Pair the right outer gap

Increasing $f$ by one shifts only the last particle.  It pays one
endpoint ratio, at most $Q_N$.  The Vandermonde ratios telescope.  Their
maximum occurs when all three gaps equal one:

\[
 \prod_{a=0}^{2}{4-a\over3-a}=4.                 \tag{2.1}
\]

After squaring,

\[
 {A_{k,d,e,f+1}(r)\over A_{k,d,e,f}(r)}
 \leq16Q_N=:c_N.                                  \tag{2.2}
\]

For (N\geq3), (Q_N<1/22), so (c_N<8/11<1).  Therefore, for fixed
(k,d,e), the alternating (f)-sum beginning with (f=1) is positive.
If (O_{k,d,e}) is the sum of its odd-(f) terms and (S_{k,d,e}) the
alternating sum, then

\[
 (1-c_N)O_{k,d,e}\leq S_{k,d,e}\leq O_{k,d,e}.   \tag{2.3}
\]

## 3. Pair the left outer gap

Increasing (d) by one shifts the last three particles.  It pays three
endpoint ratios.  The crossing Vandermonde ratios again telescope to
4 before squaring.  After summing over the positive indices (k,e),
(2.3) yields positive masses (P_d) satisfying

\[
 {P_{d+1}\over P_d}
 \leq {16Q_N^3\over1-16Q_N}<1
 \qquad(N\geq3).                                  \tag{3.1}
\]

For example, (Q_N<1/22) makes the right side smaller than

\[
 {16/22^3\over1-16/22}<0.006.                     \tag{3.2}
\]

Equation (1.2) is now the alternating sum

\[
 {E_4(r)\over a_M^4}=P_1-P_2+P_3-P_4+\cdots,
\]

so consecutive-(d) pairing proves

\[
 E_4(r)>0\qquad(N\geq3,\ r\geq0).                \tag{3.3}
\]

## 4. The two finite exceptional scales

The sharp window asks for

\[
 0\leq r\leq10N-8.
\]

At (N=1) this is (0\leq r\leq2), and at (N=2) it is
(0\leq r\leq12).  All sixteen corresponding order-four determinants
are positive by exact rational evaluation.  Hence

\[
 \boxed{E_4(r)>0\quad
 \text{for every }N\geq1,
 \quad0\leq r\leq10N-8.}                          \tag{4.1}
\]

The first four target layers are now proved.

## 5. The honest range of the pairing method

For (m) ordered particles, increasing the last gap by one has the
sharp telescoping Vandermonde cost

\[
 m^2Q_N.                                          \tag{5.1}
\]

Thus literal adjacent-gap pairing is naturally effective only while
(m^2Q_N<1), roughly (m<\sqrt{7N}).  It cannot by itself reach the
required (m=4N).  Higher orders need a block pairing or the exact
Meixner cancellation, rather than an iteration which ignores several
terms at a time.  Formula (5.1) identifies the precise point at which
that stronger mechanism becomes necessary.

Run

    python tools/check-note1949-fourth-target-layer.py
