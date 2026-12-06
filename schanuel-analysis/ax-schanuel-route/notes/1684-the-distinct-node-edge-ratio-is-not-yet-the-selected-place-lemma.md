# Note 1684. A distinct-node edge ratio is not yet the mixed-alternant selected-place lemma

## 1. Audit result

Retain the contradiction hypothesis and notation of Notes 1659 and 1663:

\[
 b=e^\lambda\in\overline{\mathbf Q}^{\,*},\qquad
 \theta=b^\alpha,\qquad P(\lambda,\theta)=0,
\]

and use the economical packet

\[
 \beta_{ij}=i+j\alpha,\quad 0\leq i,j<r,
 \qquad r=\lceil\sqrt{2ST}\rceil,\qquad N=ST.       \tag{1.1}
\]

The answer to the question posed after Notes 1679--1682 is **no**.  Even
if one grants the desired distinct-node estimate

\[
 -\log\left|{\widehat\Delta_{L+1}\over\widehat\Delta_L}\right|_\sigma
 \leq C_S\{T\log(T+2)+\operatorname {gap}(\boldsymbol\beta)\}, \tag{1.2}
\]

uniformly for \(L\ll_ST\), it does not yet imply the mixed-alternant
selected-place lemma of Note 1663.  Estimate (1.2) is a local analytic
statement about one rectangular Schur chain at the chosen real embedding.
The target is either

\[
 -\log { |V|_\sigma\over\max_u|a_u|_\sigma}
 \leq C_0B_s+C'S(s-T)\log(T+2)+O_S(s),              \tag{1.3}
\]

for every first surviving Ferrers jet and every required column deletion,
or the stronger arithmetic statement

\[
 -\log|G_s(\theta)|_\sigma
 \leq C_0\{B_s+q_s^2\log(q_s+2)\}+O_S(s),          \tag{1.4}
\]

