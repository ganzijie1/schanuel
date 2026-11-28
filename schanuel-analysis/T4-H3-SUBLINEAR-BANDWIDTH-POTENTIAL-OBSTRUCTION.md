# Sublinear bandwidth has an unavoidable quadratic height obstruction

Date: 2026-11-28

## 0. Verdict

Let (w=w(s)) and consider the truncated carrier

\[
 \mathcal C_{s,w}=\langle z^r y^k:0\le r,k<s,
                         k+r\le s-1+w\rangle_{\mathbf Z},
 \qquad N=\lfloor s^2/2\rfloor .                    \tag{0.1}
\]

If (w=o(s)), then every rational contact relation in this carrier whose
coefficient on (y^s) is one satisfies

\[
 \log H\ge \left(\frac12-o(1)\right)s^2.            \tag{0.2}
\]

In particular, **no fixed number of omitted antidiagonals, and no
sublinear number of them, can meet the required**
(log H=o(s^2)) **gate**.  This is a deterministic lower bound, not an
LLL observation.  It applies even before integrality is imposed.

The width-one carrier is therefore definitively excluded twice: its
endpoint grade already fails at (s=13), and even on ranks where the
grade is one its normalized height is necessarily quadratic.

```text
FIXED_WIDTH_HEIGHT_o_s2:              IMPOSSIBLE
SUBLINEAR_WIDTH_HEIGHT_o_s2:          IMPOSSIBLE
LOWER_BOUND_RATE:                     1/2-o(1)
MINIMUM_POSSIBLE_BANDWIDTH_SCALE:     OMEGA(s)
PREFIX_WITNESS_CRITICAL_FRACTION:      0.181675018786785...
LINEAR_WIDTH_SUFFICIENCY:             OPEN
SCHANUEL_PROVED:                      FALSE
```

## 1. Exponential-node multiplicities

The integral Pascal change (y=e^z-1) converts (0.1) to the columns
(z^re^{jz}).  At node (0\le j<s), their multiplicity is

\[
 m_j=\min(s,s+w-j).                                  \tag{1.1}
\]

The anchor is the single endpoint column (e^{sz}).  Both directions of
the Pascal change alter logarithmic sup height by only (O(s)), so it is
enough to prove (0.2) in exponential coordinates.

Suppose

\[
 e^{sz}+\sum_{j=0}^{s-1}\sum_{r=0}^{m_j-1}
 c_{j,r}z^re^{jz}=O(z^N).                            \tag{1.2}
\]

For every polynomial (P\) of degree below (N), pairing Taylor jets
with its coefficient vector gives the exact dual identity

\[
 P(s)+\sum_{j,r}c_{j,r}P^{(r)}(j)=0.                 \tag{1.3}
\]

## 2. The explicit dual witness

Set (n_j=m_j) for (j>w).  Their total is

\[
 T=\sum_{j=w+1}^{s-1}(s+w-j)
   =\frac{s(s-1)-w(w+1)}2.                           \tag{2.1}
\]

When (w=o(s)), for all sufficiently large (s), choose
(0\le n_j\le m_j) at the early nodes (j\le w) so that

\[
 \sum_{j=0}^{s-1}n_j=N-1.                           \tag{2.2}
\]

This is possible because (T\le N-1) and the early capacity exceeds the
remaining amount.  Define

\[
 P_s(x)=\prod_{j=0}^{s-1}(x-j)^{n_j}.                \tag{2.3}
\]

It has degree (N-1).  At every late node (j>w), its zero multiplicity
is the full available multiplicity (m_j), hence

\[
 P_s^{(r)}(j)=0\qquad(0\le r<m_j).                   \tag{2.4}
\]

Only the early nodes (j\le w=o(s)) survive in (1.3).

## 3. Uniform derivative estimate at the surviving nodes

At a surviving node write

\[
 P_s(x)=(x-j)^{n_j}Q_j(x).
\]

For (r=n_j+u<m_j\le s), Leibniz gives

\[
 P_s^{(r)}(j)=\frac{r!}{u!}Q_j^{(u)}(j).             \tag{3.1}
\]

Expanding the product defining (Q_j), with all distinct node distances
at least one, gives

\[
 |Q_j^{(u)}(j)|
 \le |Q_j(j)|\left(\sum_{i\ne j}\frac{n_i}{|j-i|}\right)^u
 \le |Q_j(j)|N^u.                                   \tag{3.2}
\]

Since (r\le s), equations (3.1)--(3.2) imply, uniformly in every
surviving (j,r),

\[
 \log |P_s^{(r)}(j)|
 \le\log|Q_j(j)|+O(s\log s).                        \tag{3.3}
\]

