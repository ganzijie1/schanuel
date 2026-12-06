# The page-one cutoff relation is `-4 P^2 rho`, not a new generator

## 1. Exact identification

On page `s=1`, one has `D=3`.  In the notation of Notes 1086--1089,

\[
B_{D,0}=(1+x)^{-3},\qquad
\rho=xB_{D,0},\qquad P={x^2\over2}.             \tag{1}
\]

The exact packet relation of Note 1136 has formal tail

\[
-{x^5\over(1+x)^3}.
\]

Consequently

\[
\boxed{-{x^5\over(1+x)^3}=-x^4\rho=-4P^2\rho.} \tag{2}
\]

Thus this relation is neither a new generator nor `rho` itself.  It is
exactly the `Q^0P^2rho` monomial in the already constructed free module

\[
\mathbb Q[Q,P]\rho,qquad \deg Q=1,quad\deg P=2. \tag{3}
\]

Its wall degree is five.  This agrees with its first surviving coefficient
at `(q,d)=(B,5)`.  Notice that degree five lies far outside the residual
range `n<=s=1` used in `WI(s,n)`.  Hence (2) identifies a translate in the
complete lower kernel; it does not prove the page-one instance of `WI`.

## 2. Complete finite-kernel wall boards

For a lower-kernel basis `X`, evaluate sufficiently many exact symbol rows
at and beyond `q=B`.  Row-reducing the evaluation gives independent wall
coordinates, and hence a kernel basis dual to the following leading labels.
The labels are identical modulo `1000003` and `1000033`.

For `s=1`, `dim ker P=12`, and the layers by `q-B` are

```text
0: d = 2,3,4,5,6,7
1: d = 3,4,5,6,7
2: d = 6.
```

For `s=2`, `dim ker P=70`, and the layers are

```text
0: d = 2,...,17
1: d = 4,...,17
2: d = 5,...,17
3: d = 6,...,17
4: d = 8,...,17
5: d = 10,...,14.
```

These boards show that the complete kernel contains many source translates
and high-degree descendants such as (2).  Their horizontal layer sizes
`6,5,1` and `16,14,13,12,10,5` are **not** the graded Hilbert coefficients
of (3).  Treating them as such would mix the radial cutoff with wall degree.

## 3. Where the Hilbert series actually appears

The candidate residual module is

\[
R(-1)\oplus A(-1),
\]

with Hilbert series

\[
{T\over(1-T)^2}+{T\over(1-T)(1-T^2)}.           \tag{4}
\]

Its degree-`n` coefficient is

\[
n+\left\lceil{n\over2}\right\rceil.            \tag{5}
\]

It is the **successive residual Stirling shell**, after the common lower
kernel and the next-level kernel have been quotiented, which should have
this dimension.  On page two the actual shell ranks are

\[
\begin{array}{c|c|c|c}
n&R(-1)&A(-1)&\text{actual rank}\\ \hline
1&1&1&2\\
2&2&1&3,
\end{array}                                                   \tag{6}
\]

and their boundary pivots are respectively

\[
(J,3),(J,2)                                                   \tag{7}
\]

and

\[
(J,4),(J-1,3),(J-1,2).                                      \tag{8}
\]

Thus page two realizes exactly the first two coefficients of (4).

Page one is the already recorded low-page exception: its only shell pivot
is `(J,2)`, so its shell rank is one rather than the formal value two.
Accordingly the unqualified formulation of `WI(1,1)` from Note 1089 cannot
be used literally.  It needs the later endpoint/current-row truncation (or
an explicit page-one exception) built into its target.

## 4. What structure has and has not been recovered

Equation (2) shows that the new packet relation belongs to the old
`Q[Q,P]rho` half-staircase.  Equations (6)--(8) show that the residual
shell counts already agree with the old
`R(-1) direct-sum A(-1)` model wherever the low-page endpoint is not
degenerate.  Therefore a packet-compatible complete kernel basis should be
constructed from finite translates of the existing two families:

\[
B_{d,0}Z^jQ^k
\quad\hbox{and}\quad
Q^aP^b\rho,                                                \tag{9}
\]

not from new abstract packet generators.

What remains missing is exactly the finite relative-image statement:

* specify which translates in (9) survive the source cutoff;
* reduce them by the **image** of all old lower and boundary rows;
* prove that their selected wall-leading coordinates remain independent;
* incorporate the exceptional page-one current-row truncation.

This is the precise corrected content needed from `WI(s,n)`.  Formal
freeness of (9), stable full-kernel wall labels, and agreement of shell
dimensions do not prove this relative injection, because old-row backflow
may still change the leading coordinates.

## 5. Verification

Run

```text
python tools/check-kernel-wall-hilbert-alignment.py 1 2
```

The checker proves (2) symbolically, constructs the finite lower kernels,
extracts their complete wall-leading boards over two primes, and compares
the actual residual shell ranks and pivots with the coefficients of (4).
