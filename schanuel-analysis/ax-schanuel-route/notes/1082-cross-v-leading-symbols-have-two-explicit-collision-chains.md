# Cross-v leading symbols have two explicit collision chains

Status: the proposed assertion that distinct Hermite blocks have distinct
first symbols is false.  This note classifies every cross-`v` collision on
the closed saturated chart.  There are exactly two families: the upper and
lower horizontal arms, together with the last two diagonal cells, collapse
onto the two top deficit rows.  The smallest collision already occurs on
page `s=1`.  Consequently the remaining `Phi_n` statement must first
quotient two explicit chain relations; raw leading-symbol triangularity
cannot prove it.

## 1. The first-symbol map

Fix page `s` and a Hermite block `v`.  Put

\[
 N_v=2(s-v)+1.
\]

For a chart type `(a,r,v)`, its initial Taylor order is

\[
 J=a+r=2j+\varepsilon.
\]

At the first Hermite occurrence one has `ell=v`, hence `i=j+v`.  The
formulae of Note 1081 give

\[
 q=i+j+\varepsilon-a=r+v,
 \qquad d=J+2v=a+r+2v.                          \tag{1}
\]

Define the raw first-symbol map

\[
 \sigma(a,r,v)=(r+v,a+r+2v).                   \tag{2}
\]

All its coefficients are nonzero: the chart initial coefficient is `2^r`
and the first coefficient of `(e^y-1)^v` is one.

## 2. Complete collision criterion

Suppose `v'=v+h`.  Equality of the two coordinates in (2) gives

\[
 r'=r-h,
 \qquad a'=a-h.                                \tag{3}
\]

Equivalently, when moving from block `v` to the earlier block `v-h`, a
collision is possible precisely along

\[
 \boxed{(a,r,v)\longmapsto(a+h,r+h,v-h).}       \tag{4}
\]

This is an if and only if, before imposing membership in the closed chart.
Insert the three parts of that chart.

* A diagonal cell `(a,0,v)` can collide with an earlier block only if its
  image `(a+h,h,v-h)` is one of the two arm cells there.  Since the earlier
  block has size `N_v+2h`, this happens exactly for

  \[
  a=N_v\quad\hbox{or}\quad a=N_v-1.             \tag{5}
  \]

* An upper-arm cell `(N_v-r,r,v)` maps under (4) to

  \[
  (N_v-r+h,r+h,v-h),
  \]

  which is the upper-arm cell of index `r+h` in the earlier block.

* A lower-arm cell `(N_v-r-1,r,v)` maps to the lower-arm cell of index
  `r+h`.

Every other diagonal cell has `r=0`, so equality of the first coordinate
`q=r+v` already forces the same `v`; it has no cross-block collision.
This proves that (5) and the two arm chains are the complete list.

## 3. The two chains collapse to the top deficit rows

Fix `q` with `0<=q<=s`.  In every block `v=0,...,q`, take `r=q-v`.
For `v=q` use the terminal diagonal cell, and for `v<q` use the
corresponding arm cell.  On the upper branch,

\[
 a=N_v-r,qquad
 \sigma(a,r,v)=(q,2s+1).                       \tag{6}
\]

On the lower branch,

\[
 a=N_v-r-1,qquad
 \sigma(a,r,v)=(q,2s).                         \tag{7}
\]

Thus each of the `q+1` upper cells has the same first row `(q,2s+1)`, and
each of the `q+1` lower cells has the same first row `(q,2s)`.  Their
leading coefficients, in increasing `r`, are

\[
 1,2,2^2,\ldots,2^q.                           \tag{8}
\]

The raw leading matrix on these cells therefore has rank two, not
`2(q+1)`.  A convenient basis of its kernel is given by the adjacent chain
relations

\[
 E_{v-1,r+1}-2E_{v,r}qquad(r+v=q),             \tag{9}
\]

separately on the upper and lower branches.  These are the leading-symbol
versions of the filtered arm syzygies in Note 1079.

## 4. Smallest explicit collision

Take `s=1`.  The block `v=1` has `N_1=1`, and the block `v=0` has
`N_0=3`.  The two types

\[
 (a,r,v)=(0,0,1),\qquad(1,1,0)                 \tag{10}
\]

both have

\[
 \sigma=(1,2).                                  \tag{11}
\]

This can be seen without any index abstraction.  With `x=tw`, their source
functions begin

\[
 F_{0,0,1}=e^{x^2/t}-1
 ={x^2\over t}+{x^4\over2t^2}+\cdots,          \tag{12}
\]

\[
 F_{1,1,0}=t^{-1}{x^2(x+2)\over1+x}
 ={2x^2-x^3+x^4-\cdots\over t}.                \tag{13}
\]

Both first terms lie in `(q,d)=(1,2)`, with coefficients one and two.
Their chain difference cancels that row:

\[
 F_{1,1,0}-2F_{0,0,1}
 =-{x^3\over t}+{x^4\over t}-{x^4\over t^2}+\cdots. \tag{14}
\]

Its next symbol is `(q,d)=(2,3)`, with coefficient `-1`.  The second pair

\[
 (1,0,1),\qquad(2,1,0)                         \tag{15}
\]

similarly collides at `(q,d)=(1,3)`; after subtracting twice the first
column, its next symbol is `(2,4)` with coefficient `-1`.

Hence `s=1` is the minimal page and (10) is a minimal explicit
counterexample to distinct cross-`v` first symbols.

## 5. Corrected no-backflow target

The collision does not disprove the desired final rank.  It disproves only
the proposed proof by raw first-symbol injectivity.  A viable statement is:

> First quotient the source-symbol module by the two chain families (9).
> Order the next surviving symbols of those chain differences together with
> the nonterminal diagonal symbols.  The induced map to the lower-row
> quotient is triangular and has no cross-`v` backflow.

Formula (14) shows why this corrected assertion is genuinely stronger than
the old one: after the common leading term is removed, two terms with the
same radial degree `q=2` but different deficits occur.  One must specify a
secondary deficit order and then prove uniformly that later chain
differences cannot enter an already used row.  The equations
`q=i+j+epsilon-a` and `i>=j+v` alone do not provide that proof.

Accordingly, the map `Phi_n` in Note 1079 cannot be injective on the raw
local endpoint generators.  It may become an isomorphism only after (9) is
built into its presentation.  This two-chain quotient, followed by a
next-symbol triangularity theorem, is the precise remaining all-page task.

## 6. Verification

Run

```text
python tools/check-cross-v-leading-collisions.py
```

It enumerates the closed chart through page twelve and asserts that the
only cross-`v` collision rows are `(q,2s)` and `(q,2s+1)`, each containing
exactly the `q+1` cells described in (6)--(7).  The classification itself
is proved for all `s` by (3)--(7); the enumeration is a guard against index
and endpoint errors.
