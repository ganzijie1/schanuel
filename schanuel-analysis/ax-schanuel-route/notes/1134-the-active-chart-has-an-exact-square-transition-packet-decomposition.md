# The active chart has an exact square/transition packet decomposition

## 1. Intrinsic packets

Put `q=s-v`, `n=2q+1`, and remove the two anchor columns
`(0,0,0),(1,0,0)` from the closed chart.  The resulting active chart
`C_s^sharp` has the following disjoint decomposition.  First, for
`0<=j<s`, put

\[
 Q_j=\{(a,r,v):r>0,\ a+2v=s+j\}.                 \tag{1}
\]

The closed arm formulas give

\[
 |Q_j|=2j+1,\qquad
 \left|\coprod_{j=0}^{s-1}Q_j\right|=s^2.        \tag{2}
\]

The first two transition packets are

\[
 A=\{(2q,0,v),(2q,1,v):q=s-v=1,\ldots,s\},       \tag{3}
\]

and

\[
 B=\{(2q+1,0,v):q=s-v=1,\ldots,s\}
 \sqcup\{(0,0,v),(1,0,v):1\le v\le s\}.         \tag{4}
\]

Thus `|A|=2s` and `|B|=3s`.  The remaining packets are

\[
 E_j=\{(2j,0,v),(2j+1,0,v):0\le v<s-j\},
 \quad1\le j<s,                                  \tag{5}
\]

of size `2(s-j)`.  Equations (1), (3), (4), and (5) are pairwise
disjoint and their union is exactly `C_s^sharp`.  In particular the
cumulative dimensions are

\[
 1,4,9,\ldots,s^2,
 s^2+2s,
 s^2+5s,
 s^2+5s+2(s-1),\ldots,2(s+1)^2-2.                \tag{6}
\]

This is a chart identity, not a dimension inferred from the support of an
RREF representative.

## 2. Relation with the finite causal layers

For the canonical finite deficit-two representative, the source layers
`u=s,...,3s` are nested and equal successively to

\[
 Q_0,\quad Q_0\sqcup Q_1,\quad\ldots,\quad
 \coprod Q_j\sqcup A\sqcup B\sqcup E_1\sqcup\cdots. \tag{7}
\]

This equality of **labels**, not merely counts, holds on pages `s=2,3,4`
for both primes `1000003` and `1000033`.  It explains the observed layer
counts

\[
 1,4,9,\ldots,s^2,\quad +2s,\quad +3s,\quad
 +2(s-1),\ldots,+2.                              \tag{8}
\]

The finite observation (7) is evidence that this intrinsic chart
filtration is the correct causal one.  It is not yet an all-page proof
that the finite Hermite solver must select these layers.

## 3. Associated-graded unit minors

The companion transition note proves the valuation-compatible minors for
all `s` over `Z`, rather than only at `t=2`.  In each fixed Hermite block,
the square packet is followed by the remaining arm and Bernstein spine.
The atomic Schur extensions have determinant `-1`; assembling the packets
in (3)--(5) gives unit cumulative minors throughout the transition and the
completed plateau sign `(-1)^s`.

The two-prime `t=2` calculation below is retained as an independent finite
regression test.  The all-order result is the explicit integer packet
argument of `1135-the-d2-transition-to-the-r-minus-two-plateau-is-unimodular.md`.

## 4. Verification

Run

```text
python tools/check-active-transition-packets.py 2 3 4
python tools/check-active-transition-packets.py 2 3 4 --probe
```

The first command checks the intrinsic partition and its candidate minors.
The second additionally recomputes the canonical finite probes over two
primes and checks the exact nested label equality (7).
