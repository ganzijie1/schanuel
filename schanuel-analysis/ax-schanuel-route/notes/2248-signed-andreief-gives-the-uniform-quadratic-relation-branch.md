# Note 2248. Signed Andreief gives the uniform quadratic relation branch

## 1. No determinant lower stability is needed

Note 2247 represented the algebraic relation sequence as

\[
 R_q=\int_{[0,R_*]}u^q\,d\nu(u),                  \tag{1.1}
\]

where \(\nu\) is a finite signed measure obtained by summing the
pushforwards of the finitely many product-tail measures, and
\(0<R_*<1\).  For the norm contradiction we need an upper bound for
every selected determinant.  We do not need a lower asymptotic or
control of the smallest Hankel eigenvalue.

## 2. Consecutive Hankel columns

Signed Andreief, followed by total variation, gives

\[
 \det(R_{q_0+i+j})_{0\le i,j<m}
 =\frac1{m!}\int
   \prod_{a=1}^m u_a^{q_0}\Delta(u)^2
   \prod_{a=1}^m d\nu(u_a).                       \tag{2.1}
\]

Since \(|u_a|\le R_*\),

\[
 \boxed{
 |\det(R_{q_0+i+j})|
 \le \frac{\|\nu\|_{\rm TV}^m}{m!}
 R_*^{,m q_0+m(m-1)}.}                           \tag{2.2}
\]

Thus the relation sequence supplies the strict quadratic analytic rate

\[
 -\log R_*\;m^2+O(mq_0+m\log m).                  \tag{2.3}
\]

No positivity of \(\nu\) and no noncancellation hypothesis is used.

## 3. Arbitrary selected columns

For \(0\le j_0<\cdots<j_{m-1}\), Andreief gives

\[
 \det(R_{q_0+i+j_b})_{i,b<m}
 =\frac1{m!}\int
   \det(u_a^i)_{i,a<m}\det(u_a^{j_b})_{b,a<m}
   \prod_a u_a^{q_0}d\nu(u_a).                   \tag{3.1}
\]

Expanding both alternants by permutations yields the uniform estimate

\[
 \boxed{
 |\det(R_{q_0+i+j_b})|
 \le m!\,\|\nu\|_{\rm TV}^m
 R_*^{,m q_0+\frac{m(m-1)}2+\sum_bj_b}.}          \tag{3.2}
\]

For every selection from a width-\(Cm\) redundant packet,
\(\sum_bj_b\ge m(m-1)/2\), so (3.2) retains at least the same
\(-\log R_*\,m^2\) rate as (2.2), uniformly in the selection.  Larger
column indices only improve it.

This is exactly the every-selection quantifier required by the low-
occupancy branch of Note 2246.

## 4. Algebraicity and nonvanishing are separate

The entries \(R_q=P(g_{\mathbf b+\boldsymbol\lambda q})\) are algebraic
Pluecker-circuit coordinates.  Equation (1.1) is used only to estimate
their complex absolute values.  If a selected Hankel determinant already
vanishes, that is already the desired conclusion; otherwise the
algebraic norm lower bound applies.  Therefore no positivity or generic
nonvanishing theorem for the signed Hankel determinant is required.

The independent Cartesian cutoff choice of Note 2232 remains available
when a particular scalar relation coordinate must be nonzero for a pivot
replacement, but it is not an assumption in (2.2) or (3.2).

## 5. What remains of RBHV

The analytic half of RBHV is now explicit.  For each embedding \(\sigma\),
let

\[
 R_{*,\sigma}=\max_{\alpha\in\mathcal S_L(P)}
 \prod_i\rho_{i,\sigma}^{\lambda_i\alpha_i}.       \tag{5.1}
\]

The packed relation gain is obtained from
\(\sum_\sigma-\log R_{*,\sigma}\) times the exact packet density.  The
remaining arithmetic calculation is to subtract:

1. pathwise logarithm lcms;
2. homogenizing Pluecker powers and center heights;
3. the local-to-global Smith transition;
4. the Hilbert/pivot content already present in the shared reservoir.

Only the **relative** new content may be charged.  The unresolved test is
whether the resulting net coefficient is positive on a cofinal
anisotropic slope family.  This is now a finite explicit coefficient
comparison, not an analytic Hankel-stability conjecture.

## 6. Verification

Run `python tools/check-note2248-signed-andreief.py`.

