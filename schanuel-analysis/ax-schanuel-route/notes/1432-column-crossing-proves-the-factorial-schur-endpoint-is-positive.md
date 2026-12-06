# Column crossing proves the factorial-Schur endpoint is positive

## 1. The missing sign lemma

Use the partition `lambda`, multiset `X_D` and factorial parameters
`a_r=r-1` from Note 1430.  Write

\[
 X_D=(x_1,\ldots,x_N),\qquad
 x_r=q\quad\hbox{on the block of length }m_q=D-q+1.       \tag{1.1}
\]

Thus `x_r` is nondecreasing, every jump is zero or one, and

\[
 x_s-x_r\le s-r\quad(r<s),\qquad x_r\le r-1.             \tag{1.2}
\]

The factorial-Schur tableau formula is

\[
 s_\lambda(X_D|a)=
 \sum_T\prod_{(i,j)\in\lambda}
 \bigl(x_{T(i,j)}-(T(i,j)+j-i-1)\bigr),                  \tag{1.3}
\]

where rows of `T` are weakly increasing and columns are strictly
increasing.  Since `T(i,j)>=i`, every factorial-parameter index in (1.3)
is positive, so no extension convention for `a` is involved.

Fix a column `j`, put `r_i=T(i,j)`, and define its factor

\[
 d_i=x_{r_i}-(r_i+j-i-1).                                \tag{1.4}
\]

At the top of the column,

\[
 d_1=x_{r_1}-r_1-j+2\le1-j\le0.                         \tag{1.5}
\]

Strict column increase gives `r_(i+1)>=r_i+1`; hence (1.2) gives

\[
 d_{i+1}-d_i
 =x_{r_{i+1}}-x_{r_i}-(r_{i+1}-r_i)+1\le1.              \tag{1.6}
\]

The `d_i` are integers.  Starting from a nonpositive integer and rising by
at most one per step, they cannot become positive without first taking the
value zero.  Consequently, in every tableau having nonzero weight, every
factor in every column is strictly negative.  Every nonzero summand in
(1.3) therefore has the same sign `(-1)^|lambda|`.

## 2. A strictly nonzero tableau exists

For `D=1`, the partition is empty and the factorial Schur value is one, so
assume `D>=2`.  Let `R=binom(D,2)`, the number of nonzero rows of `lambda`,
and set

\[
                         T_0(i,j)=i+j+D.               \tag{2.1}
\]

It is strictly increasing in both directions.  For the staircase shape of
Note 1430,

\[
                         \max_{(i,j)\in\lambda}(i+j)=R+1.           \tag{2.2}
\]

Indeed, the rows of length `binom(k,2)` occur `D-k+1` times.  The last row
index in that block is `binom(D-k+2,2)`, and the exact difference is

\[
 {D\choose2}+1-{D-k+2\choose2}-{k\choose2}
                         =(D-k)(k-2)\geq0.             \tag{2.3}
\]

This proves the bound for every `2<=k<=D`, without an unstated convexity
step.  Thus
Thus

\[
 1\le T_0(i,j)\le R+D+1=N-D\le N.                     \tag{2.4}
\]

For this tableau the factor in (1.3) is

\[
 x_{T_0(i,j)}-(D+2j-1)\le D-(D+2j-1)=1-2j<0.          \tag{2.5}
\]

So `T_0` has strictly positive absolute weight.  Combining this with the
common-sign lemma proves

\[
 \boxed{(-1)^{|\lambda|}s_\lambda(X_D|a)=\Psi_D>0}      \tag{2.6}
\]

for every `D>=1`.

## 3. Consequence for the true-log minor

Equation (2.10) of Note 1430 is now unconditional:

\[
 \det A_D=(-1)^{\nu_D+\binom{D+2}{4}}{V_D\Psi_D\over K_D}\ne0.   \tag{3.1}
\]

Thus the true-log mixed-radix endpoint has an explicit sign for every
`D`.  This repairs endpoint nonvanishing without claiming any new
denominator cancellation.  The remaining arithmetic problem is still the
prime-by-prime lower bound for `v_p(Psi_D)` needed to reduce the safe
`(5/24)D^4 log D` clearing cost.

## 4. Verification

`tools/check-factorial-schur-column-crossing.py` checks the block Lipschitz
inequality, the staircase bound, the explicit nonzero tableau through a
large range of `D`, and exhaustively verifies the common-sign assertion for
all tableaux at `D<=3`.
