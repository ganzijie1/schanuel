# Note 1948. Double-gap pairing proves the third target layer

## 1. Ordered triples have a two-stage checkerboard

Use the endpoint notation of Notes 1946--1947 and put

\[
 q_j={\rho_{j+1}\over\rho_j}
 ={2L-j\over(L+s-j)(2L-j-1)},
 \quad L=59N,\quad s=7N,
\]

\[
 Q_N={L+2\over(s+2)(L+1)}.                        \tag{1.1}
\]

The function on the right of the formula for (q_j) increases with
(j) on (0\leq j\leq L-2), so

\[
 0<q_j\leq Q_N.                                   \tag{1.2}
\]

For an ordered triple, write

\[
 k_0=k,\qquad k_1=k+d,\qquad k_2=k+d+e,
 \qquad d,e\geq1.
\]

The Cauchy--Binet expansion of the signed order-three determinant is

\[
 {E_3(r)\over a_M^3}
 =\sum_{k,d,e}(-1)^{k+e+1}A_{k,d,e}(r),           \tag{1.3}
\]

where the range is (k+d+e\leq M), and

\[
 A_{k,d,e}(r)=
 \rho_k\rho_{k+d}\rho_{k+d+e}
 [(M-k)(M-k-d)(M-k-d-e)]^r
 d^2e^2(d+e)^2>0                                 \tag{1.4}
\]

unless a terminal factor vanishes for (r>0).  The important fact is
that the checkerboard separates: one sign is attached to the second
gap (e), and the other to the base point (k).

## 2. Pair the second gap

For every term for which (e+1) remains admissible,

\[
 {A_{k,d,e+1}(r)\over A_{k,d,e}(r)}
 \leq q_{k+d+e}
 \left({e+1\over e}\right)^2
 \left({d+e+1\over d+e}\right)^2
 \leq9Q_N.                                       \tag{2.1}
\]

The power factor omitted in the inequality is at most one.  For
(N\geq2), elementary substitution in (1.1) gives

\[
 Q_N<{1\over15},\qquad c_N:=9Q_N<{3\over5}.       \tag{2.2}
\]

For fixed (k,d), define the alternating gap sum

\[
 S_{k,d}=A_{k,d,1}-A_{k,d,2}+A_{k,d,3}-\cdots.
\]

If (O_{k,d}) is the sum of its odd-gap terms, (2.1) gives

\[
 (1-c_N)O_{k,d}\leq S_{k,d}\leq O_{k,d}.         \tag{2.3}
\]

In particular, (S_{k,d}>0).

## 3. Pair the base point

Put

\[
 P_k=\sum_d S_{k,d}.
\]

When (k) is replaced by (k+1), each admissible raw term in (1.4)
pays three adjacent coefficient ratios, while every power ratio is at
most one.  The new summation range is a subset of the old one.  Hence,
using (2.3),

\[
 {P_{k+1}\over P_k}
 \leq {Q_N^3\over1-c_N}
 <{(1/15)^3\over1-3/5}
 ={1\over1350}<1.                                 \tag{3.1}
\]

Equation (1.3) is now simply

\[
 {E_3(r)\over a_M^3}=P_0-P_1+P_2-P_3+\cdots.     \tag{3.2}
\]

Consecutive-base pairing and (3.1) prove

\[
 E_3(r)>0\qquad(N\geq2,\ r\geq0).                \tag{3.3}
\]

## 4. The single exceptional scale

The deliberately coarse constant (9Q_N) is slightly larger than one
at (N=1), so the uniform estimate does not cover that scale.  The
sharp Toeplitz window requires only

\[
 0\leq r\leq10N-2\cdot3=4.
\]

For (N=1), these five rational determinants are evaluated exactly and
are strictly positive.  Combining this finite base case with (3.3)
gives

\[
 \boxed{E_3(r)>0\quad
 \text{for every }N\geq1,
 \quad0\leq r\leq10N-6.}                          \tag{4.1}
\]

Thus the first three complete target layers in Note 1945 are proved.
The next layer has three gaps but no alternating base-point sign
because the order is even.  This parity change should make order four
amenable to a direct three-gap pairing, although the Vandermonde ratio
now has six factors and requires a new uniform constant.

Run

    python tools/check-note1948-third-target-layer.py
