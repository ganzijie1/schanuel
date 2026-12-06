# The cross kernel has a strictly negative tail density and survives shifts

Put
\[
 r_1=\frac13,\qquad r_2=\frac23,\qquad r_4=\frac12,
 \qquad q_r(d)=1-r^{-d}.
\]
For `d>0`, the rational part of the normalized off-diagonal moment satisfies
\[
 J_r(i,i+d)-\frac{q_r(d)}d\operatorname {Li}_1(r)
 =\sum_{m>i}\frac{r^m}{m(m+d)}.
\]
Indeed, if `T_i(r)=sum_{m>i}r^m/m`, then
\[
 \frac{T_i(r)-r^{-d}T_{i+d}(r)}d
 =\sum_{m>i}\frac{r^m}{m(m+d)}.
\]
The logarithmic terms in the three-sheet cross combination cancel because
\[
 \operatorname {Li}_1(1/3)-\operatorname {Li}_1(2/3)
 +\operatorname {Li}_1(1/2)=0.
\]
Consequently
\[
 K(i,i+d)=\sum_{m>i}\frac{W_d(m)}{m(m+d)},
\]
where
\[
 W_d(m)=q_{r_2}(d)q_{r_4}(d)r_1^m
 -q_{r_1}(d)q_{r_4}(d)r_2^m
 +q_{r_1}(d)q_{r_2}(d)r_4^m.
\]

## Strict sign of the density

All three `q_r(d)` are negative. Dividing by their product shows that
`W_d(m)<0` is equivalent to
\[
 F_{m,d}(2/3)>F_{m,d}(1/2)+F_{m,d}(1/3),\qquad
 F_{m,d}(x)=\frac{x^{m+d}}{1-x^d}.
\]
For fixed `d`, both ratios on the right divided by `F(2/3)` decrease
strictly with `m`, so it is enough to take `m=1`. Direct calculation proves
the claim for `d=1,2,3`. For `d>=4`,
\[
 \frac{F(1/2)}{F(2/3)}
 <2(3/4)^{d+1},\qquad
 \frac{F(1/3)}{F(2/3)}
 <\frac{3}{2^{d+2}},
\]
whose sum is already less than one at `d=4` and then decreases. Hence
\[
 W_d(m)<0\quad(m,d\ge1),
 \qquad K(i,j)<0\quad(i\ne j).
\]
This supplies a genuine signed tail density, not merely numerical signs of
matrix entries.

## Shifted determinant audit

Exact rational elimination was run for every contiguous block
\[
 (K(a+i,b+j))_{0\le i,j<n},
 \quad 2\le n\le8,\quad 0\le a,b\le8.
\]
All 567 determinants are nonzero. Thus the full-rank behavior from Note 2259
survives the row/column shifts required by a first Ferrers-style construction.
This remains finite evidence: entrywise negativity alone does **not** prove
total positivity or nonvanishing in all orders. The next lemma must promote
the separated tail expansion to a sign-regular/Chebyshev statement, or find
a prime-adic leading minor that cannot cancel.

Checker: `tools/check-note2260-shifted-cross-kernel.py`.
