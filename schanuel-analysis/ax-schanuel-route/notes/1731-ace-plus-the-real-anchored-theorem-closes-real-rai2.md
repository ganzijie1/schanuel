# Note 1731. ACE plus the real anchored theorem closes real RAI2

## 1. Exact conditional statement

Let `alpha in Qbar cap R` be irrational and let `lambda in R` be nonzero.
Put

\[
 b_1=e^\lambda,\qquad b_2=e^{\alpha\lambda}.              \tag{1.1}
\]

Assume the following two statements.

1. **Real anchored theorem.**  For every
   `c in Qbar_{>0}\{1}` and every real algebraic irrational `delta`, the
   two numbers `log c` and `c^delta`, with their real branches, are
   algebraically independent over `Qbar`.
2. **ACE in arity two.**  If `(lambda,b_1,b_2)` were a defect-one minimal
   classical-exponential circuit, then there would be
   `(m,n) in Z^2\{0}` such that

   \[
   c=b_1^m b_2^n=e^{(m+n\alpha)\lambda}
     \in\overline{\mathbf Q}^{*}.                         \tag{1.2}
   \]

Then no such real defect-one circuit exists.  Consequently these two
inputs prove the real algebraic-direction rank-two statement

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,e^\lambda,e^{\alpha\lambda})\ge2.
                                                               \tag{1.3}
\]

This is a conditional implication.  Neither input is proved here.

## 2. Proof of the bridge

Set

\[
 \gamma=m+n\alpha.                                        \tag{2.1}
\]

The irrationality of `alpha` and `(m,n) != (0,0)` imply `gamma != 0`.
Since `lambda` and `gamma` are real, (1.2) gives `c>0`; moreover `c!=1`,
because `e^{\gamma\lambda}=1` with real nonzero `gamma lambda` is
impossible.  Hence

\[
 \log c=\gamma\lambda.                                    \tag{2.2}
\]

Consider the two algebraic slopes

\[
 \delta_1={1\over\gamma},\qquad
 \delta_2={\alpha\over\gamma}.                            \tag{2.3}
\]

They cannot both be rational, since otherwise
`alpha=delta_2/delta_1` would be rational.  Choose an irrational one.
For the real branches, (2.2) gives

\[
 c^{\delta_1}=e^\lambda=b_1,
 \qquad
 c^{\delta_2}=e^{\alpha\lambda}=b_2.                      \tag{2.4}
\]

The real anchored theorem therefore makes either `(log c,b_1)` or
`(log c,b_2)` algebraically independent.  But `log c=gamma lambda`, and
`gamma` is algebraic, so

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b_1,b_2)\ge2,               \tag{2.5}
\]

contradicting defect one in arity two.

## 3. Scope

The real hypotheses are essential to this particular deduction.  They make
the ACE character value positive and identify `gamma lambda` with the real
logarithm of `c`.  The anchored theorem of Note 1724 does not cover an
arbitrary complex character value or a nonreal logarithm branch.

The deduction is also specifically rank two.  In higher arity, one
algebraic character leaves several independent exponential directions, so
one anchored pair does not by itself establish the full Schanuel bound.

Thus the exact real rank-two ladder is

\[
 \text{algebraic direction}
 +\text{ACE}
 +\text{real anchored theorem}
 \Longrightarrow \text{real RAI2}.                        \tag{3.1}
\]

The first input still requires G3/G4, ACE is the open classical-exponential
input isolated in Note 1727, and the anchored theorem still requires the
uniform additive Hermite--Pluecker height theorem isolated in Note 1724.
No case of (1.3) is claimed unconditionally.

## 4. Exact checker

`tools/check-ace-anchored-rai2-bridge.py` checks the implication graph and,
for an exact quadratic test field, verifies the nonzero character slope,
the irrational-slope alternative, and the two exponent identities.  It is
only a finite algebraic audit of the proof pattern.
