# The stable RGL regime loses one power at the Philippon wall

**Update.**  The loss diagnosed below applied to the coarse independent-unit
height accounting of Note 1282.  Note 1286 proves that the repeated units
share a generalized Bernoulli denominator and improves the height to
`O(s^2 log s)`.  Thus the stable regime no longer loses a polynomial power;
it now reaches the critical `s^4 log s` scale.  Nonzero small values and a
strict leading-constant surplus remain open.

## 1. The three clean-page regimes

Let `s` be the clean endpoint page and `L` the global polynomial box degree.
The page exists when

\[
 s\le2L-2,
 \qquad L\ge\left\lceil\frac{s+2}{2}\right\rceil. \tag{1.1}
\]

The positive and negative endpoint supports are separated when

\[
 L\ge2s+1.                                        \tag{1.2}
\]

The all-order endpoint memory is

\[
 B_s=s^2+3s+1.                                    \tag{1.3}
\]

Since the global Newton width is `2L+1`, the stable local model embeds only
when

\[
 2L+1\ge B_s,
 \qquad
 L\ge\left\lceil\frac{s(s+3)}2\right\rceil.       \tag{1.4}
\]

Thus the clean pages split into:

\[
\begin{array}{c|c}
\text{overlap}&\lceil(s+2)/2\rceil\le L\le2s\\
\text{separated transition}&2s+1\le L<\lceil s(s+3)/2\rceil\\
\text{stable RGL}&L\ge\lceil s(s+3)/2\rceil.
\end{array}                                       \tag{1.5}
\]

For `s=3`, (1.5) gives overlap `L=3,...,6`, transition `7,8`, and stable
`L>=9`, exactly Note 1057.  For `s=4` it gives overlap `3,...,8`, transition
`9,...,13`, and stable `L>=14`, exactly Notes 1060--1062.

## 2. Critical dimension-one ledger

The stable Ferrers/Smith order is

\[
 F_s=\frac{s(s+1)(3s^2+8s+7)}3=s^4+O(s^3).        \tag{2.1}
\]

The most optimistic standard conversion of factorial/Padé order into an
archimedean smallness exponent has scale

\[
 S_s=O(F_s\log s)=O(s^4\log s).                   \tag{2.2}
\]

This is an upper target scale, not a theorem that the desired nonzero tail
already exists.

Note 1282 gives the corrected local lift height

\[
 \sigma_s=O(s^3\log s).                            \tag{2.3}
\]

In the stable regime, the actual polynomial dictionary of Note 1284 has
degree at least

\[
 \delta_s\ge L=\Omega(s^2).                       \tag{2.4}
\]

For defect dimension `k=1`, Philippon requires

\[
 S_s>C(\sigma_s+\delta_s)\delta_s.                \tag{2.5}
\]

Inserting the currently proved coarse height bound and the minimal stable
degree gives a ledger of size

\[
 (\sigma_s+\delta_s)\delta_s
 =O(s^5\log s),                                   \tag{2.6}
\]

one polynomial power above (2.2).  Therefore the present estimates cannot
certify the Philippon inequality while remaining entirely in the stable
RGL range.

Equation (2.6) is not a lower bound proving impossibility: the actual
corrected columns might admit a much shorter primitive presentation than
the general bound of Note 1282.  It is the exact improvement that such a
presentation must deliver.

## 3. The two viable repairs

### A. Stable primitive compression

Keep `L=Theta(s^2)` but improve the global generator height to roughly

\[
 \sigma_s=O(s^2\log s).                            \tag{3.1}
\]

Then the Philippon cost has the same `s^4 log s` scale as (2.2), leaving a
leading-constant problem.  This requires a fraction-free raw minor or a
short lattice basis substantially better than the explicit corrected
right inverse.

### B. Two-parameter nonstable normality

Work with `L=Theta(s)` in the overlap/transition regimes.  Then

\[
 \delta_s=O(s),qquad
 (\sigma_s+\delta_s)\delta_s=O(s^4\log s),         \tag{3.2}
\]

which matches the candidate analytic scale without improving Note 1282.
The missing theorem is uniform full rank in both variables `(s,L)`.

Reflection already splits the overlap map into plus and minus blocks, each
with `2s` new rows.  The required statement is:

> **TWO-PARAMETER REFLECTED RGL.**  For every pair satisfying (1.1), the
> two reflection-parity endpoint quotient maps have rank `2s`, with a
> corrected right inverse of height `O(s^3 log s)` uniformly for
> `L=O(s)`.

The finite certificates for `s=3,4` prove the first nontrivial slices but
not this theorem.

## 4. Consequence for the global route

All-height stable RGL is a completed theorem, but fixed-page stabilization
cannot by itself close the global Padé matrix at the critical arithmetic
scale.  One must prove either the stable primitive compression (3.1) or the
two-parameter reflected theorem.

The second option aligns better with Philippon's defect-one exponent and
with the user's requested simultaneous use of multilevel Hermite lifting
and interpolation determinants: Hermite lifting controls the cap direction,
while the reflected determinant must control the finite global-width
direction.
