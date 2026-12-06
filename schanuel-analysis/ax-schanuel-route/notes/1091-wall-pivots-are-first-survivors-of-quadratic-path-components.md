# Wall pivots are first survivors of quadratic path components

Status: this note replaces “smallest unused deficit” by actual boundary
coordinates.  It proves the raw toric source labels, records the exact
residual pivots through page three, and explains the path

\[
 (J-3,3),\ (J-1,5),\ (J,6).
\]

The quadratic relation gives a general candidate component and its first
vertex after `q=B`.  The remaining issue is whether this vertex lies in the
initial module of the old-row image.  Smith memory and the unique PHF top
pole do not by themselves determine that initial module.

## 1. Actual row regions and audited pivots

Put

\[
 B=s^2+3s+1,\qquad J=B+s,\qquad D=2s+1.          \tag{1}
\]

The three row regions are

\[
\begin{array}{c|c|c}
&q&d\\ \hline
\text{lower}&0\le q<B&0\le d<R,\\
\text{old boundary}&B\le q<J&2\le d<R,\\
\text{current}&q=J&2\le d\le D.
\end{array}                                      \tag{2}
\]

At Stirling level `m` let `n=s-m`.  For `s>=2` and the audited distances
`n<=3`, the shell pivots split as

\[
 T_{n,j}=(J-j,n+2-j),\qquad0\le j<n,             \tag{3}
\]

\[
 H_{n,b}=(J-(n-1)-b,2+b),\qquad
 0\le b<\left\lceil\frac n2\right\rceil.         \tag{4}
\]

The first family is the full-triangle shell and the second is the
half-staircase shell.  These are pivots of boundary relations after lower
lifting, not raw source monomials.

The exact audited lists are

\[
\begin{array}{c|c|l}
s&n&\text{boundary pivots}\\ \hline
2&2&(J,4),(J-1,3),(J-1,2),\\
3&3&(J,5),(J-1,4),(J-2,3),(J-2,2),(J-3,3),\\
3&2&(J,4),(J-1,3),(J-1,2),\\
3&1&(J,3),(J,2).
\end{array}                                      \tag{5}
\]

For `s=3,n=3` their source pivots in the fixed modular RREF chart are

\[
 (1,3,0,0),(1,2,0,0),(1,1,0,0),
 (1,1,0,1),(1,0,0,1),                           \tag{6}
\]

where a source label is `(u,a,r,v)`.  These source pivots are chart
dependent; (3)--(4) are the useful boundary coordinates.

## 2. Canonical source labels of a wall monomial

Use the toric variables

\[
 T=t,\qquad X=tw,\qquad Y=tw^2,\qquad X^2=TY.   \tag{7}
\]

For the degree-`n` half-shell monomial set

\[
 M_{n,b}=Q^aP^b\rho,\qquad a=n-1-2b.            \tag{8}
\]

Its initial expansion is

\[
 \overline M_{n,b}
 =(X+Y)^a(TY)^bX
 =\sum_{r=0}^a {a\choose r}
 T^bX^{a-r+1}Y^{b+r}.                           \tag{9}
\]

At source node `u` every summand has the actual coefficient-row label

\[
 q=u+n,\qquad d=n+r,\qquad0\le r\le a.          \tag{10}
\]

The terminal toric normal term `r=a` has

\[
 (q,d)=(u+n,2n-1-2b).                           \tag{11}
\]

The carrier `rho` is an adjacent-chain difference between the
`B_(D,0)` and `B_(D-1,0)` units, not one saturated type.  Thus the
canonical source data are `u`, (9), and those two chain carriers.  A single
`type` exists only after choosing an RREF chart, as in (6).

Equations (10)--(11) are raw coefficient labels, while (4) is a boundary
relation pivot after lower lifting.  They need not agree.  For example,
`n=3,b=0` has raw terminal deficit five but audited half pivot
`(J-2,2)`.  The bridge between them is precisely the relative old-image
calculation in `WI`.

## 3. The exact three-point path

For `s=3,n=3,b=1` one has `a=0`, and the raw minimum deficit happens to
agree with (4).  The normalized boundary relation is exactly supported on

\[
 (J-3,3),\qquad(J-1,5),\qquad(J,6),             \tag{12}
\]

with coefficients

\[
 1,\quad-3,\quad-2.                             \tag{13}
\]

This is the boundary form of

\[
 x^2+3x-2Z=0.                                   \tag{14}
\]

