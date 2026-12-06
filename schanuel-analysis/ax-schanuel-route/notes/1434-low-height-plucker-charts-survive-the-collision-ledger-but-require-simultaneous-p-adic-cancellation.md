# Low-height Plücker charts survive the collision ledger but require simultaneous p-adic cancellation

## 1. The true-log reservoir

Specialize first to the best arithmetic base point `a=0`, `b=1`.  For

\[
 S_D=\{(i,j):i+j\leq D\},\qquad N={D+2\choose2},
\]

let

\[
 A_{s,(i,j)}=[t^s]\,\ell(t)^i(1+t)^j,qquad
 \ell(t)=\log(1+t),                                  \tag{1.1}
\]

with reservoir rows \(0\leq s\leq K\).  The experiments below use
\(K=D(D+1)\), the largest mixed-radix row of Note 1425.  This is a
constant-times-\(D^2\) reservoir.

The specialization is deliberately favourable.  A nonzero low-denominator
minor here would be a candidate chart for the true endpoint.  Failure here
would be a serious obstruction; success does not by itself control the
additional height of general rational centres.

## 2. Every nonzero chart contains the first `D+1` rows

The columns with \(i=0\) are the \(D+1\) polynomials
\((1+t)^j\), \(0\leq j\leq D\).  They vanish in every row \(s>D\).
Consequently a full-rank \(N\)-row minor must contain all rows

\[
                              0,1,\ldots,D.             \tag{2.1}
\]

After ordering these columns first, the corresponding low block is the
binomial matrix, of determinant one, and the lower-left block is zero.
Thus every nonzero Plücker coordinate factors exactly as

\[
 \det A_R=\det C_H,                                    \tag{2.2}
\]

where

\[
 C_{s,(i,j)}=[t^s]\ell(t)^i(1+t)^j,quad
 s=D+1,\ldots,K,quad i\geq1,                          \tag{2.3}
\]

and \(H\) selects

\[
                         n=N-(D+1)={D(D+1)\over2}       \tag{2.4}
\]

of the \(K-D\) high rows.  This reduces both exact search and the lattice
question substantially.

## 3. Exact denominator criterion for one chart

For each high row \(s\), let \(q_s\) be the least common denominator of
that row of \(C\), and put

\[
                         B_s=q_s C_s\in\mathbf Z^n.     \tag{3.1}
\]

For a row set \(H\), define

\[
 Q_H=\prod_{s\in H}q_s,qquad b_H=\det B_H.            \tag{3.2}
\]

Then the reduced denominator is exactly

\[
 \boxed{
 \operatorname {den}(\det C_H)
 ={Q_H\over\gcd(Q_H,b_H)}.}                            \tag{3.3}
\]

Equivalently, a chart of logarithmic denominator at most \(L_D\) exists if
and only if some nonzero \(b_H\) satisfies

\[
 \sum_p\max\{0,v_p(Q_H)-v_p(b_H)\}\log p\leq L_D.     \tag{3.4}
\]

For the target in Note 1425 one asks for \(L_D=O(D^3\log D)\).  Condition
(3.4) is the exact simultaneous-prime problem.  It is stronger than full
rank modulo most primes: the *same* row set must provide nearly all required
valuations at every prime occurring in its row weights.

## 4. What the Fitting ideal and Smith form say

The maximal-minor Fitting ideal of the row-cleared matrix is

\[
 \operatorname {Fitt}_0(\operatorname {coker}B^T)
       =(b_H:H)=(g)\subset\mathbf Z,                   \tag{4.1}
\]

where \(g\) is the product of the nonzero Smith invariants.  Hence there
are integers \(c_H\) with the exact Bezout identity

\[
                  \sum_Hc_Hb_H=g,qquad
                  \sum_Hc_HQ_H\det C_H=g.             \tag{4.2}
\]

The matrix has full column rank modulo a prime \(p\) exactly when
\(p\nmid g\).  Thus Smith form decides whether the row lattice is primitive
after localization, and (4.2) gives an atlas-level certificate.

It does **not** decide (3.4).  Fitting records

\[
                         v_p(g)=\min_H v_p(b_H),         \tag{4.3}
\]

whereas a low-denominator chart needs one `H` with *large* \(v_p(b_H)\)
for all primes heavily represented in its own \(Q_H\).  Minima at different
primes may be attained by different charts.  A Bezout combination of charts
also is not a raw coefficient minor.

One could use Smith row operations to manufacture a lattice basis, but
general row combinations mix Taylor orders and destroy the transparent
terminal-row collision filtration.  Only filtration-triangular operations
with distinct pivot orders preserve that argument, and their coefficient
heights must then be entered into the arithmetic ledger.

## 5. Exact small-degree experiment

For \(K=D(D+1)\), all high-row subsets were enumerated through \(D=4\).
The `max |minor|` column is included because the largest coordinate and the
smallest reduced denominator need not be the same chart.

| `D` | nonzero charts | rows of least denominator | `log q_min` | `D^3 log(D+1)` | max `|minor|` | Smith invariants of `B` |
|---:|---:|---|---:|---:|---|---|
| 1 | 1 | `0..2` | 0.693 | 0.693 | `1/2` | `1` |
| 2 | 4 | `0..5` | 7.678 | 8.789 | `11/12960` | `1,1,1` |
| 3 | 84 | `0..8,10` | 32.511 | 37.430 | `13789/190115735040000000` | `1,1,1,1,1,6` |
| 4 | 8008 | `0..14` | 100.124 | 103.004 | `5161313363535666563 / 1469362333070362963869959017783673172787200000000000000000` | `1,1,1,1,1,1,2,6,18,72` |

The exact least denominators are

