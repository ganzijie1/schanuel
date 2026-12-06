# Note 1945. The global PF route fails, but the required Toeplitz window is exact

## 1. The target is a finite window, not a PF sequence

Retain the notation of Notes 1942--1944:

\[
 L=59N,\qquad s=7N,\qquad p=6N,\qquad q=4N,
\]

\[
 \mu_d=\sum_{n=0}^{L-1}(-1)^{L-1-n}
 {\Gamma(n+s+2)\over n+L+1}n^d,
 \qquad H_N=(\mu_{a+b})_{0\leq a<p,\ 0\leq b<q}.
\]

For (k\geq0), put

\[
 E_k(t)=(-1)^{\binom{k}{2}}
 \det(\mu_{t+i+j})_{0\leq i,j<k},\qquad E_0(t)=1.       \tag{1.1}
\]

The rectangular initial-minor criterion, with the columns of (H_N)
reversed, gives the exact equivalence

\[
 \boxed{H_NJ_{4N}\text{ is STP}}
 \quad\Longleftrightarrow\quad
 \boxed{E_k(t)>0\quad
 1\leq k\leq4N,\quad0\leq t\leq10N-2k.}             \tag{1.2}
\]

Indeed, the top initial minors give (0\leq t\leq q-k), while the
left initial minors give (q-k\leq t\leq p+q-2k).  Their union is
exactly the interval in (1.2).  The number of distinct inequalities is

\[
 \sum_{k=1}^{4N}(10N-2k+1)=24N^2,                    \tag{1.3}
\]

and they use only \(\mu_0,\ldots,\mu_{10N-2}\).

This corrects the overly broad formulation suggested by Note 1943.  A
global one-sided Toeplitz PF theorem is sufficient but is not necessary.

## 2. Global PF already fails at order three

For a one-sided Toeplitz matrix built from \((\mu_d)_{d\geq0}\), the
minor

\[
 \det\begin{pmatrix}
 \mu_5&\mu_4&0\\
 \mu_6&\mu_5&\mu_0\\
 \mu_8&\mu_7&\mu_2
 \end{pmatrix}                                      \tag{2.1}
\]

is negative at each of the exact scales (N=1,2,3,4,5).  Hence the
moment sequence is not even globally \(PF_3\), and no Schoenberg
sector criterion or global reciprocal-entire-function argument can
prove the desired theorem.

There is no contradiction with (1.2): (2.1) is not one of the initial
minors of the required (6N\times4N) window.  The failure is therefore
useful information: the proof must retain the finite Ferrers geometry
instead of enlarging it to the full Toeplitz matrix.

## 3. Dodgson condensation turns the wall into iterated Turan inequalities

Desnanot--Jacobi condensation, with the reversal sign in (1.1), gives

\[
 E_{k+1}(t)E_{k-1}(t+2)
 =E_k(t+1)^2-E_k(t)E_k(t+2).                         \tag{3.1}
\]

Consequently the whole wall can be generated from (E_1(t)=\mu_t) if
one proves, on the precise triangular range needed at the next level,

\[
 E_k(t+1)^2>E_k(t)E_k(t+2).                         \tag{3.2}
\]

Thus the remaining determinant theorem is equivalently a finite tower
of strict log-concavity statements.  This identity is an exact
induction interface, not yet a proof: the usual positive qd/Toda
machinery is unavailable because the associated off-diagonal qd
variables have the opposite sign.

## 4. Exact evidence and its boundary

The complete rectangular Fekete certificate has now been evaluated
exactly for

\[
 N=1,2,3,4,5,6,                                    \tag{4.1}
\]

and every target initial minor is positive.  The maximal-order target
determinant is additionally positive at (N=7,8,10).  These are finite
certificates only, but they show that the finite window survives well
beyond the first scales even though global (PF_3) has already failed.

## 5. Two viable all-scale interfaces

Write the reverse endpoint coefficients as

\[
 \rho_k={\Gamma(66N+1-k)\over\Gamma(66N+1)}
 {118N\over118N-k},\qquad
 {\rho_{k+1}\over\rho_k}
 ={118N-k\over(66N-k)(118N-k-1)}.                  \tag{5.1}
\]

There are now two concrete approaches which respect the sharp window.

First, the Cauchy--Binet expansion is an alternating beta-two ensemble.
For the geometric reference weight \(\rho_k=t^k\), its signed partition
function is exactly

\[
 {Z_m(-t)\over Z_{m,\mathrm{endpoint}}}=(1+t)^{-m^2}>0. \tag{5.2}
\]

The actual adjacent ratio in (5.1) varies slowly across the required
range.  A comparison theorem between (5.1) and the two constant-ratio
Meixner ensembles would prove (1.2) without taking absolute values of
all alternating sectors.

Second, if \({\cal L}_0\) denotes the same finite alternating functional
with the Cauchy denominator removed and \({\cal L}\) the actual one,
then in the endpoint coordinate (k=L-1-n)

\[
 (2L-k){\cal L}={\cal L}_0.                         \tag{5.3}
\]

This is a Geronimus transformation at the external point (2L).
It may transfer a suitably proved finite quasi-definite wall for
\({\cal L}_0\) to the actual wall through a second-kind polynomial at
that point.  Note 1933 does not itself supply that premise: its Gamma
integral controls factorial-shift moments, and the Stirling change to
ordinary power moments is not a Hankel congruence.

The next proof target is therefore either the signed Meixner comparison
behind (5.2), or the external-point Geronimus sign theorem behind
(5.3), always restricted to the triangle (1.2).

Run

    python tools/check-note1945-sharp-toeplitz-window.py

Use `--max-scale 6` to reproduce the slower extended exact certificate.
