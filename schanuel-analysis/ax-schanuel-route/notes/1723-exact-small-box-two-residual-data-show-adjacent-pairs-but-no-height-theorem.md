# Note 1723. Exact small-box two-residual data show adjacent pairs, but no height theorem

## 1. The audited packet

This note tests the two-residual target of Notes 1720--1721 on the actual
`S=2` balanced full box.  The specialization is

\[
 \alpha={2\over7},\qquad b=3,\qquad
 \beta_{ij}=i+\alpha j,qquad 0\le i,j<r.                  \tag{1.1}
\]

The old rows are `(n,t)` with `n=0,1` and `0<=t<T`; the appended first
Ferrers row is

\[
 v_{ij}=\beta_{ij}^{T},                                    \tag{1.2}
\]

namely `(n,t)=(0,T)`.  For every `(2T+1)`-column set `J`, the experiment
computes the genuine augmented Pluecker residual

\[
 g_J={\det(A;v)_J\over\Delta_{2T}(A)}.                    \tag{1.3}
\]

No floating-point interpolation is used.  The determinant is evaluated by
the exact lower-row Laplace formula

\[
 \det(A;v)_J=
 \sum_{\substack{L\subset J\\|L|=T}}
 \epsilon(L,J)\,
 \Delta(\beta_L)\Delta(\beta_{J\setminus L})
 \prod_{(i,j)\in L}b^i\Theta^j.                            \tag{1.4}
\]

The divisor exponent is the Smith value from Note 1716,

\[
 \nu_\Theta\Delta_{2T}(A)
 =\sum_{\ell=1}^T\left\lfloor{\ell-1\over r}\right\rfloor. \tag{1.5}
\]

In all four exhaustive cases in the main table below `T<=r`, so (1.5) is zero.  Thus the code really
does perform the normalization, but the present table does **not** test the
positive-torsion range `T>r`.

## 2. Search protocol

A chart is called layer separated when, after sorting its `2T+1` column
levels, the `T`-th level is strictly below the `(T+1)`-st.  Then the lowest
Laplace term in (1.4) is unique.  Two charts are adjacent if they exchange
one column.

For each packet the checker:

1. enumerates every nonzero normalized augmented residual;
2. constructs the gcd-decreasing original-chart subcover of Note 1721;
3. applies the finite small-grid constant-combination compression literally;
4. searches lexicographically for the first coprime pair which is both
   layer separated and adjacent;
5. computes exact extended-Euclid coefficients over `Q[Theta]`.

The search is deterministic but not height optimizing.  In particular, the
first admissible adjacent pair need not be the best pair.

## 3. Exact finite data

`input bits` is the maximum numerator/denominator bit length among the two
residual coefficients.  `Bezout bits` is the analogous maximum for one
reduced extended-Euclid pair.

| `(r,T)` | nonzero charts | separated | gcd subcover | adjacent separated pair | degree | input bits | Bezout bits |
|---:|---:|---:|---:|:---:|---:|---:|---:|
| `(3,1)` | 84 | 54 | 1 | yes | 1 | 5 | 5 |
| `(3,2)` | 126 | 72 | 2 | yes | 2 | 15 | 21 |
| `(3,3)` | 36 | 15 | 2 | yes | 5 | 30 | 84 |
| `(4,3)` | 11440 | 5784 | 2 | yes | 3 | 33 | 60 |

Thus every completed packet has a particularly economical support pattern:
two original charts, each with a unique lowest layer, differing in only one
column, already have unit gcd.  No nontrivial many-chart linear combination
was needed in these cases; the Note 1721 grid compression reduced to one or
two original members.

The height data do not display a proved additive law.  The `(3,3)` packet
already has a Bezout coefficient of 84 bits from 30-bit residuals.  This is
compatible both with a small `B+poly(r)` bound and with the beginning of a
generic degree-times-height loss; four points cannot distinguish them.

For completeness, the literal gcd-chain plus Note 1721 grid compression
gave `(degree,input bits,Bezout bits)` equal to

\[
 (0,3,3),\quad(2,16,23),\quad(4,27,69),\quad(3,33,56),      \tag{3.1}
\]

in table order.  In every case the grid coefficient vector simply selected
the second original residual (`(0,1)` after fixing the first), so the small
data exhibit no extra gain from a nontrivial constant mixture.

### Targeted positive-torsion packet

