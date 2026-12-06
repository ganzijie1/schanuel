# Note 2050. What the Catalan determinant machine actually transfers to \(e+\pi\)

## 1. Scope and verdict

This note extracts the complete proof architecture of OpenAI's 44-page
preprint *Catalan's constant is irrational* and compares it with Note
2038's exact \(e+\pi\) mixed kernel.  The PDF divides as follows:

- introduction and strategy, pages 1--3;
- rows, moments, rationality, and the prime \(2\), pages 4--9;
- odd-prime denominator control, pages 10--19;
- nonvanishing at prime scales, pages 20--25;
- real-place determinant bounds, pages 26--31;
- logarithmic energy reduction, pages 32--35;
- exact rational certificate, pages 36--42;
- product-formula contradiction, page 42, followed by references.

The proof is a signed \(48N\) by \(48N\) determinant argument with four
logically independent modules:

\[
\boxed{\text{conditional rationality}
+\text{prime-scale nonvanishing}
+\text{finite-place lower bound}
+\text{real-place upper bound}.}                              \tag{1.1}
\]

The architecture is useful for \(e+\pi\), but the numerical certificate
and the finite-prime constants do not transfer.  No statement below proves
\(e+\pi\) irrational.

## 2. Original parameters, rows, and determinant

For every positive integer \(N\), the paper fixes

\[
\begin{gathered}
n=48N,\quad a=11N,\quad b=7N,\quad q=g=4N,\quad h=2N,\\
L=n+a=n+b+q=59N,\quad C=L+g=63N,\\
H=C+h=65N,\quad A=a+2g=19N.                                  \tag{2.1}
\end{gathered}
\]

Thus

\[
\alpha=\frac{11}{48},\quad\beta=\frac7{48},\quad
\gamma=\frac4{48},\quad\eta=\frac2{48},\quad
\delta=\frac{q+g+h}{n}=\frac5{24}.                            \tag{2.2}
\]

Put

\[
f(t)=\sqrt{1-t^2},\quad w=\frac{t}{1+f},\quad
t=\frac{2w}{1+w^2},\quad f=\frac{1-w^2}{1+w^2}.                \tag{2.3}
\]

The involution \(w\mapsto w^{-1}\) fixes \(t\) and negates \(f\).  For
\(0\le r<n\), define

\[
R_r=(1-t)^ht^{C-1}w^{r-g},\qquad
P_r=\frac{R_r+R_r^*}{2},\qquad
D_r=\frac{t(R_r^*-R_r)}{2f}.                                  \tag{2.4}
\]

If \(d=|r-g|\), then

\[
\begin{aligned}
P_r&=(1-t)^ht^{C-1}T_d(1/t),\\
D_r&=\operatorname {sgn}(r-g)(1-t)^ht^{C-1}U_{d-1}(1/t).
\end{aligned}                                                  \tag{2.5}
\]

They are integer polynomials satisfying

\[
\operatorname {supp}P_r\subset\{A,\ldots,H-1\},\qquad
\operatorname {supp}D_r\subset\{A+1,\ldots,H-1\},              \tag{2.6}
\]

and the decisive contact identity is

\[
\frac{tP_r}{f}-D_r=\frac{tR_r}{f}
=O(t^{C+r-g})=O(t^L).                                         \tag{2.7}
\]

For nonnegative \(i,j\), define

\[
\begin{aligned}
M(i,j)&=\int_{-1}^1\int_0^1
\frac{|t|}{f(t)}\frac{t^is^j}{1-ts}\,ds\,dt,\\
Z(i,j)&=\int_0^1\int_0^1\frac{t^is^j}{1-ts}\,ds\,dt.           \tag{2.8}
\end{aligned}
\]

For \(b\le j<L\), the raw column is

\[
F_j(r)=M(P_r,j)-\frac32Z(D_r,j).                               \tag{2.9}
\]

The determinant is

\[
\boxed{
\Delta_N=\det_{0\le r,k<n}
\left(
M(P_r,s^{b+k}(1-s)^q)
-\frac32Z(D_r,s^{b+k}(1-s)^q)
\right).}                                                     \tag{2.10}
\]

It equals \(\det(\mathcal F\mathcal T)\), where \(\mathcal F\) has
\(n+q\) raw columns and

\[
\mathcal T_{j,k}=(-1)^{j-b-k}\binom q{j-b-k}.                  \tag{2.11}
\]

The redundant columns are later spent on local denominator improvement.

