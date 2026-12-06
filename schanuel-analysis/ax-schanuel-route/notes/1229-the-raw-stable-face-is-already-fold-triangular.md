# The raw stable face is already fold-triangular

The zero pattern of the stable Schur faces in Note 1225 does not need to
be created by elimination.  In the stretched-Ferrers coordinates of Note
1227 it is already present in the raw primitive matrix.  Only the Pascal
normalization of the diagonal blocks is changed by earlier faces.

## 1. The low branch

Fix `P>=2`, put `ell=s-3-P`, and order the current face by the fold of
Note 1227.  Let `x` label a pivot row and `y` a `beta=0` column.  Write
`e` for the row parity and `delta` for the column parity.  Direct
substitution in Note 1226 gives the factorial and Pascal defects

\[
 g=L-c=\delta-e+x-y,
 \qquad k=2(x-y)+\delta-e.                           \tag{1}
\]

If `y>x`, at least one of `g,k` is negative for every parity pair, so the
whole `2 by 2` block vanishes.  Hence the raw low branch is lower block
triangular in the folded coordinate.

At `y=x`, the diagonal block is

\[
 {2s+1+P\choose P}
 \begin{pmatrix}
 1&2(2s+1)(s-P)\\0&1
 \end{pmatrix}.                                     \tag{2}
\]

## 2. The high branch

For a `beta=1` pivot row and column, the two defects coincide:

\[
 g=k=2(y-x)+\delta-e.                                \tag{3}
\]

Thus every block with `y<x` vanishes, and the raw high branch is upper
block triangular.  Its diagonal block is

\[
 {2s+P-x\choose P}
 \begin{pmatrix}
 1&2(2s-x)(s-P-x-1)\\0&1
 \end{pmatrix}.                                     \tag{4}
\]

## 3. The cross block

On a high-branch pivot row and a low-branch column, the factorial defect is

\[
                         g=\delta-e-2-2x-y<0.         \tag{5}
\]

Therefore the entire lower-left branch block is zero before any Schur
operation.  Equations (1), (3), and (5) prove all three support patterns
of Note 1225 at the raw level.

## 4. What elimination actually does

Comparing (2)--(4) with the final Schur blocks in Note 1225 isolates the
only effect of the earlier faces.  It sends

\[
 {L\choose P}
 \begin{pmatrix}1&2R(s-P-\xi)\\0&1\end{pmatrix}
 \quad\longmapsto\quad
 \begin{pmatrix}1&2R(s-2P-\xi)\\0&1\end{pmatrix},  \tag{6}
\]

with

\[
 (L,R,\xi)=
 \begin{cases}
 (2s+1+P,\,2s+1,\,0),&\beta=0,\\
 (2s+P-x,\,2s-x,\,x+1),&\beta=1.
 \end{cases}                                        \tag{7}
\]

Thus the remaining stable-face theorem is exactly a two-branch
Pascal--Hermite inversion:

1. remove the Pascal diagonal factor `binom(L,P)`;
2. subtract the universal parity correction `2PR` from the upper entry.

No other entry is needed for the determinant.  This is substantially
smaller than proving the whole Schur complement formula.

## 5. Verification

The checker evaluates the raw matrix, without performing any preceding
elimination, and verifies every zero block and every formula (2), (4):

```text
python tools/check-primitive-wedge-raw-stable-face.py 5 6 7 8 9 10
```

`lean_checks/PrimitiveWedgeRawFaceCheck.lean` independently proves the
integer support inequalities (1), (3), and (5), including all four parity
cases.
