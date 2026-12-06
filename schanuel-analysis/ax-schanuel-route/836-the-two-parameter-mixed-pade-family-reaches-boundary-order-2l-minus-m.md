# The two-parameter mixed Padé family reaches boundary order `2L-m`

## Status

- **THEOREM:** for every `L >= 3` and `0 <= m <= L-2`, there are two
  rational degree-`L` channels with Airy-defect order at least `m`, boundary
  order at least `2L-m`, and Airy input determinant exactly `-1`.
- **THEOREM:** the terminal equations are controlled by an explicit
  Pascal--Ferrers minor. Its determinant is nonzero and has a closed product
  formula.
- **THEOREM:** for `m=L-2` this determinant is `1`; hence the two channels are
  integral in divided-power coordinates, have defect order `L-2`, boundary
  order `L+2`, and are primitive at every finite place.
- **TARGET:** for a proportional gap `h=L-m-2`, prove that the structured
  right-hand sides cancel the apparently quadratic Pascal determinant cost.
  The crude Cramer bound is too large for the final product formula.

## 1. Independent degree and defect parameters

Write

\[
 P=\sum_{k=0}^{L}a_k\frac{x^k}{k!},\qquad
 Q=\sum_{k=0}^{L}q_k\frac{x^k}{k!}.
\]

Impose the marked-Airy recurrence only for

\[
 a_{r+3}=r a_r-a_{r+1}-2a_{r+2},
 \qquad 0\le r<m.                                \tag{1.1}
\]

Then `ord_0 B(P) >= m`. The coefficients `a_0,a_1,a_2` and the terminal
coefficients

\[
 a_{m+3},\ldots,a_L                               \tag{1.2}
\]

remain free. Put

\[
 b_r=\sum_{k=0}^{\min(r,L)}(-1)^{r-k}\binom rk a_k.
                                                               \tag{1.3}
\]

The first `L+1` boundary equations uniquely set `q_r=b_r` for `0<=r<=L`.
Further boundary vanishing is equivalent to `b_r=0` for `r>L`.

Set

\[
 h=L-m-2\ge0.                                     \tag{1.4}
\]

For either prescribed pair `(a_1,a_2)`, solve the `h+1` equations

\[
 b_r=0,
 \qquad L+1\le r\le L+h+1=2L-m-1,                \tag{1.5}
\]

for the `h+1` unknowns

\[
 a_0,a_{m+3},\ldots,a_L.                          \tag{1.6}
\]

The constant initial channel does not propagate through (1.1): the solution
beginning with `(a_0,a_1,a_2)=(1,0,0)` is exactly constant. Consequently the
coefficient matrix of (1.5) is the signed Pascal minor

\[
 A_{r,k}=(-1)^{r-k}\binom rk,
 \quad r=L+1,\ldots,L+h+1,
 \quad k\in\{0,L-h+1,\ldots,L\}.                  \tag{1.7}
\]

## 2. Exact nonvanishing of the Pascal--Ferrers minor

Remove the row and column signs. In the unsigned matrix, subtract each row
from the next row, working from bottom to top. The first column becomes
`(1,0,...,0)^T`; Pascal's identity changes every remaining entry to
`binom(r-1,k-1)`.

Expansion along the first column leaves the consecutive minor with rows
`L+1,...,L+h` and columns `L-h,...,L-1`. Factoring

\[
 \binom r{L-h+j}
 =\binom r{L-h}
   \frac{\binom{r-L+h}{j}}{\binom{L-h+j}{j}}      \tag{2.1}
\]

reduces the remaining determinant to a consecutive binomial determinant,
which is `1` after row differences. Hence

\[
 \boxed{
 |\det A|=\Delta_{L,h}
 =\frac{\displaystyle\prod_{i=1}^{h}\binom{L+i}{L-h}}
        {\displaystyle\prod_{j=0}^{h-1}\binom{L-h+j}{j}}}>0.  \tag{2.2}
\]

The empty product for `h=0` is `1`. Thus (1.5) has a unique rational
solution for every prescribed `(a_1,a_2)`.

## 3. The two primitive rational channels

Take the two prescribed initial pairs

\[
 (a_1,a_2)=(1,0),\qquad (0,1).                    \tag{3.1}
\]

Equation (1.5) gives

\[
 \operatorname{ord}_0(P-e^xQ)\ge L+h+2=2L-m,     \tag{3.2}
\]

while (1.1) gives `ord_0 B(P)>=m`. The terminal correction and the solved
constant coefficient do not change `P'(0),P''(0)`. Therefore the two Airy
input columns at the base point remain

\[
 \binom{-1}{-1},\qquad\binom{-1}{0},
\]

with determinant `-1` over the rational coefficient field.

When `h=0`, equation (1.5) solves only for `a_0`, with coefficient `+1` or
`-1`. All coefficients are then integral and the determinant `-1` is
genuinely primitive over every `Z_p`. For `h>0`, clearing denominators costs
a divisor of `Delta_(L,h)` by Cramer's rule. This is a bound, not yet the true
content: exact computations show large systematic cancellation for the two
Airy right-hand sides, and that cancellation is now the quantitative gate.

## 4. Consequence for the global strategy

The local compatibility problem has become a clean optimization:

\[
 \text{boundary order }s=2L-m,\qquad
 \text{defect depth }m,\qquad
 \text{terminal gap }h=L-m-2.                    \tag{4.1}
\]

Taking `m` close to `L` gives an integral primitive family but only a bounded
improvement over Taylor order. Taking `h` proportional to `L` restores a
Padé-sized boundary surplus, but the naive height estimate for (2.2) is
`O(hL)`. A strict adelic inequality therefore depends on an explicit
low-height formula, or an equivalent determinant-level cancellation, for the
two structured solutions of (1.5).

