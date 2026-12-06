# Finite rational confluence of the four three-sheet kernels cannot recover the dilogarithmic target

Notes 2259--2264 left open whether the rational three-sheet cross kernel
could recover its target diagonal by taking a confluent limit, avoiding the
arithmetically disastrous manual splice.  The answer is negative in the
finite rational differential/divided-difference closure of the four natural
three-sheet kernels.

## 1. Leading confluent weights

For a sheet `r`, recall
\[
 q_r(d)=1-r^{-d}=d\log r+O(d^2).                     \tag{1}
\]
Let three sheets have logarithmic boundary vectors `v_1,v_2,v_3` in the
`(log2,log3)` plane, with a rational relation
\[
 \lambda_1v_1+\lambda_2v_2+\lambda_3v_3=0.           \tag{2}
\]
The cross-eliminated off-diagonal kernel is
\[
 \sum_{r=1}^3\lambda_r
 \prod_{s\ne r}q_s(d)J_r(i,i+d).                     \tag{3}
\]
After division by `d^2`, its diagonal limit has `Li_2(r)` coefficient
\[
 \boxed{\lambda_r\prod_{s\ne r}\log s.}              \tag{4}
\]
Every coefficient is therefore a homogeneous quadratic polynomial in
`log2,log3`.  It is not a rational sheet weight.

## 2. Exact four-triple audit

For
\[
 r=(1/3,2/3,-1/2,1/2),                                \tag{5}
\]
the boundary vectors are
\[
 (-1,1),(0,1),(1,-1),(1,0),                           \tag{6}
\]
and
\[
 \log r=(-\log3,\log2-\log3,-\log2,-\log2).          \tag{7}
\]
Compute (4) for all four triples.  In formal variables `a=log2,b=log3`,
the four weight vectors, in lexicographic triple order, are
\[
\begin{aligned}
 &(a^2-ab,0,ab-b^2,0),\\
 &(a^2-ab,ab,0,ab-b^2),\\
 &(a^2,0,ab,0),\\
 &(0,a^2,-a^2+ab,a^2-ab).
\end{aligned}                                         \tag{8}
\]
Their nonzero entries are combinations of
\[
 a^2,\quad ab,\quad b^2.                              \tag{9}
\]
Solving the complete coefficient system shows:
\[
\boxed{
\text{no rational constant combination of the four triples equals }
(1,-1,2,-2).}                                        \tag{10}
\]
These are exactly the four nontrivial dilogarithm coefficients in
\[
\log2\log3=2\operatorname {Li}_2(1)
 +\operatorname {Li}_2(1/3)-\operatorname {Li}_2(2/3)
 +2\operatorname {Li}_2(-1/2)-2\operatorname {Li}_2(1/2). \tag{11}
\]
The `Li_2(1)` sheet has rational off-diagonal entries and can be added
freely, but it does not repair (9).

## 3. Higher confluence does not help

Every finite positive-order derivative or divided difference of the products
in (3), using rational coefficients independent of `a,b`, has coefficients
of positive degree in the formal logarithms of the rational characteristic
roots.  Finite rational linear combinations preserve the positive-degree
ideal `(a,b)`.  The desired weights in (11) have degree zero.  Reaching them
inside this specified closure would require division by a nonconstant
polynomial in the logarithms, which is not a rational matrix operation and
destroys conditional rationality.

Therefore these four rational cross kernels cannot generate their target
diagonal through finite rational confluence.  The diagonal must be supplied
independently, exactly as in the hybrid matrix of Note 2262; Note 2264 already
proves that this splice has a large primitive `p`-adic deficit.  This closes
this particular confluent repair, not every conceivable five-sheet kernel.

Checker: `tools/check-note2314-cross-kernel-confluent-obstruction.py`.
