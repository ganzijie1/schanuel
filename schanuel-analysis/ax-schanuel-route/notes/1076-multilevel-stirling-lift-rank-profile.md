# The multilevel Stirling lift has a shifted defect profile

Status: this note computes the complete chart-only boundary rank after
retaining any prescribed number of Stirling levels.  For `s=1,...,5` the
minimal level which restores the full boundary is exactly `m=s`, and every
intermediate prefix follows one universal shifted defect sequence.  The
polynomial-basis interpretation of the Stirling levels is proved for all
`m`; the rank profile itself remains an all-`s` conjecture, certified by
nonzero rational minors through page five.

## 1. Truncate the source multiplier by level

In the row-equivalent `t` coordinate, the honest source shift is

\[
 T^u=(e^t-1)^u
 =t^u\sum_{h\ge0}b_h(u)t^h,                      \tag{1}
\]

where

\[
 \boxed{b_h(u)={u!S(u+h,u)\over(u+h)!}}.          \tag{2}
\]

Level `m` means replacing (1) by

\[
 t^u\sum_{h=0}^m b_h(u)t^h.                     \tag{3}
\]

Thus level zero is exactly the raw associated-graded symbol in Note 1075,
while the full Newton source is recovered once every relevant level is
retained.

Let `rho_(s,m,k)` denote the cumulative rank after `k` complete old layers,
where `k=0` is the lower block and `1<=k<=s`.  Let `rho_(s,m,cur)` denote
the rank after the current `2s` rows are appended.

## 2. The universal defect sequence

Define

\[
 \delta_0=0,
 \qquad
 \delta_n=\sum_{r=1}^n\left\lceil{3r\over2}\right\rceil.               \tag{4}
\]

The first values are

\[
 \delta_n=0,2,5,10,16,24,33,\ldots.             \tag{5}
\]

Equivalently,

\[
 \delta_{2q}=3q^2+2q,
 \qquad
 \delta_{2q+1}=3q^2+5q+2.                       \tag{6}
\]

Put

\[
 L_s=B R-F_s,\qquad B=s^2+3s+1,\quad R=2(s+1)^2. \tag{7}
\]

Every computation through `s=5` satisfies the single formula

\[
 \boxed{
 \rho_{s,m,k}=L_s+k(R-2)
       -\delta_{\max(k-m-1,0)}}                  \tag{8}
\]

for `0<=m<=s` and `0<=k<=s`.  After the current rows,

\[
 \boxed{
 \rho_{s,m,\mathrm{cur}}
 =L_s+s(R-2)+2s-\delta_{s-m}}                    \tag{9}
\]

for `s>=2`.  The sole low-dimensional cap exception is

\[
 \rho_{1,0,\mathrm{cur}}
 =L_1+(R_1-2)+2-1,                               \tag{10}
\]

rather than subtracting `delta_1=2`: there are only two current rows and
the raw symbol already supplies one of them.

Formula (9) verifies the suggested raw final defect:

\[
 5,10,16,24
 =\sum_{r=1}^s\left\lceil{3r\over2}\right\rceil
 \quad(s=2,3,4,5),                               \tag{11}
\]

with the exceptional value one at `s=1`.

## 3. Rank supplied by one additional level

The shifted form makes every incremental rank explicit.  Appending level
`m>=1` raises the cumulative rank after `k` old layers by

\[
 \rho_{s,m,k}-\rho_{s,m-1,k}
 =\begin{cases}
 0,&k\le m,\\
 \left\lceil{3(k-m)\over2}\right\rceil,&k>m.
 \end{cases}                                     \tag{12}
\]

At the final current prefix it raises rank by

\[
 \rho_{s,m,\mathrm{cur}}-ho_{s,m-1,\mathrm{cur}}
 =\left\lceil{3(s-m+1)\over2}\right\rceil       \tag{13}
\]

for `s>=2`.  Consequently, at fixed level `m`, the `k`-th old layer itself
has rank increment

\[
 R-2-\left\lceil{3(k-m-1)\over2}\right\rceil
 \quad(k\ge m+2),                                \tag{14}
\]