## 3. Block I: conditional rationality

Define

\[
c_l=4^{-l}\binom{2l}{l},\qquad
m_i=\begin{cases}
\displaystyle\frac{2}{(i+1)c_{i/2}},&i\text{ even},\\
0,&i\text{ odd}.
\end{cases}                                                   \tag{3.1}
\]

The boundary starts are

\[
K^-_0=K^+_0=4G,\qquad K^+_1=\frac{\pi^2}{4}
=\frac32\zeta(2).                                              \tag{3.2}
\]

After setting those transcendental starts to zero, the paper constructs
rational arrays \(M^0,Z^0\) and proves

\[
\begin{aligned}
M(i,j)&=M^0(i,j)+4G\,c_{(i-j)/2}
+\frac32\zeta(2)c_{(j-i-1)/2},\\
Z(i,j)&=Z^0(i,j)+[i=j]\zeta(2).                               \tag{3.3}
\end{aligned}
\]

The coefficient of \(\zeta(2)\) in (2.9) is

\[
\frac32[t^j]\left(\frac{tP_r}{f}-D_r\right)=0
\qquad(j<L),                                                   \tag{3.4}
\]

by (2.7).  Hence

\[
F_j(r)\in\mathbf Q+\mathbf QG,\qquad
G\in\mathbf Q\Longrightarrow\Delta_N\in\mathbf Q.             \tag{3.5}
\]

This is conditional rationality, not raw integrality.  The proof keeps
rational entries and controls denominators locally.

### Transfer to \(e+\pi\)

For Note 2038's functional,

\[
\mu_k(S)=\Lambda_S(x^k)=(-1)^k(!k\,S-k!)\in\mathbf Z[S].       \tag{3.6}
\]

If \(S=e+\pi=a/b\), then \(b\mu_k(a/b)\in\mathbf Z\).
After exact beta-denominator clearing, the signed determinant is already
in \(\mathbf Z[S]\).  There is no nuisance \(\zeta(2)\) channel to cancel.
The portable lesson is the method: identify every boundary period first,
then cancel unwanted channels coefficientwise before estimating.

## 4. Block II: prime-scale nonvanishing

Under \(G\in\mathbf Q\), the paper proves that for every sufficiently
large prime \(p\),

\[
\boxed{v_p(\Delta_p)=-96p=-2(48p).}                            \tag{4.1}
\]

At base scale \(N=1\), define the \(49\) by \(48\) matrix

\[
\mathcal B(r,k)=\sum_{j=0}^4(-1)^j\binom4j
\left\{M^0(\underline P_r,7+k+j)
-\frac32Z^0(\underline D_r,7+k+j)\right\}.                     \tag{4.2}
\]

Let \(\mathcal B_0\) use rows \(0,\ldots,47\), and
\(\mathcal B_1\) rows \(1,\ldots,48\).  The finite certificate is

\[
\det\mathcal B_0\ne0,\qquad
\det(\mathcal B_0+\mathcal B_1)\ne0,\qquad
\det(\mathcal B_0-\mathcal B_1)\ne0.                           \tag{4.3}
\]

Two palindromic bases give a transition \(\Pi\) with eigenvalues
\(0,1,-1\), of multiplicities \(1,(p-1)/2,(p-1)/2\).  The reduced
growing matrix factors as

\[
\begin{aligned}
\mathcal L_p&=\mathbf a^T\otimes\mathcal B_0
+\mathbf b^T\otimes\mathcal B_1,\\
\det\mathcal L_p
&=(\det\mathbf a)^{48}\det\mathcal B_0\\
&\quad\cdot\det(\mathcal B_0+\mathcal B_1)^{(p-1)/2}
\det(\mathcal B_0-\mathcal B_1)^{(p-1)/2}.                    \tag{4.4}
\end{aligned}
\]

The paper lists all \(144\) Gaussian pivots modulo \(101\).  The checker
for this note reconstructs the rational arrays, Chebyshev rows, four
finite differences, and all three matrices, and reproduces every pivot.

### First exact \(e+\pi\) digit reduction

The Catalan Frobenius factorization does not apply to factorial moments,
but there is a clean replacement.  For odd prime \(p\),
\(1\le m<p\), and \(0\le r<p\),

\[
!(mp+r)\equiv(-1)^m\,!r\pmod p.                               \tag{4.5}
\]

In the factorial sum for \(!n\), all terms below \(mp\) contain the
factor \(mp\), while
\((mp+r)!/(mp+k)!\equiv r!/k!\pmod p\).  Therefore

