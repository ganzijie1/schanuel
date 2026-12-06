# Note 1952. Gap blocks have a sharp square-root barrier and a Legendre sign change

## 1. General checkerboard coordinates

In the endpoint ensemble, write

\[
 k_0=k,
 \qquad
 k_i=k+i+\sum_{h=1}^i x_h,
 \qquad x_h\geq0.
\]

After including the reversal sign in (E_m(r)), the sign of a
configuration is exactly

\[
 \boxed{(-1)^{mk+\sum_{h=1}^{m-1}(m-h)x_h}.}      \tag{1.1}
\]

Thus a gap is active precisely when increasing it moves an odd number
of tail particles.  When (m) is odd, translation of the whole packet
is active as well.  Formula (1.1) simultaneously explains the two-stage
pairings in Notes 1948 and 1949.

## 2. Sharp cost of a tail-block move

Increase one gap by (B\geq1), thereby moving the last (ell) particles
to the right by (B) sites.  Let (A) and (A') be the positive
amplitudes before and after the move.  With

\[
 Q_N={L+2\over(s+2)(L+1)},
\]

the endpoint ratios, node powers, and crossing Vandermonde factors give

\[
 \boxed{
 {A'\over A}\leq Q_N^{B\ell}R_{m,\ell}(B)^2,}
                                                               \tag{2.1}
\]

where

\[
 R_{m,\ell}(B)=
 \prod_{a=1}^{m-\ell}\prod_{b=1}^{\ell}
 {a+b-1+B\over a+b-1}.                            \tag{2.2}
\]

The proof is direct.  There are (B\ell) adjacent endpoint ratios,
each at most (Q_N); node powers can only decrease.  Internal
Vandermonde distances do not change.  Every crossing distance grows by
(B), and its ratio is largest when all original gaps equal one, which
gives (2.2).

For one step the double product telescopes:

\[
 R_{m,\ell}(1)=\binom m\ell,
 \qquad
 {A'\over A}\leq c_{m,\ell}:=inom m\ell^2Q_N^\ell. \tag{2.3}
\]

## 3. Why adjacent block pairing fails at the target order

At (m=4N) and (Q_N\sim1/(7N)), the largest value in (2.3) occurs at

\[
 \ell\sim {m\sqrt{Q_N}\over1+\sqrt{Q_N}}
 \sim {4\over\sqrt7}\sqrt N,                     \tag{3.1}
\]

with

\[
 \log c_{m,\ell}^{\max}
 =2m\log(1+\sqrt{Q_N})+O(\log m)
 \sim {8\over\sqrt7}\sqrt N.                    \tag{3.2}
\]

Hence the failure is not confined to the last gap (m^2Q_N).  A
middle-sized active tail block has exponentially increasing amplitude.
No iteration based on absolute comparison of adjacent gap values can
reach (m=4N).

## 4. Summing one complete last-gap block still changes sign

Fix (0\leq k_1<\cdots<k_{m-1}<K), put the last node at (K+f), and
write

\[
 B=M-K,
 \quad d_i=K-k_i,
 \quad C=A-K,
 \quad D=2L-K.
\]

After removing the fixed-prefix factor, the complete last-gap sum is

\[
 (-1)^K\rho_K[Q(\theta)H(z)]_{z=1},              \tag{4.1}
\]

where

\[
 Q(x)=(B-x)^r\prod_{i<m}(d_i+x)^2,
\]

\[
 H(z)=\sum_{f=0}^{B}
 {(-D)_f\over(1-C)_f(1-D)_f}z^f.                 \tag{4.2}
\]

Thus even a full last-gap block is a polynomial in the Euler operator
applied to a truncated hypergeometric function; it has no hidden
positive kernel.

For the consecutive terminal prefix (k_i=0,\ldots,m-2), its normalized
form is

\[
 {\cal B}_{m,r}=
 \sum_{f=0}^{L-m}(-1)^f
 {\rho_{m-1+f}\over\rho_{m-1}}
 \left({(m)_f\over f!}\right)^2
 \left({L-m-f\over L-m}\right)^r.                \tag{4.3}
\]

At the actual parameters

\[
 N=6,\qquad m=24,
\]

exact rational arithmetic gives

\[
 -{13\over1000}<{cal B}_{24,0}<-{12\over1000}.  \tag{4.4}
\]

It remains negative for (r=0,\ldots,7) and becomes positive at
(r=8).  In contrast, the complete (m=24,r=0) target determinant is
positive by the full (N=6) certificate of Note 1945.  Different
prefix blocks must therefore cancel one another; conditional last-gap
positivity is false.

## 5. The sign change is already present in the geometric model

If the endpoint ratio is replaced by a constant (t) and the last gap
is made infinite, then

\[
 \sum_{f\geq0}(-t)^f\left({(m)_f\over f!}\right)^2
 ={}_2F_1(m,m;1;-t)
 =(1+t)^{-m}
 P_{m-1}\left({1-t\over1+t}\right).              \tag{5.1}
\]

The Legendre factor crosses zero.  This explains (4.4): the single-gap
block is not supposed to be positive, even in the exactly solvable
reference model.  Positivity appears only after summing all particles
and all gaps, when the Meixner--Selberg identity gives

\[
 (1+t)^{-m^2}>0.                                  \tag{5.2}
\]

The next legitimate high-order target is therefore a full-packet, or at
least genuinely multi-gap, Pearson/Meixner transformation.  Adjacent
gap pairing, large endpoint jumps, ordinary Rouche comparison, and
single-last-gap summation are all quantitatively insufficient.

Run

    python tools/check-note1952-gap-block-barrier.py