To enter the first range not covered by the table, a separate targeted scan
uses `(r,T)=(4,5)`.  In the column order `(j,i)`, fix

\[
 J=(0,1,2,3,4,8,9,12,13,14,15).                            \tag{3.2}
\]

Its lowest five columns are the globally lowest five box columns and its
remaining six columns are the highest available six, so it is the prescribed
high--low layer-separated chart.  Here

\[
 \kappa=\nu_\Theta\Delta_{10}(A)=1,                        \tag{3.3}
\]

and, after exact division by `Theta`, its normalized residual has degree 13.
There are exactly 27 one-column exchanges which preserve layer separation.
All 27 neighboring residuals are coprime to the fixed residual.

The best neighbor **among these 27**, measured by reduced extended-Euclid
coefficient height, exchanges column `4=(0,1)` for column `5=(1,1)`.  Its
exact ledger is

\[
 \boxed{
 h_{\rm input}=82\ {\rm bits},\qquad
 h_{\rm Bezout}=506\ {\rm bits},\qquad
 h_{\rm resultant}=1556\ {\rm bits}.}                    \tag{3.4}
\]

This is targeted rather than exhaustive: the other `11`-column charts and
constant combinations were not searched.  It is nevertheless strong finite
counterevidence to the rule that one Theta-optimal high--low chart plus an
arbitrary layer-separated adjacent partner automatically has additive
Euclidean height.  It does not exclude a globally optimized pair or
combination, and a single packet cannot disprove an asymptotic
`B+poly(r)` estimate with unspecified polynomial.

## 4. Why adjacency has not produced a subresultant theorem

Adjacent augmented charts share `2T` columns.  Pluecker incidence relates
their determinants to old minors and to other adjacent charts, but the
identity is bilinear.  It does not state that a principal subresultant of the
two univariate residuals is a unit of controlled height.  After specializing
the shared old minor at one of its nonzero roots, the transition can become
singular, exactly as in the fixed-star counterexample of Note 1721.

For a reversible Euclidean recurrence one would need, at every step, a
controlled divisor whose non-`Theta` factors cancel before coefficient
growth.  Formula (1.4) gives a unique *lowest* `Theta` term for a separated
chart, but says nothing about the resultants at nonzero roots.  The finite
scan found coprime adjacent pairs; it did not find an identity forcing their
subresultant sequence to divide neighboring Pluecker coordinates with small
quotients.

There is already a concrete warning inside the real packet: for the first
adjacent separated pair at `(r,T)=(3,3)`, the residual height is 30 bits but
the exact resultant has 188 bits, while the reduced Bezout coefficients have
84 bits.  Thus adjacency plus uniqueness of the lowest layer does not make
the resultant arithmetically small even in the smallest nontrivial example.
This does not rule out a better-selected adjacent pair; it rules out treating
smallness as an automatic consequence of adjacency.

Accordingly there is no proof here that adjacency, layer separation, or
their combination prevents the sharp generic loss of Note 1721.

## 5. Scope and selection limitations

The evidence has four explicit limitations:

* it uses the single rational specialization `(alpha,b)=(2/7,3)`;
* the four exhaustive packets have `T<=r` and zero old `Theta`-content; the
  positive-content `(4,5)` packet is only a targeted 27-neighbor scan;
* the displayed pair is the first lexicographic success, not a minimizer;
* the attempted full scans of `(4,4)` and `(4,5)` were stopped rather than
  converted into an unbounded search; only the prescribed `(4,5)` high--low
  chart and its separated neighbors were retained.

In particular, the table cannot be extrapolated to the economic asymptotic
window `T` of order `r^2`, and accidental coprimality at the chosen
specialization is possible.

The next useful computation would avoid exhaustive Pluecker enumeration:
construct a prescribed high--low adjacent pair symbolically for general
`r,T`, then factor its resultant using the shared-column incidence.  Until
such a factorization is proved, the two-residual additive-height theorem
remains open.

No asymptotic theorem or Schanuel consequence is claimed.

## 6. Exact checker

`tools/check-balanced-two-residual-experiment.py` reproduces the full table
from (1.4), verifies the global gcd, performs the Note 1721 compression, and
checks the adjacent separated Bezout identities exactly.  Its targeted
positive-torsion routine separately reconstructs (3.2), enumerates the 27
allowed swaps, and verifies every number in (3.3)--(3.4).
