# Conditional on kernel nesting, one endpoint logarithm proves every deficit-two coloop

> **Status.**  The argument below is a uniform implication, not yet an
> unconditional theorem.  Its hypothesis is the all-order nesting
> `K_(m+1) subset K_m`.  Note 1084 verifies that nesting only in the audited
> finite charts; it does not prove it for arbitrary pages.  No use of the
> conclusion below may silently promote that computation to a theorem.

## 1. Exact deficit-two symbol

For every stable saturated chart (`s>=2`), the only chart columns with a
nonzero `w^2` coefficient are

\[
 \begin{array}{c|c}
 c&G_{2,c}(t)=[w^2]g_c(t,w)\\ \hline
 (2,0,0)&1\\
 (1,0,0)&-t\\
 (0,0,1)&t.
 \end{array}                                                  \tag{1}
\]

This follows directly from `d-k=a+ell>=0` and the closed chart of Note
1079.  At `s=1` the chart also retains `(1,1,0)`, whose entry is `2t`; it
is an additional equivalent degree-one column and causes no higher
`t`-degree.  Thus on every page

\[
 \boxed{\deg_t G_{2,*}\le1.}                                 \tag{2}
\]

## 2. The last live raw row

At Stirling level `m`, before source normalization, the entry in row
`(q,2)` and source node `u` is

\[
 \sum_{0\le h\le m}b_h(u)[t^{q-u-h}]G_{2,*}(t).              \tag{3}
\]

Put `q=B+m`.  Since `u<=B-1`, the exponent in (3) is at least one.  By
(2), equality is possible only for

\[
 u=B-1,\qquad h=m,\qquad q-u-h=1.                            \tag{4}
\]

Consequently the row is supported at the last source node and equals

\[
 b_m(B-1)(-e_{(1,0,0)}+e_{(0,0,1)})                         \tag{5}
\]

there (with the harmless extra `2e_(1,1,0)` component on page one).
Moreover, if `q>B+m`, then `q-u-h>=2`, so

\[
 \boxed{C_m(q,2)=0\quad(q>B+m).}                             \tag{6}
\]

The actual normalized matrix is `\widehat C_m=C_mQ_m^{-1}`.  The right
multiplication can spread (5) to earlier source nodes, but it is
invertible and therefore leaves the left relation kernel unchanged:

\[
 \ker(\widehat C_m^T)=\ker(C_m^T).                           \tag{7}
\]

For the induction below we nevertheless work with the normalized matrix,
because its lower rectangle is the common matrix `P` at every level.

## 3. One closed endpoint logarithm on every level

Define the source vector

\[
 \boxed{
 y_0=\sum_{v=1}^{s}{(-1)^{v+1}\over v}
 e_{B-1,0,0,v}.}                                             \tag{8}
\]

Its generating function is the truncated logarithm

\[
 \sum_{v=1}^{s}{(-1)^{v+1}\over v}(e^{tw^2}-1)^v
 =tw^2+O((tw^2)^{s+1}).                                     \tag{9}
\]

The error has local `t`-degree at least `s+1` and deficit at least
`2s+2`.  At `h=0` it first reaches the current wall `q=J=B+s`, but its
deficit exceeds the retained cutoff `D=2s+1`; for `h>0` it has `q>J`.
Thus it misses the complete actual Ferrers boundary at every Stirling
level.  The first total source degree of `y_0` is `B`, so it also misses
the common lower rectangle:

\[
 Py_0=0.                                                      \tag{10}
\]

The main term of (9), including the normalized Stirling tail, gives the
exact all-level identity

\[
 \boxed{
 \widehat C_my_0=
 \sum_{h=0}^{m}b_h(B-1)e_{(B+h,2)}.}                         \tag{11}
\]

There are no suppressed higher-deficit actual-boundary terms in (11).
This is the point at which using the complete Ferrers cutoff, rather than
an informal rectangular wall, is essential.

## 4. Conditional nested-kernel induction

Let `K_m` be the boundary part of the left relation space of
`[P;\widehat C_m]`.  Assume the all-order level-nesting statement

\[
 K_m\subseteq K_h\qquad(0\le h<m).                           \tag{12}
\]

Under (12), we prove simultaneously for all pages and all levels,

\[
 \boxed{
 \lambda_{(B+m,2)}=0\quad\text{for every }\lambda\in K_m.}   \tag{13}
\]

For `m=0`, take a full relation `(\mu,\lambda)` with
`\mu P+\lambda\widehat C_0=0` and pair it with `y_0`.  Equations
(10)--(11) give

\[
 0=(\mu P+\lambda\widehat C_0)y_0
   =b_0(B-1)\lambda_{(B,2)}
   =\lambda_{(B,2)}.                                        \tag{14}
\]

Assume (13) for all levels below `m`, and take `\lambda\in K_m`.  By
(12), `\lambda\in K_h` for every `h<m`, so the induction hypotheses give

\[
 \lambda_{(B+h,2)}=0\qquad(0\le h<m).                       \tag{15}
\]

Pairing a full lift of `\lambda` with `y_0` and using (10)--(11) now
leaves only the last term:

\[
 0=b_m(B-1)\lambda_{(B+m,2)}.                               \tag{16}
\]

In characteristic zero,

\[
 b_m(B-1)=
 { (B-1)!\,S(B-1+m,B-1)\over(B-1+m)!}>0,                   \tag{17}
\]

so (16) proves (13).  This closes the induction without constructing a
new source vector at each level, conditional on (12).  The actual row mask
does not by itself let one restrict a level-`m` relation to level `h`:
proving precisely that passage is the missing all-order content of (12).

## 5. Consequences and the optional isolated probe

Let `Z_m` have rows representing `K_m/K_{m+1}` and put
`r_m=(B+m,2)`.  Conditional equation (13) immediately gives

\[
 \boxed{Z_m[:,r_m]=0}                                       \tag{18}
\]

on every page.  Hence, if all-order kernel nesting is proved, the pointed
deficit-two endpoint leakage vanishes literally, before any
preceding-prefix elimination.

If an isolated inverse-system probe is desired, (13) is equivalent by
finite-dimensional duality to the existence of `y_m\in\ker P` such that

\[
 (\widehat C_my_m)_{r_m}=1,
 \qquad
 (\widehat C_my_m)_r=0\quad(r\ne r_m).                      \tag{19}
\]

One may obtain it by ordinary row-space back-substitution from (11) and
the already isolated lower-level coordinates.  The proof of (18) does
not require a closed coefficient formula for this optional `y_m`; the
single explicit logarithm (8), the nesting hypothesis (12), and the
nonzero scalar (17) prove the conditional all-order statement.

## 6. Scope

The conditional implication settles exactly the first possible
endpoint-root shell column, `d=2`.  It does not propagate by itself to
fixed layers `d>2`:
those layers contain higher `t`-degree symbols and require the
cross-layer successor/horizontal-saturation mechanism isolated in Note
1128.  The finite checker verifies both the nesting hypothesis and
(13)--(18) in its displayed range, but remains finite evidence.  An
unconditional proof still needs either an all-order proof of (12), or a
same-level family of probes that isolates `r_m` without comparing kernels.
