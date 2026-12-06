# The fourth endpoint confirms quadratic memory through level four

This note uses the fourth clean endpoint as a pressure test of the endpoint
module.  It proves an exact saturated chart, exact total Smith defect, exact
maximum Smith exponent, and a rigorous finite-tail threshold at `s=4`.  The
closed formulas extrapolated from `s=1,2,3,4` are explicitly labelled as
conjectures.  No fourth-boundary rank increment, central minor, or Schanuel
statement is claimed.

Put

\[
 D=2s+1,
 \qquad
 g_{a,r,v}=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
              (\exp(tw^2)-1)^v,
\]

with `0<=r<=a` and `a+r+2v<=D`.  At `s=4`, `D=9`.

## Counts and a saturated chart

For arbitrary `s`, the number of source types and the canonical Laurent rank
are

\[
 N_s=2{ s+3\choose3},
 \qquad R_s=2(s+1)^2.
\]

Thus the relation count is

\[
 N_s-R_s={s(s-1)(s+1)\over3}.
\]

In particular, the fourth fan has 70 types, rank 50, and 20 relations.  Its
fixed-`v` block ranks are

\[
 18,14,10,6,2.
\]

There is also a useful general construction, not just a fourth-page accident.
For fixed `v`, write `p=1+tw` and represent a type by

\[
 (p-1)^{a+r}(p+1)^r p^{D-2v-a}.
\]

Run the column-matroid greedy algorithm in decreasing `a` order.  Since the
block rank is `2(D-2v)`, it selects a basis of that size.  Every rejected
column is already in the span of columns of at least its own `a`.  Restoring
the scalar `t^{-a}`, its coordinates therefore contain only powers
`t^{a_b-a}` with `a_b>=a`.  Hence the selected basis spans the same
`Q[[t]]` lattice, not merely the same `Q((t))` vector space.  This proves the
existence of a canonical saturated chart for every fixed `s`.

The checker performs this construction at `s=4`, obtains 50 distinct types,
and expands all 20 rejected types exactly with nonnegative `t` exponents.

## What is exact about the fourth Smith data

The full Smith partition found independently modulo 1000003 and 1000033 is

\[
\begin{split}
0^{10},2^2,3,4,5^2,6,7^2,8,9^2,10^2,11,12^2,13^2,14,
15^2,16^2,17,18^2,19^2,20,21,22^2,23,24,25^2,27^2,29.
\end{split}
\]

The entire displayed partition is currently a two-prime audit, not by itself
a characteristic-zero Smith proof.  Two additional characteristic-zero
computations make the invariants needed for the tail argument rigorous:

\[
 \dim\operatorname{coker}(G\bmod t^{29})=580,
 \qquad
 \dim\operatorname{coker}(G\bmod t^{30})=580.
\]

Thus the characteristic-zero total defect is 580 and every Smith exponent is
at most 29.  At width 28, reduction modulo either audit prime has nullity 579,
so characteristic-zero nullity is at most 579.  It cannot already equal the
total length 580.  Therefore the maximum exponent is exactly 29.

Consequently the following two fourth-page facts are theorems:

\[
 \sum e_i=580,
 \qquad \max e_i=29.
\]

The data through `s=4` suggest, but do not yet prove for arbitrary `s`,

\[
 \boxed{\max e_i=s^2+3s+1},
 \qquad
 \boxed{\sum e_i={s(s+1)(3s^2+8s+7)\over3}}.
\]

Both formulas agree with the exact values at `s=1,2,3,4`; four nontrivial
levels are still interpolation evidence, not induction.

## The general pointed-tail formula

Independently of the conjectural memory formula, let `m_s=max e_i`.  Coefficient
counting gives

\[
 v_t([w^d]g_{a,r,v})\ge
 \left\lceil{d-(2s+1)\over2}\right\rceil.
\]

There are `s` old boundary layers `B,...,B+s-1`.  To send the last layer into
the wholly old range `q<=B-1`, a recurrence coefficient must be divisible by
`t^s`.  Since the inverse leading-jet matrix has pole order at most `m_s`, the
pointed tail begins rigorously at

\[
 T_s=(2s+1)+2(m_s+s)-1.
\]

For `s=4`, the exact memory `m_4=29` gives

\[
 T_4=74,
 \qquad
 v_t(c_d)\ge\left\lceil{d-9\over2}\right\rceil-29\ge4
 \quad(d\ge74).
\]

Thus the rigorous fourth-page interface retains deficits `0,...,73`, and at
the four old boundary layers retains old deficits `2,...,73`.  All `d>=74`
rows recur with a factor `t^4` and fall into `q<=B-1`.  The eight current
depths `2,...,9` are not proved independent here.

If the quadratic-memory conjecture holds, this simplifies to

\[
 T_s=2s^2+10s+2.
\]

It also says that the stable state requires

\[
 B=2L+1\ge s^2+3s+1,
 \qquad
 L\ge\left\lceil{s(s+3)\over2}\right\rceil.
\]

At `s=4`, this is `L>=14`.  Reflection support separates already at `L>=9`,
so `9<=L<=13` is separated but not yet in the stable Smith range, while
`4<=L<=8` is genuinely coupled.  More importantly, the quadratic stable
threshold grows much faster than the clean-page condition `L>=s`.  Therefore
fixed-`s` stabilization alone cannot close all clean pages; a two-parameter
triangularization or a coupled terminal recursion remains necessary.

Run:

```text
python tools/check-fourth-endpoint-module.py
```