after primitive polynomial normalization.  Here \(C_0,C'\) must be
independent of \(S,T,s\).  Neither the passage from the rectangular ratio (1.2) to the
local projective statement (1.3), nor the passage from (1.3) to the
primitive statement (1.4), follows from the present notes.

## 2. Exact parameter alignment and the \(\delta\)-tradeoff

The convenient choice \(r^2\geq2N\) in Note 1659 is not optimal.  More
generally, take

\[
 M=r^2=\lceil(1+\delta)N\rceil,\qquad \delta>0,               \tag{2.1}
\]

up to harmless square-packet rounding.  The \(N\) initial jet conditions
then leave a kernel of dimension at least
\(M-N\asymp\delta N\).

Because the exponents are distinct and real, their exponentials form an
extended complete Chebyshev system.  If \(s\) is the minimum vanishing
order at the \(S\) centres, every centre has order at least \(s\), and
therefore

\[
 Ss\leq M-1,\qquad
 T\leq s<{M\over S}=(1+\delta)T+O_S(1).             \tag{2.2}
\]

Thus the extra common depth \(L=s-T\) obeys

\[
 0\leq L<\delta T+O_S(1).                            \tag{2.3}
\]

This strictly improves the single-centre bound \(s<M\) used in Note 1659.
It shrinks the required extra-jet range, but does not make it fixed depth
for fixed \(\delta\); the terminal jet can also lie on a nonrectangular
Ferrers boundary.

For \(\beta=i+j\alpha\), one has \(|\beta|=O(r)\).  Since \(\alpha\) is a
fixed algebraic irrational, its conjugate heights and inverse gaps have
logarithm \(O_\alpha(\log r)\).  A Ferrers edge meeting \(O(SL)\) old-new
gap factors therefore has the hoped-for scale \(O(SL\log T)\), hence
\(O(S\delta T\log T)\) under (2.3).

The explicit column factor

\[
 f_N(\beta)=\prod_{p=0}^{N-1}(\beta-p)
\]

has height \(O_\alpha(N\log(r+N))=O_S(T\log T)\) per coordinate.  Note
1680 shows that it may be divided before Bareiss elimination; projectively
one pays the maximum coordinate cost, not the product over all coordinates.
At the selected embedding, sharper ratios of these factors may cancel with
the gamma factors.  That cancellation has not been proved simultaneously
for all economical-column deletions.

The optimistic large-kernel Siegel ledger changes with \(\delta\).  The
standard quotient \(N/(M-N)\) is \(O(1/\delta)\), so the expected main
coefficient-height scale is

\[
 B_s\ll {C\over\delta}T\log T+O_S(T),               \tag{2.4}
\]

rather than a \(\delta\)-uniform constant.  Meanwhile
\(q_s=O(rS)=O_S(\sqrt T)\), so
\(q_s^2\log(q_s+2)=O_S(T\log T)\).  This is the intended tradeoff:
a large kernel makes the global height linear rather than quadratic, while
ECT confines the remaining local jet depth to \(\delta T\).

By contrast, taking only \(N+1\) columns gives a one-dimensional kernel.
ECT then forces the minimum common order to be \(s=T\), but direct
cofactors pay

\[
 \sum_{n=1}^{S}\sum_{t=0}^{T-1}t\log r
 ={ST(T-1)\over2}\log r=\Theta_S(T^2\log T).        \tag{2.5}
\]

Thus the \(M=(1+\delta)N\) large kernel is not cosmetic: it exchanges the
quadratic cofactor height for a \(1/\delta\) Siegel constant and an extra
depth below \(\delta T\).

### 2.1 The conditional \(\delta\)-closure

Suppose a genuine distinct-node theorem proves, for every required Ferrers
edge and all economical-column deletions, a local projective cost

\[
 -\log(\hbox{normalized edge})\leq
 C' SL\log T+O_S(T),                                \tag{2.6}
\]

with \(C'\) independent of \(S,\delta,T\).  Then (2.3) bounds this by
\(C'S\delta T\log T+O_S(T)\).  Zero removal gains
\[
 {S\over2}(T+L)\log T+O_S(T).
\]
One may first fix \(\delta>0\) so that \(C'\delta<1/4\), and then choose
\(S\gg C/\delta\) to dominate the Siegel-height contribution (2.4).
Under these two uniform hypotheses the parameter ledger conditionally
closes.  This is a sharper target than an arbitrary fixed-\(S\) bound.

The coalesced gamma quotient is consistent with (2.6): for
\(d=SL<\delta N+O_S(1)\),
\[
 \log{\Gamma(N+d+1)\over\Gamma(N+1)}
 =d\log N+O(d+d^2/N)=O(S\delta T\log T).            \tag{2.7}
\]
But it is normalized relative to the polynomial Hermite pivot.  It does
not yet control the base economical cofactor, all base-to-economical
column exchanges, or the selected coefficient norm.  Their currently
available global base-change scale is \(O(N\log T)=O(ST\log T)\), and the
raw bound is (2.5).  Proving their projective cancellation is part of the
uniform Ferrers-edge lemma, not a consequence of (2.7).

There is no conflict with pure linear algebra.  It produces a nonzero
\(M\)-term exponential polynomial satisfying the \(N<M\) initial
conditions, and ECT permits these \(N\) zeros and up to \(M-1\) total
zeros.  Hence any purported local lower bound that beats zero removal for
every such function has necessarily omitted a base-change,
column-normalization, gap, or coefficient-norm term.  The
\(\delta\)-ledger shows that a suitably uniform arithmetic-projective
theorem would contradict the alleged algebraic relation, not the
unconditional existence of the complex kernel.

## 3. What the edge ratio would prove locally

Let \(A(\theta)\) be an \(N\)-by-\((N+1)\) selected economical jet matrix,
and let

\[
 c_u(\theta)=(-1)^u\det A_{\widehat u}(\theta)
\]

be its cofactor kernel.  If a theorem covered every adjacent column
exchange needed to pass between the \(N+1\) deletions, then it could bound
the local projective spread

\[
 \log {\max_u|c_u(\theta)|_\sigma\over
              \min_{u:c_u\ne0}|c_u(\theta)|_\sigma}.          \tag{3.1}
\]

If, in addition, the same theorem covered every one-row Ferrers
augmentation representing the first nonzero order \(s\), it would give
(1.3) directly.  This would bypass primitive content entirely: multiplying
all cofactors by \(H(\theta)\ne0\) changes neither (3.1) nor

\[
 {|V|_\sigma\over\max_u|a_u|_\sigma}.                        \tag{3.2}
\]

The currently proposed ratio (1.2) is only for consecutive rectangular
blocks.  The actual first surviving derivative may lie on an arbitrary
Ferrers boundary, and the cofactor vector ranges over all \(N+1\) column
deletions.  Positivity of one nested chain does not control cancellation in
all these exchanges.  The missing local statement is therefore:

> **Height-sensitive projective Ferrers-edge lemma.**  For every economical
> \(N\)-by-\((N+1)\) column packet, every deletion, and every first surviving
> Ferrers row with \(T\leq s<M/S\), and every primitive kernel class of
> projective coefficient height \(B\), the normalized
> augmented-minor/base-minor ratio has cost
> \[
> C_0B+C'S(s-T)\log T+O_S(s),
> \]
> with \(C_0,C'\) independent of \(S,\delta,T\).

This is stronger than (1.2) in its quantifiers, its constants, and its
arithmetic input.  Omitting \(B\) would assert a purely local conditioning
bound for every complex kernel.  Such a bound cannot close with a smaller
constant than zero removal, because linear algebra unconditionally supplies
those kernels.  The low-height qualification is where the alleged
algebraic relation enters the contradiction ledger.

## 4. Why \(C_S\) is not enough

After division by the selected-place coefficient norm, zero removal has
the schematic form

\[
 \log {|V|_\sigma\over\max_u|a_u|_\sigma}
 \leq -{S\over2}s\log s+O_S(s).                    \tag{4.1}
\]

A lower bound with cost \(C_ST\log T\) contradicts (4.1) only if its
leading constant is eventually smaller than the zero gain, schematically

\[
 C_S < {S\over2}\,{s\over T}.                      \tag{4.2}
\]

An assertion made separately for each fixed \(S\) gives no such
inequality: \(C_S=S^2\), for example, is compatible with (1.2) and never
closes the argument.  The required theorem must give \(C_S=o(S)\), or,
as in Notes 1659 and 1663, a leading \(C_0\) independent of \(S\), with
all \(S\)-dependence relegated to lower-order \(O_S(T)\) terms.

## 5. Primitive normalization: which arithmetic item is actually missing

Write the polynomial cofactor vector before evaluation as

\[
 c_u(\Theta)=H(\Theta)d_u(\Theta),\qquad
 \gcd_u d_u=1.                                      \tag{5.1}
\]

The local ratios \(c_u(\theta)/c_v(\theta)\) do not see \(H(\theta)\).
Consequently (1.2) cannot identify \(H\), the coefficient fractional ideal
of the \(d_u\), or the Weil height of the primitive tuple \([d_u]\).  The
four bookkeeping items have the following status.

| item | supplied by (1.2)? | needed for a direct projective proof? | needed for (1.4)? |
|---|---:|---:|---:|
| selected-place rectangular ratio | yes | yes, but with wider quantifiers | insufficient alone |
| explicit \(f_N(\beta)\) denominator tuple | locally | yes, at \(O_S(T\log T)\) cost | yes |
| polynomial \(\Theta\)-content \(H\) | no | not as a local scalar, but its removal must preserve the height bound | yes, to identify the primitive numerator |
| coefficient fractional ideal and global Weil height | no | yes, as the low-height qualification | yes |

Thus the most economical continuation is not first to compute the Fitting
gcd in isolation.  It is to prove the height-sensitive projective
Ferrers-edge lemma, including a primitive projective-height construction.
If one
insists on deriving the literal mixed-alternant lemma (1.4), the missing
arithmetic inequality is instead the following adelic primitive-height
bound:

\[
 \boxed{
 h([d_u]) + \log N_{K_0/\mathbf Q}(\mathfrak d(d))
 \leq {C_0\over\delta}T\log(T+2)+O_S(T),}           \tag{5.2}
\]

together with

\[
 \boxed{
 -\log|G_s(\theta)|_\sigma
 \leq C_0\{h([d_u])+q_s^2\log(q_s+2)\}+O_S(s).}   \tag{5.3}
\]

Here \(\mathfrak d(d)\) is the common denominator ideal of the primitive
coefficient tuple.  Bound (5.2) must replace the presently proved
\(O_S(T^2\log T)\) estimate (2.5).  Bound (5.3) is precisely a
relation-sensitive selected-place inequality; it is not a consequence of
the product formula because \(\theta\) is transcendental over the constant
number field.  Controlling \(H(\theta)\) separately would merely reintroduce
this same selected-place problem.  Therefore the decisive missing item is
not a formal Bareiss division, but either the local projective
Ferrers-edge theorem or the pair (5.2)--(5.3).

## 6. Conditional contradiction ledger

If the height-sensitive projective Ferrers-edge lemma is granted, including
the explicit column-factor and gap costs, then the \(\delta\)-ledger gives

\[
 -\log {|V|_\sigma\over\max|a_u|_\sigma}
 \leq {C_0C\over\delta}T\log T
      +C'S\delta T\log T+O_S(T).                   \tag{6.1}
\]

First choose \(\delta\) with \(C'\delta<1/4\).  Then choose
\(S\) larger than a constant multiple of \(C_0C/\delta\).  Comparing
(6.1) with (4.1) conditionally gives the anchored Gel'fond contradiction
for all sufficiently large \(T\).  A separate formula for the primitive
\(\Theta\)-content is unnecessary only if the projective-height clause of
the lemma already survives saturation and denominator clearing.

What has **not** been proved is the hypothesis just stated.  Notes
1679--1682 establish first-layer fixed-\(S\) positivity, fixed-depth bounds,
and the exact growing-depth edge cancellation only in the coalesced model.
They do not establish all economical-column exchanges, arbitrary Ferrers
augmentations, an \(S\)-uniform leading constant at distinct nodes, or the
required primitive projective-height clause.
Accordingly neither the anchored statement nor Schanuel's conjecture is
proved here.

`tools/check-full-contradiction-ledger.py` verifies the parameter scales,
the quadratic raw-height term, the additive target scale, projective
content cancellation, the \(\delta\)-tradeoff, and the necessity of an
\(S\)-uniform leading
constant.