\[
\boxed{\mu_{mp+r}(S)\equiv(-1)^r\,!r\,S\pmod p.}               \tag{4.6}
\]

If \(S=a/b\) and \(p\nmid ab\),

\[
b\mu_{mp+r}(a/b)\equiv(-1)^r\,!r\,a\pmod p.                   \tag{4.7}
\]

This is a real transferable formula, but not nonvanishing: its right
side forgets \(m\), so a naive block matrix can lose rank.  The concrete
missing theorem is an \(e+\pi\) analogue of (4.4), using scaled signed
rows and redundant beta-filter columns to produce finitely many
invertible fixed blocks.

## 5. Block III: real-place smallness

Andreief is applied twice.  Cauchy's double alternant gives

\[
\det\left[\frac1{1-t_is_j}\right]
=\frac{V(t)V(s)}{\prod_{i,j}(1-t_is_j)}.                       \tag{5.1}
\]

The determinant integral has one \(t\)-Vandermonde and two
\(s\)-Vandermondes:

\[
\Delta_N=\frac1{(n!)^2}\int\!\!\int
\mathcal R_n(x)
\frac{V(t)V(s)^2}{\prod_{i,j}(1-t_is_j)}
\prod_js_j^b(1-s_j)^q
\prod_it_i^{C-1}(1-t_i)^h\,ds\,d\mu^n(t).                     \tag{5.2}
\]

The two-sheet row determinant \(\mathcal R_n\) is bounded by:

1. a uniform holomorphic interpolation estimate when

\[
\sum_i\frac{1-x_i^2}{1+x_i^2}\le n-1-2g;                     \tag{5.3}
\]

2. a Hadamard estimate in the complementary case.

The interpolation proof uses a compressed Hardy-space multiplication
operator, so the evaluation determinant cancels algebraically.  It avoids
an inverse-Vandermonde condition number; this operator idea is genuinely
portable.

For \(\kappa=2,1\), the external fields are

\[
\begin{aligned}
W_\kappa(x)
&=(\alpha+2\gamma)\log|x|+2\eta\log(1-x)\\
&\quad-(\kappa/2+\alpha+\eta+\gamma)\log(1+x^2),\\
W_s(s)&=\beta\log s+\gamma\log(1-s),\\
D(x)&=2\gamma-\frac{2x^2}{1+x^2}.                             \tag{5.4}
\end{aligned}
\]

Matched damping gives two negative-square identities.  Trial sequences
\(p_k,v_k\) reduce the energy to two one-variable suprema.  The exact
certificate uses degree \(10\) data for \(\kappa=2\), degree \(8\) for
\(\kappa=1\), and \(\lambda_1=2.47405979\), proving

\[
\limsup_{N\to\infty}
\left(\frac{\log|\Delta_N|}{n^2}-\frac12\log2\right)
\le-2.290939875.                                              \tag{5.5}
\]

### Transfer to \(e+\pi\)

Andreief, Cauchy--Binet, logarithmic energy, matched damping, and rational
stationary-point certificates are portable methods.  The constants and
trial sequences are not.  Note 2038's exact kernel is

\[
\begin{aligned}
C_{rk}(S)=\int_0^1\int_{-\infty}^{1}
&y^k(1-y)^hK_L(xy)\\
&\cdot\bigl(y^{b_P}P_r(x)+y^{b_D}D_r(x)\bigr)
\,d\nu_S(x)\,dy.                                             \tag{5.6}
\end{aligned}
\]

It lives on an exponential half-line, uses a truncated Cauchy kernel,
and has a different row determinant.  Its external field is
Laguerre-type and must be derived afresh.

The warning is quantitative:

\[
2.290939875-2.29084=0.000099875.                              \tag{5.7}
\]

The Catalan proof has no robustness margin large enough to absorb an
uncharged denominator or endpoint term.

## 6. Block IV: prime and \(2\)-adic arithmetic

This is a denominator theorem, not a content theorem.

At \(2\), a smoothed moment and two discrepancy kernels split each raw
column into three types.  Alternation forces distinct coefficient indices
and yields

\[
v_2(\Delta_N)\ge
-\left(\frac{\delta}{2}+\frac{\delta^2}{8}\right)n^2
-O_G(n\log n)
=-\frac{505}{4608}n^2-O_G(n\log n).                           \tag{6.1}
\]

