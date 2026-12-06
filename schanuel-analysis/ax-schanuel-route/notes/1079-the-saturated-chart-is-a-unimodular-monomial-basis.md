# The saturated chart is a unimodular monomial basis

Status: this note removes the unfiltered greedy-chart ambiguity from the
remaining stable-boundary problem.  For every Hermite block, the
decreasing-`a` chart has a closed form and is integrally equivalent to the
standard monomial basis.  The equivalence is **not filtered in the radial
weight `a`**.  It therefore does not by itself preserve the finite radial
truncations in `TSK(s)`; rather, it identifies exactly where the remaining
two-staircase calculation lives.

## 1. Closed form of the chart

Put

\[
 n=2q+1
\]

and write

\[
 P_{a,r}(p)=(p-1)^{a+r}(p+1)^r p^{n-a}.
\]

The decreasing-`a` saturated chart is

\[
 \mathcal C_n={(a,0):0\le a\le n\}
 \sqcup
 \{(n-r,r),(n-r-1,r):1\le r\le q\}.             \tag{1}
\]

It has

\[
 (n+1)+2q=2n
\]

elements, as required.

## 2. The first block is the Bernstein basis

For `r=0`,

\[
 P_{a,0}(p)=(p-1)^a p^{n-a},\qquad 0\le a\le n. \tag{2}
\]

In decreasing `a` order these are unitriangular against
`1,p,...,p^n` (up to reversing the degree order).  Hence they form a
`Z`-basis of the integer polynomials of degree at most `n` whose leading
Newton transformation is unimodular.

## 3. Every additional pair has determinant minus one

For `1<=r<=q`, the two additional chart polynomials are

\[
 D_r^+=(p-1)^n\{p(p+1)\}^r,\qquad
 D_r^-=(p-1)^{n-1}p\{p(p+1)\}^r.                \tag{3}
\]

Both have degree `n+2r`.  Their two leading coefficient vectors, in the
ordered degrees `n+2r-1,n+2r`, are

\[
 (r-n,1),\qquad (r-n+1,1).                     \tag{4}
\]

Consequently

\[
 \det\begin{pmatrix}r-n&1\\r-n+1&1\end{pmatrix}=-1. \tag{5}
\]

After the pairs with smaller `r` have been eliminated, (5) pivots exactly
the two new degrees `n+2r-1,n+2r`.  Induction on `r` proves

\[
 \boxed{\operatorname{span}_{\mathbb Z}\{P_{a,r}:(a,r)\in\mathcal C_n\}
        =\mathbb Z[p]_{\le 2n-1}}.              \tag{6}
\]

Moreover the change-of-basis determinant is `+1` or `-1`.  In particular it
is invertible in every characteristic, not merely over `Q`.

## 4. Identification with the greedy construction

The greedy algorithm scans admissible pairs in decreasing `a`, then increasing
`r`.  Here is a filtration-safe proof that its choices are (1).  For an
integer `A`, let

\[
 V_A=\operatorname {span}_{\mathbb Q}
 \{P_{a,r}:a\ge A\}.                            \tag{7}
\]

Every member is divisible by `(p-1)^A`.  The `r=0` members with `a>=A`
are a triangular basis of all multiples of `(p-1)^A` of degree at most
`n`.  Induct on `r`.  Whenever both `a=n-r,n-r-1` are at least `A`, their
leading determinant (5) adds the next two degrees.  After those two degrees
are removed from any other `P_(a,r)`, the remainder is divisible by
`(p-1)^A` and has degree at most `n+2r-2`, hence belongs to the space filled
at the preceding stage.  If only `a=n-r=A` remains, its monic leading term
adds the sole final degree.  Consequently

\[
 \mathcal C_n\cap\{a\ge A\}
 \quad\hbox{is a basis of }V_A                 \tag{8}
\]

for every `A`.  Equation (8) says precisely that scanning by decreasing `a`
selects (1), and also proves the saturation property: every rejected column
of weight `a` is a combination of chart columns of weights at least `a`.

## 5. What Pascal elimination does and does not prove

In the page-`s`, Hermite-`v` block one has

\[
 n=2(s-v)+1.
\]

If the radial weights are forgotten, applying (6) independently in every
`v` block replaces the chart polynomials by

\[
 1,p,\ldots,p^{4(s-v)+1}.                       \tag{9}
\]

But an actual Rees column is `t^{-a}P_(a,r)(p)`, not merely
`P_(a,r)(p)`.  The transformation (6) mixes several values of `a`.
After the factors `t^{-a}` are restored, its constant integer coefficients
become coefficients containing powers `t^(a_b-a)`.  Thus it is triangular
over `Z[[t]]` by (8), but it is not degree zero for the radial filtration.
At a finite radial wall these powers shift source nodes and can change the
rank of a truncated boundary matrix.

This is exactly the warning in Note 1072, now with an explicit closed chart.
Consequently direct unweighted Pascal elimination does **not** prove
`TSK(s)`.  What it does prove is:

* no ordinary chart minor or bad characteristic can cause the missing rank;
* every rejected-column reduction uses only nonnegative radial shifts;
* `TSK(s)` is equivalent to tracking those shifts through the filtered
  Pascal elimination and proving that its residual cells are
  `T_n sqcup H_n`.

The Newton and confluent-Vandermonde factors were already proved nonzero in
Note 1078.  The remaining issue is the zero pattern caused jointly by the
radial-deficit truncation and the powers `t^(a_b-a)`.  Dropping those powers
would return to the false single-level argument of Note 1075.

## 6. The exact bigraded diagram

There is nevertheless a useful closed description of the filtered data.
Give a column the bidegree `(a,j)`, where `a` is its Rees weight and `j` is
its order of vanishing at `p=1`.  Formula (1) gives exactly

\[
 (a,j)=(a,a)\quad(0\le a\le n),                \tag{10}
\]

and the two arms

\[
 (a,j)=(n-r,n),\ (n-r-1,n-1)\qquad(1\le r\le q). \tag{11}
\]

Thus, if `z` records the excess `j-a`, the fixed block has Hilbert
polynomial

\[
 H_q(z)=2(q+1)+2\sum_{r=1}^qz^r.               \tag{12}
\]

On page `s`, the Hermite blocks have `q=s-v`, so their sum is

\[
 \boxed{H_s(z)=(s+1)(s+2)
       +2\sum_{r=1}^s(s-r+1)z^r}.              \tag{13}
\]

At `z=1`, (13) gives `2(s+1)^2=R`.  The positive-delay part consists of
two identical triangular Ferrers diagrams.  This explains why repeated
Pascal elimination is the right language, but it is not yet the two
staircases of `TSK(s)`: the half-slope staircase arises only after (10)--
(11) are combined with the Taylor parity `k=2j+epsilon` and the doubled
degree in `exp(x^2/t)`.  In particular, the bigraded chart diagram alone
cannot justify deleting the `t`-shifts.

The closed chart, determinant `+-1`, and every filtered prefix identity
through `n=13` are audited by

```text
python tools/check-closed-saturated-chart.py
```

This finite audit guards the formulas; the proofs of (5), (6), and (8) are
uniform in `n`.
