# The global rank gap is the growing separated-transition region

> **UPDATE (Note 1332).**  STS is closed by a filtered page induction.
> In the whole separated-transition range the current quotient is the pure
> tail packet \(j=L-2s+1,\ldots,L\).  Its raw first-depth matrix is
> triangular, and the old-page filtered projection preserves its diagonal.

## 1. Audit of the single-center claim

For a fixed global width \(L\), clean endpoint pages have

\[
                         1\le s\le2L-2.            \tag{1.1}
\]

The local theorems cover two ends of this interval.

The stable all-height RGL model embeds when

\[
                         L\ge {s(s+3)\over2}.       \tag{1.2}
\]

The overlap/critical FACE analysis applies when

\[
                         L\le2s+1.                 \tag{1.3}
\]

Between them lies

\[
             \boxed{2s+1<L<{s(s+3)\over2}.}       \tag{1.4}
\]

Equivalently, for large \(L\), this contains approximately

\[
                         \sqrt{2L}<s<{L\over2}.    \tag{1.5}
\]

It is therefore a growing family, not a finite list of exceptional base
cases.

## 2. What is and is not proved

The following components are all-order theorems:

1. stable local RGL after the source wall fits;
2. critical FACE-1/FACE-2 normality and the local all-\(\alpha\) anchor;
3. the period-four terminal dimension ledger; and
4. the exact row/column support formulas for the coupled Newton matrix.

The complete global coupled matrix is known to have the predicted full
row rank only by exact/modular computation in the first widths (including
\(L\le5\) in the recorded audits).  Note 1177 explicitly labels this as
finite evidence.  No later note supplies an all-\(L\) proof of (1.4).

Thus the formula

\[
 \operatorname {rank}J_{L,T}
 =\min\left\{C_L,\sum_{q<T}w_L(q)\right\}          \tag{2.1}
\]

in Note 1320 remains a global rank target.  Local RGL is a necessary
diagonal-block theorem but does not by itself glue all pages.

## 3. Exact missing theorem

Let \(M_{L,s}\) be the current page map from the kernel of all earlier
global rows to the \(4s\) reflection-split endpoint rows at

\[
                         q=2L+1+s.                \tag{3.1}
\]

The missing result is:

> **SEPARATED-TRANSITION SURJECTIVITY (STS).**  For every pair satisfying
> (1.4), \(M_{L,s}\) has rank \(4s\).  Moreover it admits a source
> splitting compatible with the amplitude predecessor filtration and with
> the old-boundary filtration used by the adjacent pages.

The rank clause gives the unpointed single-center Hilbert law after
combining the stable and critical regimes.  The compatibility clause is
needed for TOP-FACE CONFINEMENT and for quantitative height control.

## 4. Why the existing local models almost meet

At the lower boundary of (1.4), \(L=2s+2\), the critical quotient has just
lost its last \(j=2\) pointed body cell; the remaining endpoint support is
separated.  At the upper boundary, \(2L+1=B_s\), the complete stable source
memory first fits.

Hence STS is a finite-memory interpolation problem between:

1. the separated tail/Toeplitz block at the critical boundary; and
2. the stable all-height RGL board at the source-wall boundary.

Increasing \(L\) at fixed \(s\) adds torus-frequency columns while leaving
the \(4s\) current rows fixed.  A promising induction is therefore a
width-suspension:

\[
                         (L,s)\longmapsto(L+1,s),  \tag{4.1}
\]

with the new outer frequency shell treated as a block Krylov extension.
One must show that the current quotient rank cannot drop as old rows and
new columns are added simultaneously.  A raw inclusion argument is
invalid because the old-row quotient changes; the required map is a
relative Schur-complement injection.

## 5. Concrete relative minor

Choose the old-row pivot system from width \(L\) inside width \(L+1\).
Let \(O_L\) be its old-row image, \(C_{L,s}\) the current rows, and
\(E_{L+1}\) the new outer source shell.  STS follows from the relative
injection

\[
 {C_{L,s}\cap(O_L+E_{L+1})\over C_{L,s}\cap O_L}
 \longrightarrow
 {O_{L+1}\over O_L}                              \tag{5.1}
\]

having the exact dimension needed to compensate any changed old pivot.
After reflection, (5.1) splits into two \(2s\)-row problems.

The boundary symbols already proved suggest that its associated graded is
a concatenation of:

1. a confluent Vandermonde outer-frequency factor;
2. the separated common Toeplitz unit of Note 1325; and
3. the rational terminal chart of Note 1273.

The exact next calculation is to construct (5.1) in the finite checker,
record its Ferrers pivot labels as \(L\) varies at fixed \(s\), and identify
the uniform width-suspension packet.

## 6. Consequence for the program

The correct order of proof is now:

1. STS, completing the unpointed single-center global rank;
2. TFC/TFP on the resulting terminal cokernel;
3. a quantitative top-face transfer bound;
4. the one-center Jensen contradiction for the log-product defect; and
5. the general Ax--Schanuel exceptional-intersection induction.

This audit prevents local all-height normality from being mistaken for the
global \(L^2\)-page theorem.