## 4. Endpoint-to-node logarithmic potential

For (j\le w), all early-root contributions to
(log|P_s(s)/Q_j(j)|) are nonnegative once (2w<s).  Keeping only the
late roots yields

\[
 \begin{split}
 \log\frac{|P_s(s)|}{|Q_j(j)|}
 &\ge \sum_{i=w+1}^{s-1}(s+w-i)
       \log\frac{s-i}{i-j}.                          \tag{4.1}
 \end{split}
\]

Because (w/s\to0) and (j/s\to0), the logarithmic singularities are
integrable and the sum is a uniform improper Riemann sum.  Therefore

\[
 \frac1{s^2}\sum_{i=w+1}^{s-1}(s+w-i)
       \log\frac{s-i}{i-j}
 \longrightarrow
 \int_0^1(1-x)\log\frac{1-x}{x}\,dx=\frac12.        \tag{4.2}
\]

Combining (3.3) and (4.2), every nonzero sampled derivative obeys

\[
 \log\frac{|P_s(s)|}{|P_s^{(r)}(j)|}
 \ge\left(\frac12-o(1)\right)s^2.                   \tag{4.3}
\]

There are at most (s^2) terms in (1.3).  The triangle inequality now
forces

\[
 \max_{j,r}|c_{j,r}|
 \ge \exp\!\left((\tfrac12-o(1))s^2\right).          \tag{4.4}
\]

The (O(s)) Pascal distortion transfers (4.4) back to the (y)-basis
and proves (0.2).

## 5. Consequence for the next carrier

The previous candidate "triangle plus one band" was too narrow for a
structural reason, not because its lattice reduction was insufficient.
Adding any (w=o(s)) bands leaves the same endpoint logarithmic capacity.

The next admissible search must use a **linear sector**

\[
 w(s)\sim\alpha s,qquad \alpha>0,                   \tag{5.1}
\]

and propagate its complete primitive Fitting class.  The natural
continuous diagnostic is the weighted logarithmic potential

\[
 U_\nu(\beta)=\int_0^1
 \nu(x)\log\frac{1-x}{|\beta-x|}\,dx,                \tag{5.2}
\]

where (0\le\nu\le\min(1,1+\alpha-x)) and
(\int\nu=1/2).  A positive lower bound for (U_\nu) on every node where
the multiplicity is not saturated produces another quadratic height
obstruction.  Determining the first (alpha) for which this obstacle can
vanish is now a precise weighted-potential/obstacle problem.

### 5.1 A rigorous first linear-width threshold

Let (w/s) tend to a fixed (alpha) in ((0,1)).  The rescaled capacity is

\[
 mu_alpha(x)=min(1,1+alpha-x),
 \qquad int_0^1 mu_alpha(x)dx
 =1/2+alpha-alpha^2/2.                               \tag{5.3}
\]

Delete the prefix capacity of mass

\[
 d(alpha)=alpha-alpha^2/2.                           \tag{5.4}
\]

Since (d(alpha)<alpha), this is the interval ([0,d(alpha)]), where the
capacity is one.  Saturate every root multiplicity after this prefix.
All nonzero derivative samples then lie inside the prefix.  The limiting
endpoint-to-sample potential is increasing in the sample location because
all roots lie to its right, so its minimum occurs at zero and equals

\[
 \begin{split}
 C(alpha)={}&int_{d(alpha)}^alpha log((1-x)/x)dx\\
 &+int_alpha^1(1+alpha-x)log((1-x)/x)dx.             \tag{5.5}
 \end{split}
\]

This continuous function has its first zero at

\[
 alpha_0=0.181675018786785... .                      \tag{5.6}
\]

For every fixed (alpha<alpha_0), the discrete prefix construction and
the derivative estimate of Section 3 give

\[
 log H >= (C(alpha)-o(1))s^2.                        \tag{5.7}
\]

Consequently any band sequence capable of little-(o(s^2)) height must
satisfy

\[
 liminf_{s to infinity} w(s)/s >= alpha_0.           \tag{5.8}
\]

The 18.17 percent threshold is a proved lower bound from one explicit
prefix witness, not a claim that widths above it suffice.  Optimizing over
non-prefix deficit sets can only raise the necessary threshold.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_sublinear_bandwidth_potential.py
```

The checker verifies the exact degree and capacity bookkeeping, finite
logarithmic ratios for constant, logarithmic, and square-root bandwidths,
and the numerical zero in (5.6).  The asymptotic proofs are the Riemann-sum
arguments above; finite computation is not used as an asymptotic proof.
