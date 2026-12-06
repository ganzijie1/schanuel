# Note 1977. Rook real-rootedness fails, but anisotropic Turan bounds would suffice

## 1. Matching expansion and its sign obstruction

For `d=4`, write

\[
 q(s)=\det(sI+C)=s^4+e_1s^3+e_2s^2+e_3s+e_4.           \tag{1.1}
\]

Because `C` is tridiagonal, this is the weighted matching polynomial
of a four-vertex path, with vertex weights `s+C_ii` and edge weights
`-C_{i,i+1}C_{i+1,i}=-beta_(i+1)/K^2`.  In the exact test
`(n,K)=(5,5)`, the three recurrence signs are

\[
 (\operatorname{sgn}\beta_1,\operatorname{sgn}\beta_2,
   \operatorname{sgn}\beta_3)=(-,+,-),                  \tag{1.2}
\]

so the matching weights have signs `(+,-,+)`.  The ordinary positive
weighted matching/rook real-rootedness theorem therefore does not
apply.

This is not merely a technical failure.  If (1.1) had four real
negative zeros, Newton's inequalities would make

\[
 a_j={e_j\over\binom4j}
\]

log-concave.  But at `(n,K)=(5,5)`, the first and third Newton
inequalities fail exactly:

\[
 3e_1^2-8e_2=-{10639292\over46848605}<0,                \tag{1.3}
\]

\[
 3e_3^2-8e_2e_4
 =-{3596009652\over146401890625}<0.                     \tag{1.4}
\]

Thus standard matching real-rootedness, and any nonnegative stable
multivariate rook polynomial that would specialize to it, is ruled
out for the actual coefficients.

## 2. Hurwitz in Turan-ratio coordinates

Set `e_0=1` and

\[
 T_j={e_j^2\over e_{j-1}e_{j+1}},\qquad j=1,2,3.        \tag{2.1}
\]

Direct cancellation gives

\[
 \Delta_2=e_1e_2\left(1-{1\over T_1T_2}\right),        \tag{2.2}
\]

and

\[
 \Delta_3=e_1e_2e_3
 \left(1-{1\over T_1T_2}-{1\over T_2T_3}\right).       \tag{2.3}
\]

Equations (2.2)--(2.3) are the Hurwitz conditions rewritten, not a new
proof.  They show precisely what quantitative log-concavity is needed.

## 3. A genuinely stronger but much weaker-than-Newton target

The following three inequalities are sufficient:

\[
 3e_1^2\ge4e_2,\qquad
 2e_2^2>3e_1e_3,\qquad
 3e_3^2\ge4e_2e_4.                                      \tag{3.1}
\]

Indeed, they say

\[
 T_1,T_3\ge{4\over3},\qquad T_2>{3\over2}.
\]

Therefore

\[
 {1\over T_1T_2}+{1\over T_2T_3}< {1\over2}+{1\over2}=1,
\]

which proves both Hurwitz determinants positive.  These bounds are
substantially weaker than Newton ultra-logconcavity, whose constants
would be `8/3, 9/4, 8/3`.

They are not equivalent to Hurwitz stability.  For example,
`(s^2+0.2s+1)^2` is strictly Hurwitz stable but violates the first
bound in (3.1).  Hence (3.1) is a real strengthening that could admit
a direct determinant or injection proof.

Exact scans of the arithmetic family support (3.1), including the
thin boundary `K=n`; the outer ratios drift toward the proposed
`4/3` scale as `n` grows, while the middle ratio remains substantially
larger.  This explains why the tempting uniform `3/2`-logconcavity
condition is too strong: the third ratio is already below `3/2` at
`(n,K)=(1200,1200)`, although (3.1) still holds.

The next useful combinatorial target is therefore not real-rootedness.
It is a signed matching/rook injection proving the three asymmetric
Turan inequalities (3.1), with the single negative middle-edge class
paired against the two positive outer-edge classes.

Run

    python tools/check-note1977-anisotropic-turan.py

