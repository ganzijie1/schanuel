# FACE-1 old vanishing is a folded log-Pade gap

## 1. Package each source row into one polynomial

For a linear combination of FACE-1 columns, write

\[
 P(X,Y)=\sum_{i=0}^{u_0}X^iC_i(Y),\qquad
 R(X,Y)=a(Y)P(X,Y)=\sum_{i=0}^{u_0}X^iD_i(Y),  \tag{1.1}
\]

where `D_i=aC_i` and `a(T)=log(1+T)/T`. If

\[
                         r_{i,k}=[Y^k]D_i(Y),     \tag{1.2}
\]

then the exact gauged FACE-1 combination is

\[
 R(X,Y)\ \pm\ {X\over Y}R(Y,X).                 \tag{1.3}
\]

Its coefficient at row `(p,k)` is therefore

\[
                         r_{p,k}\pm r_{k+1,p-1}, \tag{1.4}
\]

with a negative second index interpreted as zero.

## 2. Shifted reflection becomes ordinary matrix transpose

For `i,j>=1`, define

\[
                         A_{i,j}=r_{i,j-1}.       \tag{2.1}
\]

The old row `(p,k)=(i,j-1)` exists exactly when

\[
                         i+j\le Q.               \tag{2.2}
\]

Thus old vanishing is exactly

\[
 \boxed{A_{i,j}\pm A_{j,i}=0\quad(i+j\le Q).}    \tag{2.3}
\]

The plus block is a skew-symmetric folded coefficient matrix; the minus
block is symmetric. The unpaired `i=0` boundary says `r_(0,k)=0` in the
old triangle.

Because there are no source rows `i>u_0`, equation (2.3) also gives, for
`1<=i<=u_0`,

\[
 [T^n]a(T)C_i(T)=0,
 \qquad u_0\le n\le Q-i-1.                      \tag{2.4}
\]

These are independent one-variable log-Pade gaps. The only coupling left
is the symmetric or skew-symmetric low square `1<=i,j<=u_0`.

For every valid page this is the full square, except the lowest even plus
page `s=2L`, where only its far diagonal corner has total degree `Q` and
belongs to the current rather than old boundary.

## 3. The current boundary is the first omitted Pade coefficient

The current FACE-1 rows are

\[
                         (p,k)=(Q-k,k),\quad0\le k<a. \tag{3.1}
\]

Here `p>u_0`, so the first term in (1.4) vanishes. Setting `i=k+1` gives

\[
 [X^{Q-k}Y^k](1.3)
 =\pm r_{k+1,Q-k-1}
 =\pm[T^{Q-i}]a(T)C_i(T).                       \tag{3.2}
\]

But (2.4) ends at degree `Q-i-1`. Therefore the current Schur remainder
reads, row by row, exactly the first coefficient after the forced Pade
gap. This is the promised one-variable reduction of the two-dimensional
body determinant.

## 4. Exact computational equivalence

The checker

```text
python tools/check-face1-folded-pade-equivalence.py 4 3
```

constructs both matrices over the rationals:

1. the original two-Stirling FACE-1 matrix, divided by the row factorial;
2. the sparse logarithmic gauge (1299.1.1).

It performs old-row elimination independently in the two coordinates and
asserts equality of the entire current Schur matrices, not only equality
of ranks or determinants. For `(s,L)=(4,3)` it returns

\[
 \det S_+={1507\over403489739520},\qquad
 \det S_-={2671091\over73321171273350}.          \tag{4.1}
\]

## 5. Remaining FACE-1 theorem

The desired nonsingularity is now equivalent to the following statement.

> **FOLDED LOG-PADE FIRST-REMAINDER THEOREM.** Subject to the square cap,
> total-degree cap, and the symmetric/skew condition (2.3), the map from
> the `a` terminal coefficients of `C_(u_0)` to the first omitted
> coefficients `(3.2)` for `C_1,...,C_a` is an isomorphism.

This is the exact theorem to attack with the classical normality of the
logarithm Pade table plus the transpose constraint. It is strictly smaller
than the oriented-network formulation: all high equations are now
separate scalar Pade gaps, and only a finite low symmetric/skew square
couples them.
