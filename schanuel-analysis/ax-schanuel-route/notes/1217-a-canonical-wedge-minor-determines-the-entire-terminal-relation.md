# A canonical wedge minor determines the entire terminal relation

The explicit high-tail wedge of Note 1215 contains a small canonical square
minor which already determines the whole terminal recurrence.  Thus the
remaining Popov bridge can be replaced by one concrete structured
determinant.

## 1. Rows and columns

Write

\[
 D=2s+1,\qquad K=s(s+1),\qquad w=2s-2,
 \qquad R=2s-4.                                      \tag{1}
\]

Index the old terminal sources by their distance from `K`:

\[
 (j,a),\qquad 1\le j\le s-2,\quad0\le a<w,          \tag{2}
\]

so `(j,a)` denotes source `u=K-j` and spine type `a`.  Use wedge rows

\[
 (r,t),\qquad0\le t\le r\le R.                      \tag{3}
\]

Substitution in Note 1215 gives the completely explicit entry

\[
 M_{(r,t),(j,a)}=
 {1\over(2s+2+r-j-a)!}
 {D-a\choose a+2j-2r+t-2},                          \tag{4}
\]

with the usual zero conventions, including a negative factorial index.

There are `(s-1)` more rows than columns.  Delete exactly the top even rows

\[
 (R,0),(R,2),\ldots,(R,R).                          \tag{5}
\]

The remaining row set

\[
 \mathcal R_s={(r,t):0\le t\le r<R\}
 \mathbin\cup{(R,t):t\text{ odd}}                 \tag{6}
\]

has

\[
 |\mathcal R_s|=2(s-1)(s-2)=w(s-2),                 \tag{7}
\]

exactly the number of columns in (2).  Denote the resulting square matrix
by `M_s`.

## 2. What the square minor controls

The current packet consists of the same formula (4) with `j=0`.  Whenever
`M_s` is invertible, the square equations uniquely determine a coordinate
matrix

\[
 X_s=M_s^{-1}C_s.                                    \tag{8}
\]

The audit gives two stronger facts:

1. (8) automatically satisfies **all** rows (3), including every deleted
   row in (5);
2. its source-`j` block has row support `0,...,2(s-1-j)-1`, rank
   `2(s-1-j)`, and paired diagonal

\[
 (-1)^{j-1}{p+j\choose j}D^{\overline j},
 \qquad0\le p<s-1-j.                                \tag{9}
\]

Formula (9) is exactly the Leibniz--Hasse coefficient of Note 1216.  Hence
the canonical wedge alone recovers the complete terminal support, all block
ranks, and the signed diagonal previously extracted from the much larger
slope-Popov quotient.

**All-order update.**  Note 1233 proves assertion 1 by identifying current
columns and omitted rows as opposite outer Ferrers shells.  Note 1234
proves assertion 2 by solving the next-column problem in each diagonal
Pascal chain.  Thus neither assertion is now limited to the finite audit.

## 3. Exact determinant evidence

Exact rational determinants through `s=10` have

\[
 \det M_s={(-1)^{\lfloor(s-1)/2\rfloor}\over Q_s},
 \qquad Q_s\in\mathbb Z_{>0}.                       \tag{10}
\]

In particular, the reduced numerator is always `+1` or `-1`.  The audited
minor sizes and denominator digit counts are

\[
\begin{array}{c|rrrrrrrr}
s&3&4&5&6&7&8&9&10\\ \hline
\dim M_s&4&12&24&40&60&84&112&144\\
\#\text{digits}(Q_s)&14&64&178&389&728&1231&1934&2875.
\end{array}                                         \tag{11}
\]

Equation (10) was first found by this exact finite audit and is proved at
all orders by the update below.

## 4. Canonical wedge theorem

The required standalone structured-determinant statement is:

> **Canonical wedge lemma.**  For every `s>=3`, the rational matrix (4) on
> rows (6) and columns (2) has sign
> `(-1)^(floor((s-1)/2))` and is nonzero.

This is narrower than the earlier unspecified Popov associated-graded
claim.  Matrix (4) is a product of a reciprocal-factorial kernel and a
Pascal kernel.  Both are path matrices of totally positive planar networks.
The promising proof route is therefore:

1. clear the positive factorial row/column weights;
2. factor (4) into reciprocal-factorial and Pascal path matrices;
3. use Cauchy--Binet/Lindstrom--Gessel--Viennot on the Ferrers row set (6);
4. identify the forced nonintersecting path family and its column-permutation
   sign.

This proves nonvanishing and the sign simultaneously, exactly the
Ferrers/Hermite determinant statement required here.

**All-order update.**  Notes 1227 and 1232 carry out a sharper version of
this program.  Rows and columns are the same stretched Ferrers board, the
raw matrix is block upper triangular by rational-curve endpoint chains,
and each diagonal block factors into unit Pascal matrices.  Therefore the
canonical wedge lemma is proved for every `s>=3`, with sign
`(-1)^(floor((s-1)/2))`.

## 5. Reproducible audit

Run

```text
python tools/check-interior-canonical-wedge-minor.py 3 4 5 6 7 8 9 10
```

The checker computes `det M_s` over the rationals, solves (8) over a finite
field, verifies every omitted row, and checks the complete support/rank and
diagonal formula (9).
