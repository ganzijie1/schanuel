# The rational chart controls every sparse obstruction sector

The rational correction needed at the end of the Hermite--Koszul
contraction is onto the complete obstruction board, including its parity
gaps.  This is stronger than the consecutive-row theorem of Note 1210 and
has a short two-case proof.

## 1. Sector decomposition

Put `D=2s+1` and `B=s^2+3s+1`.  A rational source column of type `(a,r,0)`
at source `u` contributes to a row `(Q,d)` only in the sector

\[
                         \gamma=d-Q=a-u.          \tag{1}
\]

After clearing the harmless denominator, its coefficient polynomial is

\[
 F_{a,r}(z)=z^{a+r}(2+z)^r(1+z)^{D-a}.          \tag{2}
\]

At fixed `gamma`, the source condition is

\[
                         0\le a-\gamma<B.         \tag{3}
\]

Let `F_(s,v)` be the union of all obstruction blocks `E_k` from Note 1271.
We prove that the rational restriction to `F_(s,v)` has full row rank in
every sector (1), hence is onto the whole board.

## 2. Sectors contained below the chart degree

Fix a sector and suppose all its selected deficits satisfy `d<=D`.  For
every selected row `(Q,d)`, choose the rational spine column

\[
                         (u,a,r)=(Q,d,0).          \tag{4}
\]

It is an honest source column because `0<=Q<B`, and (1) is automatic.
On the selected sector rows, ordered by increasing deficit, these columns
have matrix

\[
                         [z^{d_i}]z^{d_j}(1+z)^{D-d_j}.       \tag{5}
\]

The entry is zero for `d_i<d_j` and is one for `d_i=d_j`.
Thus (5) is triangular with diagonal one.  No consecutiveness assumption
on the set of deficits is needed.

## 3. Every sector reaching above `D` has the full chart available

Write `q=s-v`, `h=2q+1`, and

\[
 G={s(s+1)-q(q-1)\over2},\qquad Q_0=B-2G
   =D+q(q-1).                                      \tag{6}
\]

A board row at stage `k` has

\[
 Q=Q_0+2(k-1)+\epsilon,qquad
 d=2v+\delta,qquad0\le\delta<2\min(k,h).         \tag{7}
\]

If `d>D`, then `delta>=2q+2`; hence `q>=1` and

\[
 k\ge\left\lceil{\delta+1\over2}\right\rceil.
\]

Using (6)--(7),

\[
 Q-d=q^2+q-1+2k-\delta+\epsilon\ge2.             \tag{8}
\]

Consequently `gamma=d-Q<=-2`.  Also, since every board row has `Q<B`,

\[
                         d\le B-1+\gamma.          \tag{9}
\]

If the sector contains a row with `d>D`, equations (8)--(9) show that
every active rational chart type `2<=a<=D` or arm type is allowed by (3):
the lower cut is below `2`, while the upper cut is above `D`.

Note 1079 proves that the full closed rational chart is a unimodular basis
of the polynomials of degrees `0,...,4s+1`.  Its two deleted anchors have
degrees zero and one, while every active column is divisible by `z^2`.
Therefore the `4s` active columns form a basis of

\[
                         z^2\mathbf Q[z]_{\le4s-1}.             \tag{10}
\]

Every obstruction deficit lies between `2` and `4s+1`.  Hence the complete
coefficient matrix of (10), on rows `2,...,4s+1`, is invertible.  Any
subset of its rows is independent, including the sparse deficit set in
the present sector.

## 4. Rational sparse-sector theorem

Sections 2 and 3 cover every sector and prove

\[
 \boxed{
  \operatorname{res}_{F_{s,v}}(V_0)
  =\mathbf Q^{F_{s,v}}.}                         \tag{11}
\]

Moreover the proof is constructive: low sectors use the unit spine minor
(5), and high sectors use the unimodular active-chart inverse (10).
Thus arbitrary prescribed values on all obstruction blocks, including
zeros on every earlier block, have a rational preimage.

This closes the interval/Hall part left open in Notes 1270--1271.  The
remaining step toward local `beta_k` surjectivity is now purely the exact
Hermite--Koszul assembly: propagate the desired packet to the terminal
pure-`a` state, apply (11), and reverse the split homotopy without crossing
the finite source wall.

## 5. Verification

```text
python tools/check-obstruction-rational-sector-surjectivity.py \
  1 2 3 4 5 6 7 8 9 10 12 15 20 --prime 1000003
```

The checker builds every actual sparse sector from (2), verifies the
source cuts (3), and checks full row rank.  This finite audit is independent
of the all-order proof in Sections 2--3.
