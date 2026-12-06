# Every Schur face is two triangular flag blocks

The unit-pivot ladder of Note 1224 has a stronger facewise form.  After
eliminating all columns with Ferrers depth smaller than `P`, the whole
current `P`-face already has determinant one (including the exceptional
signed face `P=1`).  Thus the remaining all-order proof can be organized by
faces instead of by individual entries.

## 1. Face order

Put

\[
 m=s-3,\qquad \ell=m-P.
\]

Within the current face order columns by `beta`, then `x`, then `delta`.
Order rows by the closed pivot matching of Note 1224.  Write the resulting
Schur face as a `2 by 2` block matrix in `beta`.

The exact audits give

\[
 F_{s,P}=\begin{pmatrix}A_{s,P}&C_{s,P}\\0&D_{s,P}\end{pmatrix}. \tag{1}
\]

Here `A` is lower block triangular in `x`, while `D` is upper block
triangular in `x`.  Every block has size `2 by 2` in the parity flag
`delta`.  The unconstrained blocks of `A` and `D`, and the entire block
`C`, may contain large integers; they do not affect the determinant.

## 2. Stable faces `P>=2`

Every diagonal block of `A` and `D` is unit upper triangular.  More
precisely, for `0<=x<=ell`,

\[
 A_{s,P}(x,x)=
 \begin{pmatrix}
 1&2(2s+1)(s-2P)\\0&1
 \end{pmatrix},                                    \tag{2}
\]

and

\[
 D_{s,P}(x,x)=
 \begin{pmatrix}
 1&2(s-2P-1-x)(2s-x)\\0&1
 \end{pmatrix}.                                    \tag{3}
\]

Consequently

\[
                         \det F_{s,P}=1             \tag{4}
\]

and every scalar pivot on a stable face is `+1`.

## 3. The exceptional face `P=1`

Put `ell=s-4`.  The same block-zero pattern (1) holds.  Its diagonal
blocks are

\[
 A_{s,1}(x,x)=d_{0,x}
 \begin{pmatrix}1&q_{0,x}\\0&1\end{pmatrix},
 \qquad d_{0,x}=(-1)^{\ell+x+1},                    \tag{5}
\]

\[
 D_{s,1}(x,x)=d_{1,x}
 \begin{pmatrix}1&q_{1,x}\\0&1\end{pmatrix},
 \qquad d_{1,x}=(-1)^{\ell+x}.                      \tag{6}
\]

The normalized upper entries have closed forms

\[
 q_{0,x}=4s^2-8s-4+2s\,\mathbf1_{s+x\ \mathrm{odd}},  \tag{7}
\]

\[
 q_{1,x}=2(s-3-x)(2s-x)
          -2(s-1-x)\,\mathbf1_{s+x\ \mathrm{odd}}.    \tag{8}
\]

For each `x`, the two scalar diagonal entries in (5) are both `d_(0,x)`,
and those in (6) are both `d_(1,x)`.  Hence all signs occur twice and

\[
                         \det F_{s,1}=1.             \tag{9}
\]

This recovers the `2(s-3)` negative scalar pivots of Note 1224 without
tracking them one at a time.

## 4. Reduced all-order identity

The primitive wedge theorem is now reduced to one face-Schur lemma:

> After eliminating depths `<P`, the current face has the zero pattern
> (1), the two opposite `x`-triangularities, and the diagonal blocks
> (2)--(3), or (5)--(8) when `P=1`.

This is strictly smaller than the earlier full determinant target.  Only
the vanishing half-blocks and four diagonal scalar formulas need an
all-order calculation.  All large off-diagonal entries are irrelevant.
The natural proof is an induction in `P` using Pascal finite differences;
the support zeros are degree bounds, while the displayed diagonal entries
are endpoint evaluations.

At present this face-Schur lemma is an exact audit, not yet an all-order
proof.  The new checker verifies every asserted zero and every displayed
integer after the actual preceding Schur eliminations.

Run

```text
python tools/check-primitive-wedge-face-triangularity.py 4 5 6 7 8 9 10
```

to reproduce the audit.