\[
\begin{array}{c|c}
D&q_{\min}\\ \hline
1&2\\
2&2160\\
3&131681894400000\\
4&30421706144937905757697081344000000000000000.
\end{array}                                             \tag{5.1}
\]

At \(D=5\), a one-row exchange from the consecutive chart gives the
nonzero unit-numerator candidate

\[
 H_{\rm full}=\{0,1,\ldots,19,21\},                    \tag{5.2}
\]

with

\[
 \log q=234.99745,qquad D^3\log(D+1)=223.96993.        \tag{5.3}
\]

The \(D=5\) reservoir was not exhaustively searched, so (5.2) is a
candidate, not an optimum.

The modular ranks of the row-cleared high block at primes `2,3,5,7` are

\[
\begin{array}{c|c|c}
D&n&(\operatorname {rank}_2,\operatorname {rank}_3,
       \operatorname {rank}_5,\operatorname {rank}_7)\\ \hline
1&1&(1,1,1,1)\\
2&3&(3,3,3,3)\\
3&6&(5,5,6,6)\\
4&10&(6,7,10,10).
\end{array}                                             \tag{5.4}
\]

Thus the Fitting obstruction is small-prime and mild: `g=1,1,6,15552`
for `D=1,2,3,4`.  Nevertheless every individual raw minor has a large
weighted denominator.  This is a concrete demonstration that Smith
saturation and low-height Plücker coordinates are different questions.

The original mixed-radix rows are not favoured at the true endpoint.  Their
reduced denominators for \(D=2,3,4\) are respectively

\[
 12960,quad
 3650222112768000000,quad
 495736279713347828566113028941860044800000000000000000000.
                                                               \tag{5.5}
\]

They are strictly worse than the best reservoir charts in (5.1).

## 6. Why the small data are not yet an asymptotic theorem

The consecutive chart has a closed formula.  In the coordinate
\(x=\log(1+t)\), its columns are the confluent exponential system
\(x^ie^{jx}\).  The triangular change from `x`-Taylor coefficients to the
first `N` `t`-coefficients has diagonal one, so

\[
 \Delta_{\rm con}=
 {\displaystyle
   \prod_{j=0}^{D}\prod_{i=0}^{m_j-1}i!\,
   \prod_{0\leq j<k\leq D}(k-j)^{m_jm_k}
  \over
   \displaystyle\prod_{r=0}^{N-1}r!},
 \qquad m_j=D-j+1.                                    \tag{6.1}
\]

This family is not an asymptotic solution.  For primes
\(N/2<p<N\), the numerator of (6.1) has no factor `p` once `p>D`, while
the denominator contributes \(N-p\).  Prime distribution therefore leaves

\[
                       \log\operatorname {den}(\Delta_{\rm con})
                       =\Omega(N^2)=\Omega(D^4),        \tag{6.2}
\]

already larger than \(D^3\log D\).  The near agreement in the table is a
small-degree phenomenon.  A bounded perturbation of the consecutive chart
is consequently not persuasive evidence for the target scale.

On the other hand, (6.2) is not a no-go for the whole reservoir.  General
sparse high rows can put primes of size up to \(K=\Theta(D^2)\) into the
generalized-Wronskian numerator and may cancel the factorial primes.  The
Smith data do not forbid this.  What is missing is precisely a construction
and proof of (3.4), or a universal valuation inequality showing it cannot
hold.

## 7. Collision structure is retained by every raw chart

Changing the selected raw coefficient rows does not lose the terminal-row
argument of Notes 1427 and 1431.  Write

\[
 R_T(t)=t^Th(t),qquad h(0)\ne0.
\]

A row `s` assigned terminal type `a` becomes

\[
                  [t^{s-Ta}]\,h(t)^af_a(t).             \tag{7.1}
\]

Within fixed `a`, two equal residual indices give identical row vectors.
Thus a nonzero wedge of \(n_a\) such rows still forces distinct residual
Taylor indices and pays at least \({n_a\choose2}\).  The relaxed
tail/collision minimum remains

\[
                   C_{D+2}\!\left({D+2\choose2}\right)
                   =\Theta(D^{7/2}).                    \tag{7.2}
\]

Actual row caps can only remove assignments.  Therefore a raw
low-denominator Plücker chart, if (3.4) can be constructed, is compatible
with the desired terminal-row collision structure.

## 8. Verdict

There is presently neither a low-height atlas theorem nor a no-go theorem.
The exact boundary is now sharp:

1. raw reservoir charts automatically retain the \(D^{7/2}\) collision
   ledger;
2. the first exhaustive cases contain surprisingly low, often
   unit-numerator coordinates near the desired numerical scale;
3. the obvious consecutive family is nevertheless \(\Omega(D^4)\);
4. Fitting/Smith saturation is too weak, because the target is the
   simultaneous valuation condition (3.4) for one chart.

There is a separate analytic obstruction.  Note 1435 proves that every
set of `N` distinct nonnegative coefficient rows has total extraction
order at least `binom(N,2)=Theta(D^4)`, whereas the relaxed terminal-row
collision is only `Theta(D^(7/2))`.  Thus even a positive solution of the
low-denominator chart problem would not by itself make the one-radius
Cauchy estimate close; it must be paired with a multiscale or normalized
extraction theorem that avoids paying the full row sum.

The next useful step is a prime-by-prime construction of the high row set
`H`, probably through generalized Schur/confluent-Vandermonde formulas, not
another rank computation.

`tools/check-low-height-plucker-atlas.py` constructs the rational coefficient
matrices without floating point, exhausts `D<=4`, verifies the Smith and
modular-rank data, checks the mixed-radix endpoint minors, and verifies the
`D=5` candidate exactly.