For odd primes, paired columns and local integral elimination improve
selected columns from \(p^{-2}\mathbf Z_p^n\) to
\(p^{-1}\mathbf Z_p^n\) or \(\mathbf Z_p^n\).  The exact loss function
has area

\[
\int_0^{65}d(x)\,dx=\frac{8609}{2}.                            \tag{6.2}
\]

The prime number theorem gives

\[
\sum_{p\text{ odd}}v_p(\Delta_N)\log p
\ge-\frac{8609}{4608}n^2-o(n^2).                              \tag{6.3}
\]

For nonzero rational \(\Delta_N\), the product formula yields

\[
\liminf
\left(\frac{\log|\Delta_N|}{n^2}-\frac12\log2\right)
\ge
-\frac{8609}{4608}
-\left(\frac12+\frac{505}{4608}\right)\log2
>-2.29084.                                                     \tag{6.4}
\]

Together with (4.1) and (5.5), this is the contradiction.

### Transfer to \(e+\pi\)

The unfiltered moments (3.6) are integral polynomials, so the Catalan
\(p^{-2}/p^{-1}\) layers disappear rather than transfer.  The new costs
come from beta denominators, row normalization, and primitive content.
Note 2038 separately proves

\[
2^{g^2}\mid F_N(S)                                            \tag{6.5}
\]

for its reflection-compatible signed packet.  This is actual content;
(6.1) is only a lower bound on a possible denominator valuation.

The correct \(e+\pi\) target is a primitive valuation identity:

\[
\begin{aligned}
&\text{exact beta-denominator cost}\\
&\quad-\text{all prime-by-prime column improvements}\\
&\quad-\text{complete determinant content}
=\text{net arithmetic cost}.                                 \tag{6.6}
\end{aligned}
\]

Only then can the real energy of (5.6) be compared with arithmetic cost.
The constants \(505/4608\) and \(8609/4608\) are unavailable for the
new kernel.

## 7. Exact transplant ledger

| Catalan component | Status for \(e+\pi\) |
|---|---|
| Conditional scalar rationality | Transfers and is simpler by (3.6). |
| Cancellation of \(\zeta(2)\) | Not needed now; remains a channel-design pattern. |
| Integral Chebyshev rows | Algebraically reusable; compact two-sheet estimates do not follow. |
| Binomial column filter | Reusable; redundant columns can finance local prime improvements. |
| Prime-scale nonvanishing | Does not transfer; (4.6) is only a seed. |
| Mod-\(101\) certificate | Specific to \(\mathcal B_0,\mathcal B_1\). |
| Andreief and Cauchy alternant | Structural method transfers when the new kernel supports it. |
| Hardy-space interpolation | Potentially transferable after a suitable compactification. |
| Certified energy trial sequences | Must be recomputed. |
| Constants \(505/4608\), \(8609/4608\) | Do not transfer. |
| Reflection content \(2^{g^2}\) | Belongs to the \(e+\pi\) packet and requires reflection-compatible masks. |

## 8. Next concrete experiment

The closest faithful transfer is:

1. choose one proportional signed \(e+\pi\) family whose scale \(N=p\)
   admits residue extraction;
2. use (4.6) to write its reduction as a finite block matrix;
3. test whether a successor-row shift restores the rank lost by the
   residue-only moment;
4. certify the finite base blocks modulo one auxiliary prime;
5. derive the exponential/Laguerre energy and compare it with the full
   beta-denominator and content ledger (6.6).

This keeps nonvanishing, finite-place arithmetic, and real smallness
separate, as they are in the Catalan paper.

## 9. Verification boundary

Run

    python tools/check-note2050-catalan-determinant-transfer.py

The checker verifies all parameter identities, every base-scale contact
cancellation, the constants \(505/4608\) and \(8609/2\), all \(144\)
mod-\(101\) pivots, and the derangement congruence (4.5)--(4.6).
It does not certify the paper's analytic interpolation and energy proof,
and does not prove nonvanishing or smallness for an \(e+\pi\) determinant.

## References

- OpenAI, [Catalan's constant is irrational](https://github.com/openai/math/tree/main/preprints/Catalans-constant-is-irrational-September-24-2026),
  September 24, 2026.
- OpenAI, [polynomial rows and mixed moments](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex).
- OpenAI, [odd-prime estimates](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex).
- OpenAI, [prime-scale nonvanishing](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/nonvanishing.tex).
- OpenAI, [real-place, energy, and certificate sources](https://github.com/openai/math/tree/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections).
