# The critical source quotient is a one-face chain and a two-step extension

## 1. Lexicographic normal forms cannot backflow in `(i,j)`

Order reflection-orbit representatives lexicographically by

\[
                         (i,j,u,v).                \tag{1.1}
\]

For any row matrix, reduced echelon form expresses a nonpivot column only
in pivot columns which precede it in (1.1).  Therefore a candidate with
`i=0,j=1` can use only the faces `(0,0)` and `(0,1)`, while a candidate
with `i=0,j=2` can use only

\[
                         (0,0),(0,1),(0,2).        \tag{1.2}
\]

This part is formal and independent of the matrix entries.  After the
fixed-`j` unit shear of Note 1293, the `j=0` and `j=1` rows occupy opposite
depth parities.  Hence a `j=1` candidate cannot use `(0,0)` either.

Consequently every lexicographic old-row normal form, if it exists, obeys

\[
 \boxed{
 K_1\text{ corrects only through }(0,1),
 \qquad
 K_2\text{ corrects only through }(0,0),(0,1),(0,2).} \tag{1.3}
\]

No `i>0`, no `j>=3`, and no positive `r=min(i,j)` can enter the body
correction.  The four-dimensional source quotient has therefore collapsed
to three boundary faces.

The remaining content is not the support implication (1.3), but existence
and nonvanishing of these restricted normal forms.

## 2. The first block is a closed one-face Padé problem

For `j=1`, divide the common unit `(1+ty)` as in Note 1293.  A column on
the only surviving face has normalized parity symbol

\[
 H_{1,u,v}^{\pm}=
 y^{L+1}(e^{ty^2}-1)^v(e^t-1)^u
 \ \pm\
 y^{L-1}(e^{ty^2}-1)^u(e^t-1)^v.                \tag{2.1}
\]

The old nonzero rows are exactly the total-degree triangle of Note 1294,
and the current rows are `k=0,...,a-1`.  The candidate columns are

\[
 \begin{aligned}
 K_1^+&=(0,1,s+1,2L-s+h),\\
 K_1^-&=(0,1,s,2L-s+1+h),
 \end{aligned}qquad0\le h<a.                    \tag{2.2}
\]

Thus the first missing theorem is entirely internal to (2.1):

> **FACE-1 PADÉ.**  Each column (2.2) has an old-row normal form using only
> lexicographically preceding `(0,1,u,v)` columns, and the resulting
> `a x a` current remainder is nonsingular.

After binomially changing the two exponential powers, this is a Ferrers
confluent-Vandermonde problem of the type proved in Notes 1290 and 1292.
What remains is to match the finite square caps to the precise Ferrers
profile; no cross-Hermite compatibility remains in FACE-1.

## 3. The second block is a two-step extension

For `j=2`, the normalized symbol is

\[
 H_{2,u,v}^{\pm}=
 y^{L+2}(e^{ty^2}-1)^v(e^t-1)^u
 \ \pm\
 y^{L-2}(e^{ty^2}-1)^u(e^t-1)^v.                \tag{3.1}
\]

The candidate set is the first `b` cells, ordered by increasing `v` and
decreasing `u`, of

\[
                         L+2v\le u\le2L.          \tag{3.2}

By (1.3), its old-row reduction has only two earlier inputs: the rational
face `(0,0)` and the already solved FACE-1, followed by internal `(0,2)`
elimination.  Hence the second missing theorem is:

> **FACE-2 EXTENSION.**  Modulo the rational face and FACE-1, the board
> (3.2) maps unitriangularly to the `j=2` boundary prefix
> `k=-1,0,...,b-2`; the `k=-1` cell is the single reflected source-wall
> exchange.

The ordinary `k>=0` portion is exactly an order-ideal Stirling Schur
complement, so Note 1292 applies once the quotient identification is made.
Only the exceptional first row must be checked separately.

## 4. The anchor belongs entirely to FACE-2

The anchor of Note 1296 vanishes on every `(0,1)` and `(0,2)` column,
because those columns have `i\ne j`.  It is nonzero on the rational face
`(0,0)`.  Since FACE-1 corrections remain on `(0,1)`, every FACE-1 quotient
column has zero anchor.

Therefore anchor separation is not an additional determinant after the
body proof.  It is the assertion that the rational `(0,0)` component in
one FACE-2 corrected column is nonzero.  The all-alpha target becomes:

\[
 \boxed{\text{one FACE-2 extension coefficient on }(0,0)
        \text{ is a Laurent monomial unit in }\alpha.}    \tag{4.1}
\]

This is substantially narrower than an arbitrary augmented maximal minor.

## 5. Finite support audit

The parameterized checker now records and asserts the correction supports
in (1.3).  It passes, among others,

\[
                         (s,L)=(4,3),(5,4),(6,4).
\]

For `(4,3)`, FACE-1 uses 28/24 old pivots in the two parities, all on
`(0,1)`.  FACE-2 uses respectively 64/55 pivots, all on the three faces
in (1.2).  For `(5,4)`, the corresponding counts are 46/40 and 103/91.
These counts depend on the chosen right inverse; the face support does not.

Run

```text
python tools/check-general-endpoint-reflection-blocks.py \
  5 4 --witness --chain-scan
```

The finite audit proves neither FACE-1 nor FACE-2 in all parameters.  Its
role is to certify that the new restricted targets describe the actual
matrix rather than an associated-graded surrogate.
