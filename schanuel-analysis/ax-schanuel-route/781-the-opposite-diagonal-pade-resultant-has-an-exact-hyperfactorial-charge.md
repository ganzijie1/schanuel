# The opposite diagonal Padé resultant has an exact hyperfactorial charge

## Status

- **THEOREM:** the opposite diagonal Padé resultant is evaluated exactly.
- **THEOREM:** at every reduced rational centre, all cancellation between the two homogenized Padé values divides that fixed resultant.
- **BARRIER:** a single rational-centre Padé quotient therefore retains quadratic-logarithmic height at the approximation scale relevant to Note 780.
- **TARGET:** a joint determinant would still have to share this evaluation height across many small rows; the theorem below does not rule out such a genuinely coupled construction.

## 1. Integral diagonal Padé polynomials

Put

\[
 P_n(z)=\sum_{j=0}^n { (2n-j)!\over n!}{n\choose j}z^j,
 \qquad Q_n(z)=P_n(-z).
\]

Both lie in `Z[z]`, and `P_n` is monic.  Their quotient
`P_n(z)/P_n(-z)` is the diagonal `[n/n]` Padé approximant to
`exp(z)`.  Write

\[
 c_n=P_n(0)={(2n)!\over n!}.
\]

The coefficient formula gives the three-term recurrence

\[
 P_0=1,\qquad P_1=z+2,\qquad
 P_n=2(2n-1)P_{n-1}+z^2P_{n-2}.                 \tag{1}
\]

## 2. The adjacent determinant collapses to one monomial

Define

\[
 W_n(z)=P_n(z)P_{n-1}(-z)-P_n(-z)P_{n-1}(z).
\]

Applying (1) at `z` and `-z` cancels the first summands and gives

\[
 W_n(z)=-z^2W_{n-1}(z).
\]

Since `W_1(z)=2z`, induction proves the exact identity

\[
 \boxed{W_n(z)=2(-1)^{n+1}z^{2n-1}.}            \tag{2}
\]

This is the primitive adjacent Padé determinant.  In particular its
content is exactly `2`; there is no unrecorded factorial carrier in (2).

## 3. Exact opposite resultant

Let

\[
 C_n=\left|\operatorname {Res}(P_n,P_{n-1})\right|.
\]

At every root `beta` of `P_{n-1}`, recurrence (1) says
`P_n(beta)=beta^2P_{n-2}(beta)`.  Because the polynomials are monic,

\[
 C_n=c_{n-1}^2C_{n-1},\qquad C_1=1,
\]

and hence

\[
 C_n=\prod_{k=1}^{n-1}c_k^2.                    \tag{3}
\]

Now let `alpha` run through the roots of `P_n`.  Evaluating (2) at
`alpha` gives

\[
 P_n(-\alpha)P_{n-1}(\alpha)
   =2(-1)^n\alpha^{2n-1}.
\]

Taking the product over all roots and using (3) yields

\[
 \left|\operatorname {Res}(P_n(z),P_n(-z))\right|
 = {2^n c_n^{2n-1}\over\prod_{k=1}^{n-1}c_k^2}. \tag{4}
\]

Since `c_n/c_{n-1}=2(2n-1)`, the quotient of (4) at consecutive
indices is `2^(2n)(2n-1)^(2n-1)`.  Thus

\[
 \boxed{
 R_n:=\left|\operatorname {Res}(P_n(z),P_n(-z))\right|
 =2^{n(n+1)}\prod_{j=1}^n(2j-1)^{2j-1}.}        \tag{5}
\]

In particular

\[
 \log R_n=n^2\log n+O(n^2).                     \tag{6}
\]

## 4. Rational-centre cancellation is bounded by the resultant

Let `a,q` be coprime integers with `q>0`, and homogenize the two
values:

\[
 A_{n}(a,q)=q^nP_n(a/q),\qquad
 B_{n}(a,q)=q^nP_n(-a/q).
\]

They are integers.  A Bezout identity for `P_n(z)` and `P_n(-z)`,
after evaluation at `a/q` and homogenization, shows that

\[
 \gcd(A_n(a,q),B_n(a,q))\mid R_nq^{2n-1}.        \tag{7}
\]

For every prime `p|q`, monicity gives

\[
 A_n(a,q)\equiv a^n,\qquad
 B_n(a,q)\equiv(-a)^n\pmod p.
\]

Because `(a,q)=1`, neither value is divisible by `p`.  Removing the
coprime `q` factor from (7) proves the sharper exact divisibility

\[
 \boxed{\gcd(A_n(a,q),B_n(a,q))\mid R_n.}        \tag{8}
\]

This is stronger than an unspecified resultant estimate: (5) gives
the complete finite-place cancellation budget.

## 5. Consequence for the height ledger

For real `a/q`, one of `P_n(a/q)` and `P_n(-a/q)` is the evaluation of
the positive-coefficient polynomial `P_n` at `|a|/q`.  Therefore

\[
 \max(|A_n|,|B_n|)\ge q^n c_n.
\]

After primitive reduction, (8) gives the projective-height lower bound

\[
 h([A_n:B_n])\ge n\log q+\log c_n-\log R_n.     \tag{9}
\]

At the diagonal Padé approximation scale
`log q = 2n log n + O(n)`, equations (5)--(9) leave

\[
 h([A_n:B_n])\ge n^2\log n+O(n^2),              \tag{10}
\]

whereas the fixed-archimedean Padé error contributes only order
`n log n` in one row.  Thus ordinary primitive reduction of a single
Padé quotient cannot pay the evaluation-height bill in Note 780.

The conclusion is deliberately narrow.  It does **not** exclude a
multilevel joint determinant in which many small rows share one
evaluation lattice and a nonsplit exponential linking class changes
the primitive quotient.  It does show exactly what such a determinant
must beat: the hyperfactorial charge (5), not merely a loose
`O(n^2 log n)` estimate.

## 6. Interface with the Hasse carrier

Note 779 provides a determinant-one Pascal carrier for all coefficient
channels.  Applying that carrier to independent copies of the Padé
pair cannot improve (8), because a unimodular change of basis preserves
the primitive lattice and its Fitting ideal.  Consequently the next
legitimate target is a *joint* Padé--Hasse complex whose differential
contains the exponential normal-function/linking column from Note 776.
Without that nonsplit column, stacking more Hasse levels only repeats
the exact charge (5) in a different gauge.

