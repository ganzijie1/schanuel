# The stable endpoint chart is annihilated by the rational anchor

## 1. Exact anchor evaluation

Under the hypothetical algebraicity of
`alpha=log(2)log(3)`, Note 1284 identifies a positive endpoint type
`(u,a,r,v)` with the number-field polynomial

\[
 C^+_{u,a,r,v}=X_1^{L-a}(X_1X_2-\alpha)^r
       (Y_1/2-1)^u(Y_2/3-1)^v,                    \tag{1.1}
\]

up to a nonzero scalar.  Its reflected negative endpoint column is obtained
by interchanging the two coordinates.  At the common rational anchor

\[
                         o=(0,0,1,1),              \tag{1.2}
\]

one has

\[
 C^+_{u,a,r,v}(o)=0\quad\hbox{if }a<L,             \tag{1.3}
\]

and the identical statement holds for the negative column.  If `a=L`, the
remaining value is the explicit nonzero quantity

\[
 (-\alpha)^r(-1/2)^u(-2/3)^v.                     \tag{1.4}
\]

Thus the anchor sees exactly the outer face `a=L` and annihilates every
strictly interior endpoint type.

## 2. Stable pages have no anchor face

Every clean-page endpoint type satisfies

\[
                         a\le D=2s+1.              \tag{2.1}
\]

The stable local symbol embeds in the global Newton width only when

\[
                         L\ge \left\lceil\frac{s(s+3)}2\right\rceil. \tag{2.2}
\]

For every `s>=3`, the right side of (2.2) is strictly larger than `2s+1`.
Consequently `a<L` for every stable endpoint type, and (1.3) proves

\[
 \boxed{P(o)=0\quad\hbox{for every polynomial in the stable endpoint chart}.} \tag{2.3}
\]

This is stronger than saying that a selected RGL kernel happens to have
zero anchor: the anchor functional vanishes on the entire stable local
source space.

## 3. Consequence for the two completion routes

The height compression of Note 1286 makes the stable regime compatible
with Philippon's defect-one exponent, but exact stable RGL relations still
have value zero at the original point.  They must be converted into a
different family of nonzero small auxiliary values before Philippon's
criterion applies.

The direct Jensen/Schwarz route instead needs `P(o) != 0`.  By (1.4), it
must retain endpoint types with `a=L`, hence necessarily

\[
                         L\le2s+1.                 \tag{3.1}
\]

This is precisely the nonstable two-parameter regime.  Therefore the two
outstanding tasks are genuinely different:

* stable `L=Theta(s^2)`: construct nonzero small values with a strict
  Philippon surplus;
* critical `L=Theta(s)`: prove the reflected two-parameter normality and
  anchor separation needed by the Jensen route.

Neither task can be substituted for the other by merely reusing the stable
RGL kernel.

## 4. New finite evidence in the critical regime

The parameterized checker

```text
python tools/check-general-endpoint-reflection-blocks.py 5 4 10 11
```

proves, for each displayed pair separately, that both reflection parity
blocks gain `2s=10` ranks modulo `1000003`, hence exhibit nonzero rational
maximal minors.  The degrees `4` and `10` are the first and last overlap
widths for page five, while `11` is the first separated width.  This is
finite evidence for the critical two-parameter theorem, not an
interpolation in `s` or `L`.
