# The three weight intervals open into a multi-rim obstruction cascade

## 1. The first extrapolation page changes the conjecture

Note 1110 found, for `s<=4`, three dilation-weight intervals of total
dimension `4s-2`.  The first page not used to guess that formula is `s=5`.
It gives

\[
 \dim\bigl(\operatorname{row}(L_5^0)\cap
                 \operatorname{row}(E_5)\bigr)=20,
\]

not `18`.  The full low matrix including the current strip has the same
intersection dimension:

\[
\begin{array}{c|ccccc}
 &\operatorname{rank}L_5^0&\operatorname{rank}L_5&
 \operatorname{rank}E_5&\operatorname{rank}(L_5^0;E_5)&
 \operatorname{rank}(L_5;E_5)\\ \hline
 s=5&528&531&1560&2068&2071.
\end{array}
\]

Consequently both intersections have dimension `20`; the current strip
still creates no new common row.  These ranks and every assertion below for
`s=5` agree modulo `1000003` and `1000033`.

The `4s-2` law and the three-interval all-page conjecture are therefore
false.  What survives is more useful: the first three intervals are the first
three rims of a longer explicit cascade.

All principal formulas in this note use the actual Newton-`T` rows
`H_(q,d)` of 1071.  The same label formulas also hold in the separate raw-`t`
model, with `H` replaced by `P`; the checker exposes that audit through
`--raw`.  The two realizations must not be identified row by row without a
source-jet transport map.

## 2. Explicit cascade rows

Put

\[
 D=2s+1.
\]

Every row below has `d<=D` and belongs to the old Newton packet.  Its label
weight is `d-q`.  In the parallel raw model the corresponding `P_(q,d)` is
an exact honest-dilation eigenrow of that weight; this does not by itself
make the Newton row an eigenrow of the untransported raw operator.

### Top rim

For every `2<=k<=D`, define

\[
 X_{0,k}=H_{D-k,D}.                                      \tag{1}
\]

This gives one row at every weight in `[2,D]`.

### Ordinary lower rims

For every integer `j>=1` and

\[
 s+1+\left\lceil{j\over2}\right\rceil
 \le k\le D-j,
\]

define

\[
 X_{j,k}=H_{D-j-k,D-j}.                                  \tag{2}
\]

Empty intervals contribute no row.

### Odd-rim boundary differences

Let `j>=1` be odd, put

\[
 k=s+{j+1\over2},\qquad q=D-j-k,
\]

and assume `q>=1`.  Define

\[
 Y_{j,k}=H_{q-1,D-j-1}-qH_{q,D-j}.                       \tag{3}
\]

Both summands in (3) have label weight `k`, so (3) is homogeneous for the
weight filtration; its raw counterpart is an exact eigenrow.

Denote the span of all rows (1)--(3) by `C_s`.  The first three groups of
Note 1110 are exactly:

* the top rim `j=0`;
* the ordinary `j=1` rim together with its boundary difference;
* the ordinary `j=2` rim.

At `s=5`, the `j=3` rim becomes nonempty for the first time.  Its two rows
are

\[
 \boxed{H_{0,7}-H_{1,8}\quad\text{of weight }7,}
 \qquad
 \boxed{H_{0,8}\quad\text{of weight }8.}                 \tag{4}
\]

They are precisely the two directions missing from the `4s-2` guess.

## 3. The cascade character and dimension

The candidate character is

\[
\begin{aligned}
 \chi_s(x)
 &=\sum_{k=2}^{D}x^k\\
 &\quad+\sum_{j\ge1}
   \sum_{k=s+1+\lceil j/2\rceil}^{D-j}x^k\\
 &\quad+\sum_{\substack{j\ge1\ {m odd}\\D-j-s-(j+1)/2\ge1}}
   x^{s+(j+1)/2}.                                      \tag{5}
\end{aligned}
\]

For `s>=2`, put

\[
 M_e=\left\lfloor{s\over3}\right\rfloor,
 \qquad
 M_o=\left\lfloor{s-2\over3}\right\rfloor.
\]

Counting even and odd lower rims gives

\[
\boxed{
 c_s=2s+
 \sum_{m=1}^{M_e}(s+1-3m)
 +\sum_{m=0}^{M_o}(s-3m).}                       \tag{6}
\]

Equivalently,

\[
\begin{aligned}
 c_s=2s
 &+M_e(s+1)-{3M_e(M_e+1)\over2}\\
 &+(M_o+1)s-{3M_o(M_o+1)\over2}.                 \tag{7}
\end{aligned}
\]

For `s=1`, `c_1=2`.  The first values are

\[
 c_1,c_2,c_3,c_4,c_5=2,6,10,14,20.               \tag{8}
\]

Equivalently, the count is the period-three quadratic quasipolynomial

\[
 c_{3h}=3h^2+7h,\qquad
 c_{3h+1}=3h^2+9h+2,\qquad
 c_{3h+2}=3h^2+11h+6.                            \tag{9}
\]

Thus the linear `4s-2` segment ends at `s=4`; the candidate cascade has
quadratic asymptotic growth.

The weight multiplicities through `s=5` are:

| `s` | multiplicities by increasing weight |
|---:|:---|
| 1 | `1,1` |
| 2 | `1,2,2,1` |
| 3 | `1,1,2,3,2,1` |
| 4 | `1,1,1,2,3,3,2,1` |
| 5 | `1,1,1,1,2,4,4,3,2,1` |

For `s=5`, these agree with the independently computed eigenspectrum of the
infinitesimal Hermite generator on the full 20-dimensional intersection.

## 4. Linear independence is an exact all-page theorem

Fix a weight `k` and consider all low diagonal rows

