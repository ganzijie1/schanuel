# The exact slope-Popov compression removes all `v=0` columns

Notes 1208--1211 give symbolic factors.  They can be assembled into an exact
finite compression which is rank-equivalent to the original attachment but
contains no `v=0` source columns.

## 1. Sector construction

Use

\[
                         \alpha=d-q.                  \tag{1}
\]

For fixed `alpha`, the actual target rows correspond to polynomial degrees

\[
 \mathcal D_\alpha={d:2\le d\le R+1,
                         \ 0\le d-\alpha<B\}.         \tag{2}
\]

A `v=0` chart type `(a,r)` occurs in this sector precisely when its unique
source

\[
                         u=a-\alpha                   \tag{3}
\]

lies in `[0,B-1]`.  Let `P_alpha` be the coefficient matrix of these
polynomials on the rows (2), and choose any full left-kernel matrix

\[
                         Q_\alpha P_\alpha=0.         \tag{4}
\]

The direct sum of the `Q_alpha` is the exact cokernel projection of the
whole `v=0` Toeplitz image, because `v=0` decomposes by `alpha` with no
cross-sector terms.

## 2. Projected `v=1` entries

For a `v=1` column `(u,a,r)`, put `lambda=u-a`.  In sector `alpha` its
Hermite level is

\[
                         n=\alpha+\lambda.            \tag{5}
\]

If `n<1` its entry is zero.  Otherwise its polynomial vector is

\[
 {1\over n!}
 ([z^d]z^{2n}F_{a,r}(z))_{d\in\mathcal D_\alpha}.     \tag{6}
\]

Applying `Q_alpha` to (6), and stacking over all `alpha`, gives the
**slope-Popov compressed matrix**.  Equations (4)--(6) prove that

\[
 \operatorname{rank}[v=0,v=1]-\operatorname{rank}[v=0]
 =\operatorname{rank}(\text{compressed }v=1).         \tag{7}
\]

This is an equality of the actual finite matrices, not a leading-symbol
model.

## 3. Exact missing-chart audits and the all-order interior theorem

The compressed matrix verifies the complete attachment prefix law over
`F_1009` for `s=2,3,4,5`:

\[
 \operatorname{rank}(\text{missing prefix through }U
       \bmod\text{ interior})
 =\min\{2s(U+1),\ s(2s^2-s+3)\}.                     \tag{8}
\]

The compression row counts and interior ranks are

\[
\begin{array}{c|c|c|c}
s&\text{compressed rows}&\text{interior rank}
 &\text{missing quotient rank}\\ \hline
2&106&12&18\\
3&378&48&54\\
4&988&120&124\\
5&2140&240&240.
\end{array}                                           \tag{9}
\]

The interior rank has the closed form

\[
 \boxed{2s(s^2-1)=(2s-2)s(s+1).}                     \tag{10}
\]

More strongly, its source-prefix profile is

\[
 \boxed{
 \operatorname{rank}I_s[0..U]
 =\min\{(2s-2)(U+1),\ (2s-2)s(s+1)\}.}              \tag{11}
\]

This is now an all-order theorem, not an extrapolation from the finite
table.  Notes 1232--1235 construct and identify the actual monic terminal
relations at source `K=s(s+1)`.  Note 1236 selects an explicit square minor
in the first `K` packets.  It is block triangular by the label `h=2u-b`,
and every diagonal block is a reciprocal-factorial Hankel matrix, hence is
nonzero by Note 1106.  The first `K` packets are therefore independent;
the monic terminal relations and their shifts span all later packets.

Thus the interior-spine quotient consists of `2s-2` equal cyclic chains,
each of length `s(s+1)=B-(2s+1)` for every `s>=2`.

## 4. Why this is the correct proof-sized object

The failed leading-level model of Note 1207 discarded the lower-slope
extensions.  The compression (4)--(6) retains every Hermite level and every
Popov correction, but removes the much larger rational base exactly.

The interior part of the all-order program is complete.  For an all-order
proof of the missing-chart formula (8), it is now enough to choose the explicit
signed Ferrers pivots of Note 1210 as the matrices `Q_alpha`.  Then:

1. use the proved interior theorem (11) as the base module;
2. adjoining the unit quadratic-monomial flag of Note 1211 changes only the
   endpoint staircase;
3. Note 1106 supplies nonvanishing and sign for every resulting Hankel
   minor.

The remaining work is to write the endpoint staircase matching in closed
form and show that its conjugate partition is the balanced index multiset of
Note 1201.

## 5. Verification

Run

```text
python tools/check-slope-popov-compressed-attachment.py 2 3 4 5 --prime 1009
```

The checker constructs every sector from the defining polynomial
coefficients, computes an actual left cokernel of `P_alpha`, inserts all
factorial levels (6), and compares every source prefix with (8).