and has the full increment `R-2` for `k<=m+1`.  The current rows have

\[
 2s-\left\lceil{3(s-m)\over2}\right\rceil       \tag{15}
\]

new directions when `m<s`, and all `2s` directions at `m=s`.

In particular,

\[
 \boxed{m_{\min}(s)=s}                            \tag{16}
\]

on every audited page.  Level `s-1` has already completed all old layers,
but is still missing exactly `delta_1=2` current directions for every
`s>=2`; the last level supplies those two.

## 4. Complete fifth-page profile

At `s=5`, the profiles for levels zero through five are

\[
\begin{array}{c|l}
m&\text{cumulative ranks}\\ \hline
0&1732,1802,1870,1937,2002,2066,2068\\
1&1732,1802,1872,1940,2007,2072,2076\\
2&1732,1802,1872,1942,2010,2077,2082\\
3&1732,1802,1872,1942,2012,2080,2087\\
4&1732,1802,1872,1942,2012,2082,2090\\
5&1732,1802,1872,1942,2012,2082,2092.
\end{array}                                      \tag{17}

\]

The defects from the full last row are respectively

\[
 \delta_5,\delta_4,\delta_3,\delta_2,\delta_1,\delta_0
 =24,16,10,5,2,0.                                \tag{18}
\]

This is the exact multilevel analogue of lifting through a multiplicity:
each new Stirling level shifts the same residual profile one step to the
right until the current quotient is reached.

## 5. Why Stirling levels are polynomial Hermite jets

There is an all-parameter structural fact behind the experiment.  From

\[
 {e^t-1\over t}=1+{t\over2}+{t^2\over6}+\cdots,
\]

the coefficient `b_m(u)` in its `u`-th power is a polynomial in `u` of
degree exactly `m`.  To obtain its top-degree term one must choose the
linear term `t/2` from `m` distinct factors, so

\[
 b_m(u)={1\over2^m m!}u^m+O(u^{m-1}).            \tag{19}
\]

Hence

\[
 b_0(u),b_1(u),\ldots,b_m(u)                    \tag{20}
\]

form a triangular basis of the polynomials of degree at most `m`.  Retaining
Stirling levels `0,...,m` is therefore equivalent, by an invertible
triangular change, to retaining the source-shift jets

\[
 1,u,u^2,\ldots,u^m.                             \tag{21}
\]

This converts the proposed multilevel boundary lift into a discrete
Hermite--Vandermonde problem in the ordered nodes `u=0,...,B-1`.  Unlike the
failed single-Rees matching of Note 1075, each successive polynomial jet in
`u` can cross one more residual multiplicity.

## 6. Exact remaining theorem

The experimental formulas suggest the following all-page statement.

> **Shifted Stirling profile `SSP(s)`.**  On the decreasing-`a` saturated
> chart, the level-`m` old and current ranks are exactly (8)--(10) for every
> `0<=m<=s`.

The polynomial basis theorem (19)--(21) and the positive confluent-
Vandermonde factor in Note 1072 reduce `SSP(s)` to a discrete Hermite
unisolvence statement with Ferrers multiplicities `delta_n`.  A proof still
has to identify the residual kernel after each polynomial degree and show
that the next `u^m` jet has rank (12).  The rank data do not by themselves
prove that assertion for arbitrary `s`.

If `SSP(s)` is proved, taking `m=s` immediately gives every old increment
`R-2` and the current increment `2s`, exactly the stable positive-boundary
theorem sought in Notes 1069 and 1075.

## 7. Verification

Run

```text
python tools/check-multilevel-stirling-profile.py
python tools/check-multilevel-stirling-profile.py --include-five
```

The first command checks all levels through page four.  The optional fifth
page is larger.  Every modular entry is the direct reduction of the explicit
rational Stirling formula (2), with all denominators invertible modulo the
good prime `1000003`; equality with (8)--(10) therefore supplies
characteristic-zero nonzero-minor certificates for the displayed fixed
pages.
