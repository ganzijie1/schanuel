# A channel-separated Farey chain preserves the resultant mass

## Status

`THEOREM` for the explicit chain complex below; `TARGET` for its embedding
into the primitive Hermite/Fitting complex.

## 1. The two-channel edge map

For consecutive Farey fractions (m/n<m'/n'), so that

\[
m'n-mn'=1,
\]

the two univariate Kummer resultants are

\[
R_2=2^{mn'},
\qquad R_3=2\,3^{m'n}.
\]

Instead of forming the simultaneous double-ideal CRT quotient, retain the
two channels as a direct-sum edge map

\[
B_{m/n,m'/n'}=\begin{pmatrix}R_2&0\\0&R_3\end{pmatrix}.
\]

Its determinant is exactly

\[
\det B=2\,6^{mn'}.
\]

This is an integral map; no choice of algebraic branch or scalar
principalization is involved.

## 2. Chain determinant

For a cusp Farey chain (r_0<\cdots<r_s), define the channel-separated
chain complex by the block-diagonal map

\[
B_{\rm chain}=\operatorname{diag}(B_{r_0,r_1},\ldots,B_{r_{s-1},r_s}).
\]

Because the blocks are kept separate,

\[
\det B_{\rm chain}
 =\prod_{e}\det B_e
 =2^{\#E}\,6^{\sum_e m_e n_{e+1}}.
\]

Thus the (5/6) Farey mass from Note 763 survives exactly at the level of
this chain determinant.  The accompanying checker
`tools/check_farey_two_channel_chain.py` verifies the identity over exact
integers for a finite cusp chain.

## 3. Why this is not yet the proof

The chain complex is an abstract integral carrier.  The missing embedding
must supply a filtered morphism

\[
B_{\rm chain}\longrightarrow
\text{(primitive Hermite/Fitting complex)}
\]

with the following properties:

1. each of the two diagonal edge factors maps to its own Kummer channel;
2. the map is saturated at every finite place, so the determinant product is
   not divided by a common CRT factor;
3. the Airy/Yoneda upper-right class from Note 911 couples this chain to the
   exponential residual without identifying the two diagonal channels; and
4. the complex realization uses the same ordered residual line as the
   two-radius exceptional-intersection section.

The ordinary double-ideal CRT fails condition 2: it retains only the common
finite-prime part.  Therefore this block construction is the correct
algebraic target, but not a claim that the required embedding has already
been constructed.

## 4. Effect on the global route

Once the saturated embedding is proved, the chain contributes

\[
\left(\frac56+o(1)\right)
\sum_{r\in F_H(\epsilon)}mn\log 6
\]

to the finite-place side while the Newton transform remains unimodular.  This
is precisely the amount needed to offset the filtered quotient degree in the
two-radius estimate.  The remaining analytic step is still the expanding
outer-domain bound from Notes 907--908; the present note removes the separate
integral/CRT loss from that step.
