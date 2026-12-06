# The overlap minor wants a Ferrers-flag recursion, not a classical determinant

## 1. Normalize the computed minor first

Let

\[
 M_{s,v}=Y_{s,v}[\mathcal F_{s,v},:]
\]

be the full-filtered common-image minor of Note 1142.  Each column was
scaled by the least common multiple of its denominators and then divided
by its integral content.  This exposes the exact zero pattern without
changing rank.

The result does not resemble a dense Cauchy, Vandermonde, or ordinary
Schur alternant.  For example:

\[
\begin{array}{c|c|c|c|c}
(s,v)&\text{size}&\text{density}&\text{singleton pivots}&
 \text{remaining core}\\ \hline
(2,1)&24&102/576&11&13\\
(3,1)&60&877/3600&26&34\\
(3,2)&60&294/3600&23&37.
\end{array}                                            \tag{1}
\]

The terminal blocks are exceptional:

\[
 \boxed{M_{s,s}=I_{2s(s+1)}}                           \tag{2}
\]

on all computed pages.  Thus the `q=0` layer is already a unit pivot
board.

## 2. Denominators diagnose a bad basis, not a special function

The exact determinants in the RREF image basis include

\[
 \det M_{2,1}={450\over73},
 \qquad
 \det M_{3,2}={107101801\over2591214},
 \qquad
 \det M_{3,1}={-42682710841344000000\over983800474949}. \tag{3}
\]

The column denominators contain the same large primes: `73` on `(2,1)`,
`431869` on `(3,2)`, and `983800474949` on `(3,1)`.  They arise when RREF
chooses a rational basis of the image intersection.  They are not present
in the original Stirling--binomial operator.

This rules out interpreting (3), in its current normalization, as a
natural Cauchy or hook-content product.  A closed determinant should first
replace the RREF columns by a flag-adapted integral basis.

## 3. The naive adjacent-`s` Schur complement is also basis-dependent

Blocks with the same `q=s-v` should be compared along

\[
 (s,v)\longleftrightarrow(s-1,v-1).                    \tag{4}
\]

For `q=0`, (2) gives the clean recursion

\[
 M_{s,s}=M_{s-1,s-1}\oplus I_{4s};                    \tag{5}
\]

the northwest block is unchanged and the Schur complement is an identity.

For `q=1`, however, the northwest `24 x 24` block of `M_{3,2}` is singular
and differs from `M_{2,1}` by rank `16`.  Hence the raw RREF bases at
successive pages are not compatible, and their northwest Schur complements
cannot support an induction.

This is a basis obstruction, not evidence that no recursion exists.

## 4. The stable structure is the Ferrers restriction flag

Write

\[
 b_k=4\min(k,h_q),\qquad h_q=2q+1,
 \qquad1\le k\le g_{s,q}.                              \tag{6}
\]

The Ferrers row set splits into consecutive radial blocks

\[
 \mathcal F_{s,v}=E_1\sqcup\cdots\sqcup E_g,
 \qquad |E_k|=b_k.                                     \tag{7}

Let `W_{s,v}=im A_{<v} cap im A_v` and let

\[
 R_k:W_{s,v}\longrightarrow
 \mathbb Q^{E_1\sqcup\cdots\sqcup E_k}               \tag{8}
\]

be restriction to the first `k` radial pairs.  Exact computation through
`s=3` gives the stronger statement

\[
 \boxed{\operatorname {rank}R_k=sum_{i=1}^kb_i
 \quad(1\le k\le g).}                                 \tag{9}

The same is true for every suffix of blocks.  Thus not only the final
minor but every Ferrers prefix and suffix has full row rank.

The verified prefix ranks are

\[
\begin{array}{c|c}
(s,v)&\text{cumulative ranks}\\ \hline
(2,1)&4,12,24\\
(3,1)&4,12,24,40,60\\
(3,2)&4,12,24,36,48,60.
\end{array}                                            \tag{10}

This is the first normalization-independent block recurrence found in the
data.

## 5. A candidate all-page proof

Define the descending kernels

\[
 W^{(k)}=\ker R_k,
 \qquad W^{(0)}=W_{s,v}.                               \tag{11}

Statement (9) is equivalent to

\[
 \boxed{\dim W^{(k-1)}/W^{(k)}=4\min(k,2q+1).}         \tag{12}

Thus the global determinant problem can be replaced by the following
local Ferrers-flag lemma:

> After the first `k-1` radial row pairs have been killed, restriction to
> the next pair has rank `4 min(k,2q+1)` on the remaining full-filtered
> common-image space.

If this lemma is proved, choose at each stage a complement of `W^(k)` in
`W^(k-1)` and normalize its restriction to `E_k`.  In these flag-adapted
columns the matrix is block triangular with identity diagonal blocks of
sizes (6).  Nonvanishing then follows immediately.

The expected local source of the factor four is

\[
 2\ \text{radial parities}\times
 2\ \text{arm/cokernel pivots},                        \tag{13}
\]

while the saturation at `2q+1` is the width of the current chart block.
The local `2 x 2` arm matrices `H_{q,r}` from Note 1139 are unimodular, so
they are plausible diagonal factors after earlier radial blocks have been
eliminated.

This is presently a proof candidate, not a theorem: one still has to
derive (12) directly from the full Stirling--binomial recurrence and show
that positive-excess backflow does not reduce the local rank.

## 6. Consequence for the determinant strategy

The evidence currently favors a block Gaussian/Schur proof along the
Ferrers restriction flag, with a newly chosen compatible basis at every
stage.  It does not favor a direct closed Cauchy or Vandermonde evaluation
of the arbitrary RREF matrix.

The useful inductive target is therefore (12).  It is strictly stronger
than the final dimension count and is stable across all computed layers,
unlike the entries and denominators in (3).

## 7. Verification

Run

```text
python tools/analyze-d2-filtered-overlap-minors.py 1:1 2:1 2:2 3:1 3:2 3:3
```

The checker performs primitive integral column normalization, records exact
zero profiles and denominators, peels singleton pivots, tests adjacent-page
Schur blocks, and verifies every prefix and suffix rank in (9).