\[
 R_{k,d}=H_{d-k,d},\qquad k\le d\le D.             \tag{10}
\]

Restrict them to the honest source columns

\[
 (u,a,r,v)=(u,k+u,0,0),\qquad0\le u\le D-k.       \tag{11}
\]

Since

\[
 g_{k+u,0,0}=w^{k+u}(1+tw)^{-(k+u)},
\]

direct coefficient extraction gives

\[
 R_{k,d}(u,k+u,0,0)
 =\begin{cases}
 (-1)^{d-k-u}{d-1\choose d-k-u},&u\le d-k,\\
 0,&u>d-k.
\end{cases}                                      \tag{12}
\]

Although `R_(k,d)` is a Newton row, (12) is unchanged: on the special
column (11), the fixed `w^d` coefficient has only the raw `t` degree
`d-k-u`; the signed-Stirling sum defining the Newton coefficient therefore
collapses to its top term.

Ordering both `d-k` and `u` increasingly makes (12) lower triangular with
diagonal one.  Therefore all rows (9) are independent over `Q`.

At fixed weight, every cascade row is either one of the rows (9), or an
odd-rim boundary difference whose coefficient of its largest-`d` row is
`-q\ne0`.  Distinct rims have distinct largest `d`.  Triangular elimination
inside the independent family (10) proves that all cascade rows of weight
`k` are independent.

For different weights, use all column blocks (11).  A row of label weight
`k'` can be nonzero on a column with `a-u=k` only if `k>=k'`: indeed its
unique raw degree at fixed `w^d` must not exceed the Newton degree.  Ordering
row and column blocks by weight therefore gives a block-triangular matrix,
whose diagonal blocks are the full-rank matrices (12).  Consequently

\[
 \boxed{\dim C_s=c_s\quad\text{for every }s.}       \tag{13}
\]

This part is a characteristic-zero proof, not a modular observation.

## 5. What is verified about the intermediate row space

The checker directly tests whether adjoining the cascade rows raises the
rank of `E_s`.  At both audit primes it gives:

| `s` | `c_s` | `rank E_s` | `rank(E_s;C_s)-rank E_s` | old intersection | full intersection | current growth |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 14 | 0 | 2 | 2 | 0 |
| 2 | 6 | 92 | 0 | 6 | 6 | 0 |
| 3 | 10 | 306 | 0 | 10 | 10 | 0 |
| 4 | 14 | 754 | 0 | 14 | 14 | 0 |
| 5 | 20 | 1560 | 0 | 20 | 20 | 0 |

Thus, for every audited page,

\[
 \boxed{
 C_s=\operatorname{row}(L_s^0)\cap\operatorname{row}(E_s)
    =\operatorname{row}(L_s)\cap\operatorname{row}(E_s).} \tag{14}
\]

In particular every row (1)--(3) really has an intermediate-row
realization, including the two new rows (4).

Equation (14) is still a finite two-prime audit, not an all-page proof.  The
new exact target is the following.

> **Rim-cascade intersection theorem (`RCI(s)`).**  Every row (1)--(3)
> belongs to `row(E_s)`, and no other common row occurs after adjoining the
> current strip:
> \[
> \operatorname{row}(E_s)\cap\operatorname{row}(L_s)
> =C_s.
> \]

The first clause is an explicit finite family of coefficient identities.
The second is an upper-bound statement.  Formula (12) already supplies the
nonzero triangular minor needed for the lower bound; the remaining work is a
Ferrers elimination showing that every common row reduces to the listed
ordinary rims and odd boundary differences.

The pattern of ordinary rims and odd corrections matches the two-staircase
Hilbert structure of Notes 1078--1079.  In particular the jump at `s=5` is
exactly what one expects when the next odd rim becomes nonempty.  This is a
better proof target than extrapolating another fixed number of weight
intervals.

## 6. Connection to the stable boundary

Every generator of `C_s` uses only rows with `d<=D` and `q<J`; hence

\[
 C_s\subseteq\operatorname{row}(L_s^0)             \tag{15}
\]

identically.  If `RCI(s)` holds, then

\[
 \operatorname{row}(E_s)\cap\operatorname{row}(L_s)
 =\operatorname{row}(E_s)\cap\operatorname{row}(L_s^0), \tag{16}
\]

which is exactly the stable-boundary intersection identity of Note 1071.
The Pade seed is annihilated by `L_s^0`, so every genuine obstruction in
(16) annihilates the seed.  This closes the finite Hensel lift without
requiring `E_s|ker L_s` to be onto.

There is a parallel raw cascade `C_s^raw`, obtained by replacing every `H`
in (1)--(3) by `P`.  Its generators are exact dilation eigenrows, and the
raw checker gives

\[
 C_s^{\rm raw}\mathcal C_\lambda^{\rm hon}=C_s^{\rm raw}. \tag{17}
\]

For `s<=5`, the raw cascade has the same dimension and character as the
Newton shell, and both versions satisfy their respective intermediate-row
containments.  This explains the dilation spectrum observed in 1110, but it
is not yet a proof that the raw operator acts on the Newton shell: that
requires an explicit source-jet transport intertwiner which respects the
finite wall.  The stable-boundary implication (16), by contrast, is already
formulated entirely in the genuine Newton coordinates and needs no such
transport.

## 7. Reproduction

Run

```text
python tools/check-explicit-obstruction-cascade.py 1 2 3 4 5
python tools/check-explicit-obstruction-cascade.py 5 --prime 1000033 --labels
```

The checker reports candidate rank, weight multiplicities, containment in
`row(E_s)`, both intersection dimensions, and growth after the current
strip.  In contrast to a candidate-only test, it always computes the full
intersection dimension; this is what exposed the failure of `4s-2` at
`s=5`.
