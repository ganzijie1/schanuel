# The `v=1` leading Hermite layer does not control the attachment

The quotient reformulation of Note 1206 suggests filtering by Hermite level.
A tempting shortcut is to keep the exact `v=0` base but replace

\[
                         e^x-1
\]

in every `v=1` column by its leading term `x`.  This shortcut is false.

## 1. Exact comparison

Let `B_s^(1)` be the matrix obtained from the attachment system by

1. leaving every `v=0` column unchanged;
2. retaining only Hermite exponent `ell=1` in every interior and missing
   `v=1` column.

Compare the source-prefix quotient ranks of the missing chart modulo the
corresponding base.  Over `F_1009` the results are:

\[
\begin{array}{c|c|c|c}
s&\operatorname{rank}B_s&\operatorname{rank}B_s^{(1)}
 &\text{missing-chart prefix increments}\\ \hline
2&82&70&
 \text{exact }4,4,4,4,2;\quad\ell=1\text{ only }2,0,0,\ldots\\
3&240&192&
 \text{exact }6,6,\ldots,6;\quad\ell=1\text{ only }3,0,0,\ldots
\end{array}                                             \tag{1}
\]

Thus the leading-level model has quotient rank only `s`, whereas the true
attachment quotient has dimension

\[
                         s(2s^2-s+3).                  \tag{2}
\]

The higher Hermite levels create almost the entire quotient.

## 2. Meaning of the failure

The slope filtration sends `ell>1` terms to lower slopes, but the map is not
strict if the `v=0` base is held fixed.  Leading `ell=1` classes cancel
against the rational base and then reappear through successively lower
Hermite levels.  Therefore the associated graded of the naively truncated
matrix is not the associated graded of the actual image quotient.

This is the same general warning encountered in the old-row Schur problem:
one cannot replace the image of a filtered map by the image of its leading
symbol without proving strictness.

## 3. Correct unit normalization

Write

\[
 e^x-1=xH_1(x),
 \qquad H_1(x)={e^x-1\over x},
 \qquad H_1(0)=1.                                    \tag{3}
\]

Multiplication by `H_1(x)^(-1)` is an invertible lower Toeplitz row
operation on every finite truncation.  It converts the full `v=1` factor to
`x`, but simultaneously sends the `v=0` base to

\[
                         H_1(x)^{-1}\operatorname{im}B_{s,0}. \tag{4}
\]

The failed model kept the `v=0` base unchanged and hence was not a conjugate
system.  A valid proof of the tail-cut lemma must use the common row
automorphism (3)--(4), or an equivalent multilevel Hermite lifting recursion.

## 4. Next exact lemma

After the common normalization by `H_1^{-1}`, prove that the sheared rational
Padé base in (4) has a Popov basis whose successive `x`-levels are obtained
by unit lower-triangular corrections.  The missing `v=1` chart then has only
one `x` level, and its arm parity minors are those of Notes 1203--1204.

This is a two-level Hermite-shear strictness theorem.  It is stronger than
leading-symbol independence but substantially smaller than the original
dense Schur determinant.

## 5. Verification

Run

```text
python tools/check-v1-leading-graded-attachment.py 2 3 --prime 1009
```

The checker constructs both matrices from the defining coefficient formula
and reports the complete source-prefix profiles.
