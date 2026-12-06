# A two-coordinate rational Gram packet gives positive exponentially convergent forms, but quadratic denominator growth

The diagonal two-coordinate coupling can be made unconditionally nonzero by
using the same functions on both sides of the pairing.

## 1. Exact rational Gram packet

On the rectangle `[1/2,1] times [1/3,1]`, put
\[
 F_0(t,u)=1,
 \qquad
 F_i(t,u)=[1-(1-t)^i][1-(1-u)^i]\quad(i\ge1).         \tag{1}
\]
Let
\[
 \Gamma_n=(\langle F_i,F_j\rangle)_{0\le i,j\le n},
 \qquad
 \langle f,g\rangle=int f g\,{dt\,du\over tu}.      \tag{2}
\]
The corner `Gamma_00` is `c=log2 log3`.  Every other entry is rational,
because every `F_i`, `i>0`, is divisible by `tu`.

The functions are linearly independent: `F_i` has a nonzero bidegree
`(i,i)` term absent from all earlier functions.  Consequently
\[
 \boxed{\det\Gamma_n>0}                               \tag{3}
\]
for every `n`.

## 2. Schur complement and convergence

Write the rational positive core as `K_n` and the rational border as `v_n`.
Then
\[
 {\det\Gamma_n\over\det K_n}
 =c-v_n^tK_n^{-1}v_n
 =\operatorname {dist}(1,\operatorname {span}(F_1,\ldots,F_n))^2>0. \tag{4}
\]
In particular, using `F_n` alone gives an elementary exponential upper
bound, because
\[
 1-F_n=(1-t)^n+(1-u)^n-(1-t)^n(1-u)^n                \tag{5}
\]
and `0<=1-t<=1/2`, `0<=1-u<=2/3`.
Thus (4) is a rigorous positive rational approximation sequence to
`log2 log3` whose error tends to zero exponentially.

## 3. Primitive audit

After reducing `v_n^tK_n^{-1}v_n=P_n/Q_n`, the relevant integer form is
\[
 Q_nc-P_n.                                             \tag{6}
\]
Exact computation through `n=18` gives root errors decreasing from about
`9.5e-2` to `6.0e-21`.  Nevertheless
\[
 \log|Q_nc-P_n|
\]
is already positive at `n=2` and grows to about `863` at `n=18`.  The
denominator height is quadratic/superlinear enough to dominate the
exponential projection error.

Therefore positivity, all-order nonvanishing, incompatible two-coordinate
labels, and an exponentially small Schur residual are still insufficient.
The missing ingredient remains a determinant-level prime content theorem;
ordinary rational Gram projection pays for its approximation in full.

Checker: `tools/check-note2313-rational-gram-approximants.py`.
Primitive scan: `tools/scan-note2313-rational-gram-approximants.py`.
