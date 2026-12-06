# Note 2128. The paired minor has an exact cardinal exchange equation

## 1. Exact one-feature variation

In the adjacent-channel factorization of Notes 2106 and 2115, a
Cauchy--Binet summand indexed by an (n)-element feature set (A) is

\[
 W(A)=\det U_{:,A}\det H_{A,:}.                              \tag{1.1}
\]

Order (A=(a_1,\ldots,a_n)), write (h(u)) for the row of the full row
matrix (H) at feature (u), and assume (H_A) is invertible.  Define
the cardinal response

\[
 \ell_{a_i}(u)=h(u)H_A^{-1}e_i.                              \tag{1.2}
\]

It satisfies

\[
 \ell_{a_i}(a_j)=\delta_{ij}.                                \tag{1.3}
\]

Replacing row (a_i) by (y\notin A), multilinearity gives the exact
identity

\[
 \boxed{
 {\det H_{A-a_i+y}\over\det H_A}=\ell_{a_i}(y)}              \tag{1.4}
\]

up to the harmless sign needed to sort the new feature set.

## 2. Coupled discrete Euler--Lagrange inequality

For the beta alternant, Note 2115 proved

\[
 \log\left|{\det U_{:,A-x+y}\over\det U_{:,A}}\right|
 =\phi(y)-\phi(x)+
 \sum_{z\in A\setminus\{x\}}
 \log {|y-z|\over|x-z|},                                    \tag{2.1}
\]

where

\[
 \phi(t)=\log\Gamma(t+b+1)-\log\Gamma(t+b+q+n+1).           \tag{2.2}
\]

Combining (1.4) and (2.1) gives the exact exchange action

\[
 \boxed{
 \Delta_{x\to y}=
 \phi(y)-\phi(x)
 +\sum_{z\in A\setminus\{x\}}
   \log {|y-z|\over|x-z|}
 +\log|\ell_x(y)|.}                                         \tag{2.3}
\]

An exchange-local maximizer is characterized by

\[
 \Delta_{x\to y}\le0
 \quad(x\in A,\ y\notin A).                                 \tag{2.4}
\]

This is the finite exact Euler--Lagrange system sought after Note 2127.
The last term is the signed row response.  Omitting it gives the beta-only
obstacle problem; identifying the resulting feature gap with a row phase
also omits it and explains the failed phase-locked construction.

## 3. Continuum target

If feature sets converge to a measure (\rho), the formal scaled limit of
(2.3) has potential

\[
 \mathcal V_\rho(u)
 =V_\beta(u)+\int\log|u-v|\,d\rho(v)+R_{\rm row}(u;\rho),     \tag{3.1}
\]

where (R_{\rm row}) is the limit of (n^{-1}\log|\ell_x(y)|) under a
microscopic exchange.  The equilibrium condition is constancy of
\(\mathcal V_\rho\) on a partially occupied region, together with the
usual obstacle inequalities on saturated and empty regions.

The new unknown is therefore precise: compute the cardinal-response rate

\[
 R_{\rm row}(u;\rho).                                        \tag{3.2}
\]

It depends on the exact signed (e+\pi) row kernel and is the dual object
from which a winning row phase, if one exists, must be reconstructed.

## 4. Computational consequence

For a fixed (A), all row-minor exchange ratios are obtained from one
inverse (H_A^{-1}).  Note 2115 recomputed candidate row determinants.
Using (1.4) reduces an exchange sweep to matrix-vector products after one
factorization.  This makes multi-start searches at scale two and the first
scale-three search feasible and, more importantly, records the empirical
cardinal response needed to conjecture (3.2).

Run: `python tools/check-note2128-cardinal-exchange.py`

