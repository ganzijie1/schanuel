# T4 six-term Roy-jet rational coefficient extraction audit

## 0. Question and verdict

Let

\[
 P(Z,W)=\sum_{0\leq i\leq A,\,0\leq j\leq B}c_{ij}Z^iW^j,
 \qquad D=\partial_Z+W\partial_W,
 \qquad L=\log3.
\]

This note asks whether rational combinations of the one-point jets

\[
 \{D^kP(L,3):0\leq k\leq K\}
\]

can replace the nonzero small value `q(L,3)` by a nonzero rational constant
or a selected coefficient, while preserving the current Roy depth,
same-column Wronskian halo, and height budget.

For the full bidegree box the answer is **no at the current scales**.  Put

\[
 M=(A+1)(B+1).
\]

The exact results are:

* the jet matrix has rank `min(K+1,M)` and kernel dimension
  `max(M-K-1,0)`;
* recovery of a specified top coefficient `c_{A,j_0}` has sharp minimal
  depth `K=M-1`;
* the earliest universal rational-valued nonzero functional has depth
  `K=A(B+1)` and returns only a weighted combination of the top `Z`
  coefficients;
* without extra support/cyclicity information on the selected `P`, even an
  adaptive request for some nonzero constant has sharp worst-case depth
  `M-1`;
* the Hermite denominators, or the coefficients of the denominator-free
  aggregate operator, have logarithmic size `Theta(AB log B)`.

With

\[
 A=N^{6/5+o(1)},\quad B,H=N^{3/5+o(1)},\quad
 T_0=N^{6/5+o(1)},\quad u=27/20,
\]

both the required depth and the extraction height have exponent `9/5`,
larger than `T_0` and larger than the allowed height exponent `u`.

## 1. Exact flow and jet matrix

The flow of `D` through `(L,3)` is

\[
 (Z(t),W(t))=(L+t,3e^t).
\]

After changing from powers of `Z` to powers of `Z-L`, write

\[
 P(L+t,3e^t)=
 \sum_{j=0}^B\sum_{r=0}^A a_{rj}t^re^{jt},           \tag{1.1}
\]

where the harmless factor `3^j` is included in `a_{rj}`.  The jet matrix is

\[
 J_K[k;(r,j)]
 =\left.\frac{d^k}{dt^k}(t^re^{jt})\right|_{t=0}
 =(k)_rj^{k-r},                                      \tag{1.2}
\]

with the value zero for `k<r`.

A linear combination of rows is specified by a polynomial

\[
 R(X)=\sum_{k=0}^K\lambda_kX^k.
\]

Its value on the column `(r,j)` is exactly

\[
 R^{(r)}(j).                                          \tag{1.3}
\]

If the row combination vanishes on every column, `R` has a zero of
multiplicity `A+1` at every integer `0,...,B`.  Hence it is divisible by

\[
 \prod_{j=0}^B(X-j)^{A+1},
\]

which has degree `M`.  This proves

\[
 \operatorname{rank}J_K=\min(K+1,M),\qquad
 \dim\ker J_K=\max(M-K-1,0).                          \tag{1.4}
\]

For `K=M-1`, the absolute value of the square determinant, with the factors
`3^j` restored, is

\[
 3^{(A+1)B(B+1)/2}
 \left(\prod_{r=0}^A r!\right)^{B+1}
 \prod_{0\leq j<\ell\leq B}(\ell-j)^{(A+1)^2}.       \tag{1.5}
\]

Thus full recovery is a confluent Vandermonde inversion, not a triangular
operation of depth `A`.

## 2. Sharp extraction of a specified coefficient

The top shifted coefficient at node `j_0` is `3^{j_0}c_{A,j_0}`; translation
in `Z` does not change the leading coefficient.  To kill every other
column and retain this one, (1.3) forces

\[
 R_0(X)=(X-j_0)^A
        \prod_{\substack{0\leq j\leq B\\j\ne j_0}}
        (X-j)^{A+1}.                                  \tag{2.1}
\]

Its degree is

\[
 A+B(A+1)=M-1,                                       \tag{2.2}
\]

and no smaller-degree polynomial has the required zeros.  The normalized
functional is

\[
 R_{j_0}(X)=
 \frac{R_0(X)}{
  3^{j_0}A!\prod_{j\ne j_0}(j_0-j)^{A+1}},            \tag{2.3}
\]

up to its irrelevant sign.  Its denominator divides, and in the displayed
basis naturally equals,

\[
 Q_{j_0}=3^{j_0}A!
          \bigl(j_0!(B-j_0)!\bigr)^{A+1}.             \tag{2.4}
\]

At an endpoint, for example `j_0=0`,

\[
 \log Q_0=\log(A!)+(A+1)\log(B!)
          =\Theta(AB\log B).                          \tag{2.5}
\]

Lower coefficients require the remaining Hermite conditions and do not
give a uniform improvement sufficient for the present problem.  The top
coefficient is already the most favorable coefficient under translation,
because it is independent of `L`.

## 3. Earliest universal rational aggregate

Suppose a rational row combination is required to produce a rational value
for **every** rational coefficient array `c_ij`.  In the original `Z` basis,
the coefficient of `c_ij` is

\[
 3^j\sum_{r=0}^i\binom irL^{i-r}R^{(r)}(j).           \tag{3.1}
\]

Since `L` is transcendental, (3.1) is rational for all `i,j` only if

\[
 R^{(r)}(j)=0,
 \qquad0\leq r<A,\quad0\leq j\leq B.                \tag{3.2}
\]

