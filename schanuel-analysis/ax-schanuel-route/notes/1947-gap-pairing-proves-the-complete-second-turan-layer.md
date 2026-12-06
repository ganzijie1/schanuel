# Note 1947. Gap pairing proves the complete second Turan layer

## 1. Expand the order-two determinant by endpoint gaps

Keep the endpoint notation of Note 1946:

\[
 M=L-1,\qquad L=59N,\qquad s=7N,
\]

\[
 \mu_r=a_M\sum_{k=0}^{M}(-1)^k\rho_k(M-k)^r,
 \qquad
 {\rho_{k+1}\over\rho_k}
 ={2L-k\over(L+s-k)(2L-k-1)}.                    \tag{1.1}
\]

The second signed Hankel determinant is

\[
 E_2(r)=\mu_{r+1}^2-\mu_r\mu_{r+2}.              \tag{1.2}
\]

Expanding the ordinary two-by-two Gram determinant and then reversing
its sign gives

\[
 {E_2(r)\over a_M^2}
 =\sum_{0\leq k<\ell\leq M}
 (-1)^{k+\ell+1}\rho_k\rho_\ell
 [(M-k)(M-\ell)]^r(\ell-k)^2.                   \tag{1.3}
\]

Put (d=\ell-k\) and define

\[
 B_d(r)=\sum_{k=0}^{M-d}ho_k\rho_{k+d}
 [(M-k)(M-k-d)]^r,
 \qquad T_d(r)=d^2B_d(r).                        \tag{1.4}
\]

Here (x^0=1), including at (x=0).  Equation (1.3) becomes the
one-dimensional alternating gap sum

\[
 \boxed{{E_2(r)\over a_M^2}
 =T_1(r)-T_2(r)+T_3(r)-\cdots.}                  \tag{1.5}
\]

## 2. The gap masses decrease geometrically

Compare the (k)-th summand of (B_{d+1}(r)) with the (k)-th
summand of (B_d(r)).  Their ratio is

\[
 {\rho_{k+d+1}\over\rho_{k+d}}
 \left({M-k-d-1\over M-k-d}\right)^r
 \leq {\rho_{k+d+1}\over\rho_{k+d}}.             \tag{2.1}
\]

The sum (B_d) may also contain one extra nonnegative endpoint term.
For every index occurring in (2.1), (j=k+d\leq L-2), and (1.1)
gives the uniform bound

\[
 {\rho_{j+1}\over\rho_j}
 \leq {2L\over(s+2)(L+1)}.                       \tag{2.2}
\]

It follows that

\[
 {T_{d+1}(r)\over T_d(r)}
 <\left({d+1\over d}\right)^2
 {2L\over(s+2)(L+1)}
 \leq {8L\over(s+2)(L+1)}
 <{8\over7N+2}\leq {8\over9}<1.                 \tag{2.3}
\]

If a terminal (T_d) vanishes when (r>0), all statements are read
up to the last positive term; the remaining terms vanish as well.

## 3. The complete order-two wall is positive

Pair consecutive terms in (1.5):

\[
 (T_1-T_2)+(T_3-T_4)+\cdots.
\]

Every displayed pair is strictly positive by (2.3), and an unpaired
last odd term is nonnegative.  Since (T_1>0), the whole sum is
strictly positive.  Therefore

\[
 \boxed{
 E_2(r)=\mu_{r+1}^2-\mu_r\mu_{r+2}>0
 \quad\text{for every }N\geq1\text{ and }r\geq0.} \tag{3.1}
\]

Together with Note 1946, the first two complete layers of the sharp
Turan triangle are now proved at all scales.  Desnanot--Jacobi says
that the next layer is equivalent to strict log-concavity of (E_2(r)):

\[
 E_3(r)E_1(r+2)=E_2(r+1)^2-E_2(r)E_2(r+2).        \tag{3.2}
\]

The next target is to lift gap pairing from one gap (d) to the two
successive gaps of an ordered triple.  The factor (8/9) in (2.3)
leaves a uniform margin for that lift.

Run

    python tools/check-note1947-second-turan-layer.py
