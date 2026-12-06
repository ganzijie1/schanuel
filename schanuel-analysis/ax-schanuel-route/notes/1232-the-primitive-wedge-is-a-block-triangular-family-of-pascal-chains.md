# The primitive wedge is a block-triangular family of Pascal chains

The primitive wedge admits a direct all-order determinant proof.  No Schur
complement is needed: after one canonical reordering, the raw matrix is
block upper triangular, and every diagonal block is a two-parity extension
of a Pascal evaluation matrix.

## 1. Canonical chains

Put `m=s-3`.  For each `beta in {0,1}` and `0<=x<=m`, define row keys
indexed by `0<=p<=m-x` and `e in {0,1}` by

\[
 u=2p+e,
 \qquad
 d=\begin{cases}
 m-p-x,&\beta=0,\\
 m-p+x+1,&\beta=1.
 \end{cases}                                        \tag{1}
\]

Through Note 1227, `(u,d)` is a row of `Omega_m`.  Pair it with the column

\[
                         (\delta,\beta,q,x),
 \qquad0\le q\le m-x.                               \tag{2}
\]

The rows (1), over all chains, form a disjoint partition of `Omega_m`, as
do the columns (2).

Order the chains by

\[
 (0,m),(0,m-1),\ldots,(0,0),
 (1,0),(1,1),\ldots,(1,m).                          \tag{3}
\]

## 2. Global block triangularity

For a low-chain row `(0,x)` and a low-chain column `(0,y)`, the two support
defects are

\[
 g=\delta-e+x-y,
 \qquad k=2(x-y)+\delta-e.                          \tag{4}
\]

Hence the block vanishes when `y>x`.  Because low chains are ordered by
decreasing `x`, every nonzero low-to-low block lies on or above the chain
diagonal.

For a high-chain row `(1,x)` and a low-chain column, the factorial defect
is

\[
                         g=\delta-e-2-2x-y<0,        \tag{5}
\]

so the entire high-to-low rectangle vanishes.

For a high-chain row `(1,x)` and a high-chain column `(1,y)`,

\[
                         g=k=2(y-x)+\delta-e.        \tag{6}
\]

Thus the block vanishes when `y<x`.  High chains are ordered by increasing
`x`, so these blocks also lie on or above the chain diagonal.  Equations
(4)--(6) prove that the entire raw primitive matrix is block upper
triangular in (3).

## 3. One diagonal chain

On a fixed diagonal chain put

\[
 R=\begin{cases}
 2s+1,&\beta=0,\\
 2s-x,&\beta=1,
 \end{cases}
 \qquad
 T=\begin{cases}
 s,&\beta=0,\\
 s-x-1,&\beta=1.
 \end{cases}                                        \tag{7}
\]

Substitution in the primitive entry gives the parity block

\[
 \boxed{
 \mathcal A_{p,q}={R+p\choose q}
 \begin{pmatrix}
 1&2(T-q)(R+p-q)\\0&1
 \end{pmatrix}.}                                    \tag{8}
\]

Indeed, on the scalar parity diagonal one has `g=k=0`, giving
`binom(R+p,q)`.  For `(e,delta)=(0,1)`, one has `g=k=1`; the extra
factorial factor is `R+p-q`, and the Pascal factor is `2(T-q)`.  For
`(e,delta)=(1,0)`, the defect is negative, giving zero.

## 4. Pascal factorization

Let

\[
                         A_{p,q}={R+p\choose q}.      \tag{9}
\]

Vandermonde gives the exact factorization

\[
 A_{p,q}=\sum_k{p\choose k}{R\choose q-k}.          \tag{10}
\]

The first factor in (10) is lower triangular with diagonal one; the second
is upper triangular with diagonal one.  Therefore

\[
                         \det A=1.                  \tag{11}
\]

If all `e=0` rows and columns are placed before all `e=1` rows and columns,
the full parity chain (8) is

\[
                         \begin{pmatrix}A&B\\0&A\end{pmatrix}. \tag{12}
\]

Consequently every chain has determinant

\[
                         (\det A)^2=1.              \tag{13}
\]

Since the full matrix is block upper triangular, (13) first proves

\[
                         |\det U_s|=1               \tag{14}
\]

for every `s>=3`.

## 5. Permutation sign

Let `I_row(m)` and `I_col(m)` be the inversion counts from the original
raw row and column orders to (3), retaining the natural `(p,e)` order
inside each chain.  Direct counting of pairs gives

\[
 I_{\rm col}(m)=12{m+3\choose4},                     \tag{15}
\]

so the column permutation is even.  For the rows, adding the outer shell
of `Omega_m` gives

\[
 I_{\rm row}(0)=1,
 \qquad
 I_{\rm row}(m)-I_{\rm row}(m-1)={2m+3\choose3}.    \tag{16}
\]

The parity of `binom(n,3)` is odd exactly when `n` is `3 mod 4`.
Consequently `binom(2m+3,3)` is odd exactly when `m` is even, and

\[
 I_{\rm row}(m)
 \equiv1+\left\lfloor{m\over2}\right\rfloor
 =\left\lfloor{s-1\over2}\right\rfloor\pmod2.      \tag{17}
\]

Combining (13), (15), and (17) proves the signed theorem

\[
 \boxed{\det U_s=(-1)^{\lfloor(s-1)/2\rfloor}}.     \tag{18}
\]

Thus the primitive-wedge theorem of Note 1218, including unimodularity and
sign, holds for every `s>=3`.  Since all row and column normalization
factors are positive, the rational canonical wedge `M_s` has the same
sign and is nonzero at every order.

## 6. Verification

The checker uses the original primitive matrix, performs no elimination,
and verifies the global zero blocks and every formula (8):

```text
python tools/check-primitive-wedge-chain-factorization.py 3 4 5 6 7 8 9 10
```

The checker is supporting evidence; the arbitrary-order proof is the
index calculation (4)--(6) and the Vandermonde factorization (10).
