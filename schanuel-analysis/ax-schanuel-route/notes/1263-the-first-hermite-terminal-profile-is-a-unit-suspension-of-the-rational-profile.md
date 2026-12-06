# The first-Hermite terminal profile is a unit suspension of the rational profile

The one-position delay in Note 1261 follows from two exact triangular
identities.

## 1. The two rational charts differ by `z^2`

The chart underlying level `v=1` on page `s` is the unpunctured rational
chart of order `s-1`.  Put

\[
 F^{(j)}_{a,r}(z)
 =z^{a+r}(2+z)^r(1+z)^{2j+1-a}.                    \tag{1}
\]

Its spine types have `0<=a<=2s-1`, and its arm depths satisfy
`1<=r<=s-1`.  The terminally relevant subset of the page-`s` rational
chart is obtained by `a -> a+2`; the unused deepest pair `r=s` is not
needed in the Ferrers minor of Note 1262.

Directly from (1),

\[
 \boxed{F^{(s)}_{a+2,r}(z)=z^2F^{(s-1)}_{a,r}(z).}  \tag{2}
\]

Thus the unpunctured degree interval `0<=d<=4s-3` is carried exactly to
the punctured interval `2<=d<=4s-1`.  The two rational terminal
controllability problems have identical Ferrers minors and identical rank
profile (7) of Note 1262.

## 2. Two-fibre Hermite suspension

Let a rational output supported on the predecessor fibres be

\[
 Y=t^{B-3}P(w)+t^{B-2}Q(w),                         \tag{3}
\]

where `P,Q` use deficits `0,...,4s-3`.  Modulo `t^B`, multiplication by

\[
 e^{tw^2}-1=tw^2+\frac{t^2w^4}{2}+O(t^3)           \tag{4}
\]

gives

\[
 (e^{tw^2}-1)Y
 =t^{B-2}w^2P
 +t^{B-1}\left(w^2Q+\frac{w^4P}{2}\right).         \tag{5}
\]

All higher terms cross the wall `Q=B`.  After the common degree shift by
`w^2`, the map from predecessor coefficients `(P,Q)` to terminal
coefficients is

\[
 \begin{pmatrix}I&0\\ \frac12S_2&I\end{pmatrix},   \tag{6}
\]

where `S_2` raises deficit by two.  It is lower unitriangular and hence an
isomorphism over `Q`.

## 3. Consequence

Use the rational Ferrers construction of Note 1262 on the final `3s`
source positions relative to the predecessor wall `B-2`.  In the original
page these are source positions

\[
                         B-(3s+1),\ldots,B-2.        \tag{7}
\]

The final source `B-1` contributes zero at level `v=1`, explaining the
initial zero in its tail profile.  Equations (2), (5)--(6) prove

\[
 \boxed{\dim T_1(w+1)=\dim T_0(w),\quad0\le w\le3s.} \tag{8}
\]

In particular

\[
                         T_1(3s+1)=\mathcal E_s.     \tag{9}
\]

Together with Note 1262, this proves both single-level **projection**
surjectivities in Note 1261.  It does not kill terminal rows above degree
`4s-1`: imposing that additional support condition leaves rank `8s-6` at
level `v=1`.  The missing two directions are the rank-two high-tail block
isolated in Note 1261.

## 4. Verification

```text
python tools/check-v1-terminal-suspension-isomorphism.py --max-s 12
python tools/check-levelwise-terminal-surjectivity-modp.py 2 3 4
```

The first checker verifies (2) symbolically and determinant one of (6).
The second confirms the complete delayed rank profile in the actual finite
Hermite coefficient matrix.
