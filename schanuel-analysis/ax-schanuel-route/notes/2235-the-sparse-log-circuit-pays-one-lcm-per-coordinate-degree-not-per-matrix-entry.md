# Note 2235. The sparse logarithm circuit pays one lcm per coordinate degree, not per matrix entry

## 1. Integralize the width-two program pathwise

Let

\[
 q_N=\operatorname {lcm}(1,2,\ldots,N),
 \qquad
 \Lambda_N(D,V)=\sum_{j=1}^N\frac{(-1)^{j+1}}jD^jV^{N-j}. \tag{1.1}
\]

In the branching program of Note 2233, every source--sink path uses
exactly one coefficient edge: either the transition edge labelled
\((-1)^{j+1}V/j\), or the final edge labelled
\((-1)^{N+1}/N\). Replace these labels by

\[
 \frac{q_N(-1)^{j+1}}jV,qquad
 \frac{q_N(-1)^{N+1}}N.                            \tag{1.2}
\]

All edge coefficients are integers, and every path has been multiplied
by exactly \(q_N\). Hence the bordered determinant is exactly

\[
 -q_N\Lambda_N(D,V),                               \tag{1.3}
\]

not \(-q_N^{O(N)}\Lambda_N\). The identity and incidence entries of the
bordered matrix add no denominators.

## 2. Cost for a degree-d relation

For independent orders \(N_i\), put \(q_i=q_{N_i}\). The relation
coordinate \(\mathcal R_{\mathbf N}\) is a polynomial of degree at most
\(d\) in each normalized logarithm input. Therefore

\[
 Q_{\mathbf N}:=\left(\prod_iq_i^d\right)
 \mathcal R_{\mathbf N}                            \tag{2.1}
\]

has no denominator coming from the coefficients \(1/j\). A fixed
algebraic integer clears the coefficients of \(P\), independently of all
\(N_i\) and of the outer interpolation parameter \(H\).

The same pathwise rule can be imposed after the sum/product compositions
of the branching programs: put a coefficient of \(P\) on one declared
edge of each parallel branch. Thus the determinantal representation of
\(Q_{\mathbf N}\) can be taken over the algebraic integers once the
Pluecker inputs themselves are integralized.

Using \(\log q_N\le N\log4\), the new finite-place cost is bounded by

\[
 d\sum_i\log q_i
 \le d\log4\sum_iN_i.                              \tag{2.2}
\]

It is linear in the truncation orders, the same scale as the analytic
gain in (3.5) of Note 2232. There is no additional factor equal to the
dimension of the ABP determinant.

## 3. Exact constant comparison left by the logarithm kernel

At one adapted embedding, write

\[
 c_i=-\log(1-x_i)>0,qquad x_i=a_i^{-|A|}.
\]

Choosing \(N_i\) proportionally so that \(c_iN_i\) have a common size
gives relation error exponent approximately

\[
 \min_i c_iN_i,                                    \tag{3.1}
\]

against the lcm cost (2.2). This comparison need not be positive by
itself; for \(x_i\) close to zero, \(c_i\) is small. The purpose of the
reference labelled-collision term is to pay the remaining fixed deficit.

The ledger to prove after gluing is consequently

\[
 G_{\rm label}+G_{\rm relation}
 >C_{\rm center}+d\sum_i\frac{\log q_i}{H_{\rm packet}}
  +C_{\rm circuit}+C_{\rm completion}.             \tag{3.2}
\]

All circuit terms are now explicit and linear. The unknown term is the
integral completion/gluing cost, not a hidden full-Veronese denominator.

## 4. Verification

Run `python tools/check-note2235-pathwise-lcm.py`.
