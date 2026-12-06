# Naive multicenter propagation preserves the anchor but has zero net surplus

## 1. All dilation centers become separated amplitude nodes

Assume provisionally that

\[
 \alpha=\log2\,\log3=\beta^2
\]

and pass to the faithfully flat Laurent extension used in Note 1314.  Put

\[
 \log2=\beta s',\qquad \log3={\beta\over s'},
 \qquad \xi=\beta t.
\]

On the scalar exponential curve one then has the exact formulas

\[
 X_1=s'\xi,\qquad X_2={\xi\over s'},\qquad
 Y_1=e^{s'\xi},\qquad Y_2=e^{\xi/s'}.             \tag{1.1}
\]

At the integer dilation center `t=k`, the local coordinate is

\[
 \eta_k=\xi-k\beta,
\]

and the centered exponential factors are

\[
 {Y_1\over2^k}-1=e^{s'\eta_k}-1,
 \qquad
 {Y_2\over3^k}-1=e^{\eta_k/s'}-1.                \tag{1.2}
\]

Thus every local endpoint matrix is the same translated matrix, the
center nodes are `beta,2 beta,...,N beta`, and the rational anchor is the
separate node `xi=0`.  Since

\[
 (j-k)\beta\in\mathbf Q[\beta,\beta^{-1}]^\times
 \qquad(j\ne k),                                  \tag{1.3}
\]

ordinary confluent Hermite interpolation introduces no new all-alpha
collision.  The multicenter obstruction is quantitative, not a new local
root of an anchor cofactor.

## 2. The exact ambient CRT propagator

The preceding statement can be descended without choosing the square
root.  Along the scalar curve,

\[
                         X_1X_2=\alpha t^2.
\]

For integers `N,T>=1`, define the actual ambient polynomial

\[
 C_{N,T}(X_1,X_2)
 =\prod_{k=1}^N
   \left({X_1X_2-k^2\alpha\over-k^2\alpha}\right)^T. \tag{2.1}
\]

It satisfies

\[
 C_{N,T}(0,0)=1                                   \tag{2.2}
\]

and its scalar pullback is

\[
 G_{N,T}(t)=\prod_{k=1}^N\left(1-{t^2\over k^2}\right)^T. \tag{2.3}
\]

Hence it has order `T` at every positive center `1,...,N` (and also at
the reflected negative centers).  This proves that bare multicenter anchor
consistency is easy if one is willing to pay degree `NT` in `X_1X_2`.

## 3. Exact cancellation of zero gain and propagation cost

The leading coefficient of (2.3) has absolute value

\[
                         (N!)^{-2T}.               \tag{3.1}
\]

For large `R`, its logarithmic boundary growth is therefore

\[
 \log\lVert G_{N,T}\rVert_R
 =2NT\log R-2T\log(N!)+O(NT).                     \tag{3.2}
\]

Applying the disk zero factor to all `2N` zeros `+/-1,...,+/-N` gives
exactly

\[
 2T\bigl(\log(N!)-N\log R\bigr).                 \tag{3.3}
\]

The main terms (3.2) and (3.3) cancel.  Equivalently, after clearing the
normalizing denominator in (2.1), the finite-place/height cost contains
the same `2T log(N!)` that appears as the apparent archimedean node gain.

Therefore Chinese-remainder propagation proves the anchor statement but
creates no strict Jensen or adelic surplus.  Multiplying a local pointed
polynomial by (2.1) has the same defect: the newly purchased zeros are
paid for by the full interpolation degree and content.

## 4. Sharpened global target

The required multicenter theorem must be a **defect compression theorem**,
not merely a Hermite interpolation theorem.  It must impose the `NT`
center jets while charging strictly less than the CRT baseline in at least
one of the quantities entering the two-radius ledger:

1. amplitude/polynomial degree;
2. coefficient height and denominator content;
3. exponential type;
4. quotient rank, using `dim W<m`.

The radial map of Note 51 has the right dimension mechanism: under a
defect-one hypothesis its target rank grows like the Hilbert function of
`W`, rather than like the ambient CRT degree.  The new local result of
Note 1314 can serve as the pointed diagonal block only after one proves
that this rank compression is compatible with the translated nodes
`k beta` and does not place the anchor back in the global row span.

Thus the next named statement is more precisely:

> **DEFECT-COMPRESSED POINTED MULTICENTER THEOREM.**  The radial relative
> jet map on the defect locus admits an anchor-normalized kernel vector
> whose degree/height lies strictly below the CRT baseline, uniformly in
> the number of centers; localizing at each center recovers the pointed
> FACE blocks of Notes 1304--1314.

This separates the now-solved local node problem from the still-open
global use of the transcendence defect.