The first nonzero possibility is therefore

\[
 F_A(X)=\prod_{j=0}^B(X-j)^A,
 \qquad\deg F_A=A(B+1).                               \tag{3.3}
\]

It returns the integer combination

\[
 \sum_{j=0}^B3^jF_A^{(A)}(j)c_{A,j}.                 \tag{3.4}
\]

This combination can vanish for a nonzero `P`, so it is not a guaranteed
coefficient selector.  Varying an additional interpolation factor through
degree `B` recovers all top coefficients and reaches the sharp depth
`M-1` of Section 2.

Although (3.3) has integral coefficients, it has no cheap height.  Its
coefficient of `X^A` is

\[
 ((-1)^B B!)^A,
\]

so

\[
 \log\|F_A\|_\infty\geq A\log(B!)
 =\Theta(AB\log B).                                  \tag{3.5}
\]

Thus removing the denominator replaces it by an equally supercritical
operator coefficient.

## 4. Why adaptation to the selected polynomial is not a uniform repair

For a fixed known `P`, put

\[
 Q_k(V)=(D^kP)(V,3)\in\mathbf Q[V]_{\leq A}.
\]

It can happen that a special sparse `P` permits a constant in
`span_Q(Q_0,...,Q_A)`.  For example, one known `W`-mode is a single Jordan
block and depth `A` extracts its top `Z` coefficient.  This is a genuine
special-case construction.

It is not guaranteed by the Roy hypotheses.  The worst-case lower bound
`M-1` remains sharp even if the extracting coefficients may be chosen after
seeing `P`.  Fix the rational functional `ell(Q)=Q(0)`.  For every
`K<=M-2`, (1.4) gives a nonzero coefficient vector `P` satisfying

\[
 (D^kP)(0,3)=0,\qquad0\leq k\leq K.                  \tag{4.1}
\]

Then every element of
`span_Q(Q_0,...,Q_K)` lies in `ker(ell)`, while `ell(1)=1`; that span contains
no nonzero constant.  At `K=M-1`, full confluent-Vandermonde inversion
recovers a nonzero coefficient of every nonzero `P`, so the bound is sharp.

This example is a worst-case observability statement, not a claim that the
particular Roy-selected polynomial has maximal cyclic length.  What is
missing is a theorem forcing that selected polynomial into `O(1)` many
`W`-modes, or otherwise bounding its cyclic extraction depth by `T_0` with
subcritical minors.  No current selection theorem supplies this.

## 5. Current derivative and height budgets

The current tuple has

\[
 A=N^{6/5+o(1)},\quad B=N^{3/5+o(1)},\quad
 M=N^{9/5+o(1)},\quad T_0=N^{6/5+o(1)}.               \tag{5.1}
\]

Therefore

\[
 K_{\rm aggregate}=A(B+1)=N^{9/5+o(1)},
 \qquad
 K_{\rm coefficient}=M-1=N^{9/5+o(1)},               \tag{5.2}
\]

and neither lies in the available Roy jet window.

For `q=D^aP`, preserving smallness of an extracted differential operator and
then its same-column Wronskian requires the literal halo

\[
 a+K+H-1\leq T_0.                                    \tag{5.3}
\]

Since `H=N^{3/5+o(1)}`, (5.3) already fails because of `K`.  Collapsing the
extracted value to an artificial constant after evaluation can avoid the
extra `H-1` derivatives, but it is no longer the original Roy same-column
Wronskian map; and `K>T_0` still fails.

The height obstruction is independent:

\[
 AB\log B=N^{9/5+o(1)}
 >N^{27/20}.                                         \tag{5.4}
\]

Multiplying a recovered rational value by (2.4) to obtain a nonzero integer
therefore loses more than the available negative Roy exponent.  Repeating
the scalar in an `H`-column Wronskian multiplies both its smallness and its
denominator cost by `H`; it does not improve their sign.

Restricting to a bounded number `S=O(1)` of known `W`-modes would reduce the
depth to `O(AS)` and could fit `T_0`.  The current polynomial box has
`S=B+1=N^{3/5+o(1)}` modes, and imposing bounded support would change the
Roy dimension/multiplicity construction.  It is not an available
optimization of the existing object.

## 6. Gate status

```text
JET_MATRIX_RANK:                         min(K+1,(A+1)(B+1))
JET_MATRIX_KERNEL_DIMENSION:             max((A+1)(B+1)-K-1,0)
SHARP_SPECIFIED_TOP_COEFFICIENT_DEPTH:   (A+1)(B+1)-1
EARLIEST_UNIVERSAL_RATIONAL_AGGREGATE:   A(B+1)
ADAPTIVE_WORST_CASE_CONSTANT_DEPTH:      (A+1)(B+1)-1
EXTRACTION_DEPTH_EXPONENT:               9/5
AVAILABLE_T0_EXPONENT:                   6/5
EXTRACTION_LOG_HEIGHT_EXPONENT:          9/5
AVAILABLE_NEGATIVE_EXPONENT:             27/20
SAME_COLUMN_HALO_AFTER_EXTRACTION:        FAILS
RATIONAL_COEFFICIENT_REPLACEMENT:         SPECIAL_SPARSE_CASE_ONLY
CURRENT_FULL_BOX_CONSTRUCTION:            SHARP_NO_GO
SCHANUEL_PROVED:                          FALSE
```

The attached checker verifies the rank and determinant formulas, the exact
Hermite selector and denominator, the first rational aggregate, the sharp
worst-case constant obstruction, and all exponent comparisons.