The absent point `(J-2,4)` is the one-step term removed by the correction
`P=Z-\tfrac32x=\tfrac12x^2`.  The checker now prints complete supports and
coefficients:

```text
python tools/check-residual-kernel-shell-labels.py 3
```

## 4. General quadratic component

Start at the formal half pivot

\[
 q_0=J-(n-1)-b,\qquad d_0=2+b.                  \tag{15}
\]

The quadratic lift has edges

\[
 (q,d)\longrightarrow(q+2,d+2)\quad[-3],
\qquad
 (q,d)\longrightarrow(q+3,d+3)\quad[-2].        \tag{16}
\]

After at most `b` lifts every possible vertex lies in

\[
 \mathcal P_{n,b}=
 \{(q_0+2\ell+r,d_0+2\ell+r):
 0\le\ell\le b,\ 0\le r\le\ell\}.               \tag{17}
\]

At depth `ell` the telescoped coefficients are proportional to

\[
 -{\ell\choose r}3^{\ell-r}2^r.                \tag{18}
\]

For `b=1` this is exactly (12)--(13).  Each fixed toric fiber inside (17)
is one path by Note 1092; the union over depths is the triangular quadratic
component.

Its farthest `q` coordinate is

\[
 q_{\max}=q_0+3b=J-(n-1)+2b=J-a\le J.           \tag{19}
\]

It reaches the current line precisely when `a=0`, as in the three-point
example.

## 5. First candidate after the lower wall

Formula (4) cannot remain the pivot formula on every page.  For
`n=5,b=2` it gives `q_0=B-1`, which lies in the lower rectangle.  The
component (17), not its root, is invariant.

The first depth which can meet `q>=B` is

\[
 \ell_0=\max\left(
 0,\left\lceil\frac{B-q_0}{2}\right\rceil\right).                \tag{20}
\]

The lexicographically first candidate boundary vertex is

\[
 \boxed{p_{n,b}=(q_0+2\ell_0,d_0+2\ell_0).}      \tag{21}
\]

For all audited `n<=3`, `ell_0=0` and (21) is (4).  For
`n=5,b=2` it predicts `(B+1,6)` instead of the illegal lower label
`(B-1,4)`.  This remains a candidate: old-image elimination could replace
it by a later vertex.

## 6. The required inequality is about an initial module

Let

\[
 \partial_{\rm old}:C_1^{\rm old}\longrightarrow C_0
\]

be the transpose map of the lower rectangle and earlier boundary layers.
In the wall order of (21), the needed statement is

\[
 \boxed{
 e_{p_{n,b}}\notin
 \operatorname {in}(\operatorname {im}\partial_{\rm old})
 +\operatorname {in}(T_n).}                    \tag{22}
\]

The support identities

\[
 q=i+j+\varepsilon-a,\qquad
 i\ge j+v,\qquad0\le u<B                        \tag{23}
\]

imply the toric cone `q-u>=ceil(d/2)` and prove that (17) never crosses
`q>J`.  They do not prove (22): combinations of old rows may cancel their
earlier vertices and lead at `p_(n,b)`.  This is exactly the warning of
Note 1092.

## 7. Why the present PHF/Smith theorem is insufficient

The maximum Smith exponent `B` controls the tail of the lower local module,
and PHF identifies the unique top inverse-pole type.  Neither theorem
describes

\[
 \operatorname {in}(\operatorname {im}\partial_{\rm old})        \tag{24}
\]

in the wall order.  A combination of shorter Smith strings could still
lead at (21).  Hence maximum exponent plus unique top pole does not imply
(22).

The sufficient strengthening is:

> **Pointed Smith-initial lemma.**  In the PHF-compatible saturated chart,
> the lower-plus-old initial module consists of the Smith strings ending
> strictly before the selected vertices (21); no string has a terminal
> initial monomial in a half-shell component.

This lemma would prove wall injection, but it is strictly stronger than the
currently proved scalar memory and total-length statements.

## 8. Exact conclusion

The labels now made explicit are:

* raw source labels, including `u` and the chain carrier: (9)--(11);
* audited boundary pivots: (3)--(6);
* the `s=3` lifted path and coefficients: (12)--(13);
* the general quadratic component: (17);
* the first candidate after `q=B`: (20)--(21).

The remaining problem is the initial-module exclusion (22), not a support
inequality alone.  A proof must refine PHF/Smith to the pointed initial
module or compute an equivalent wall Schur complement.
