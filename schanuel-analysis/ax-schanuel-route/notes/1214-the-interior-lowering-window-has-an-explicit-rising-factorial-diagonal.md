# The interior lowering window has an explicit rising-factorial diagonal

The terminal blocks of Note 1213 have a closed signed diagonal.  This
identifies the exact negative-binomial identity needed for the all-order
lowering proof.

## 1. Indexing

Let

\[
                         D=2s+1,
 \qquad                  K=s(s+1).                    \tag{1}
\]

Order the interior spine coordinates in adjacent pairs

\[
                         (0,1),(2,3),\ldots.           \tag{2}
\]

For

\[
                         0\le\ell\le s-3,             \tag{3}
\]

consider the coefficient block from old source `K-ell-1` to the current
source-`K` packet.  It has rank

\[
                         2(s-2-\ell).                 \tag{4}
\]

Its nonzero row pairs are indexed by

\[
                         0\le p<s-2-\ell,             \tag{5}
\]

and its main paired columns begin at coordinate `2ell+2`.

## 2. Closed diagonal law

Put

\[
 (x)^{\overline\ell}=x(x+1)\cdots(x+\ell-1),
 \qquad (x)^{\overline0}=1.                            \tag{6}
\]

The two diagonal entries from row pair `(2p,2p+1)` to column pair
`(2p+2ell+2,2p+2ell+3)` are both

\[
 \boxed{
 c_{s,\ell,p}
 =(2s+1)(-1)^\ell(2s+2)^{\overline\ell}
   {p+\ell+1\choose\ell+1}.}                          \tag{7}
\]

Every factor except the displayed sign is positive.  Hence

\[
                         \operatorname{sgn}c_{s,\ell,p}
 =(-1)^\ell                                             \tag{8}
\]

and no terminal block can lose rank over `Q`.

The audited diagonals are

\[
\begin{array}{c|c}
s&\text{blocks from earliest to latest}\\ \hline
3&(7),\\
4&(-90);\ (9,18),\\
5&(1716);\ (-132,-396);\ (11,22,33),\\
6&(-43680);\ (2730,10920);\
   (-182,-546,-1092);\ (13,26,39,52),\\
7&(1395360);\ (-73440,-367200);\
  (4080,16320,40800);\ (-240,-720,-1440,-2400);\
  (15,30,45,60,75).
\end{array}                                            \tag{9}
\]

## 3. Origin of the factors

The diagonal is supported in a canonical high-tail wedge.  Put

\[
 \alpha_0=4s+3-B=-(s-2)(s+1).                         \tag{9a}
\]

For `alpha=alpha_0+r`, the upper source bound is

\[
 B-1+\alpha=4s+2+r.                                   \tag{9b}
\]

The complete `v=0` chart spans every coefficient degree
`2,...,4s+1`.  Therefore its cokernel in this sector is canonically the raw
high-tail coefficient interval

\[
 4s+2,4s+3,\ldots,4s+2+r,                             \tag{9c}
\]

of dimension `r+1`.  No arbitrary Schur basis enters this first wedge.

Repeated depth lowering uses

\[
                         f_a={z^2\over(1+z)^2}f_{a-2}. \tag{10}
\]

After the unit Bernstein and factorial Toeplitz eliminations, the
`ell`-th correction is the `ell`-th Hasse coefficient of

\[
                         (1+z)^{-(2s+2)}.              \tag{11}
\]

Indeed

\[
 \ell![z^\ell](1+z)^{-(2s+2)}
 =(-1)^\ell(2s+2)^{\overline\ell}.                   \tag{12}
\]

Equivalently, before Hasse normalization this is the `ell`-th diagonal of
the inverse Toeplitz operator for multiplication by `(1+z)^(2s+2)`:

\[
 [z^\ell](1+z)^{-(2s+2)}
 =(-1)^\ell{2s+\ell+1\choose\ell}.                   \tag{12a}
\]

The inverse identity follows from

\[
 (1+z)^{2s+2}(1+z)^{-(2s+2)}=1.                     \tag{12b}
\]

It is therefore an exact finite lower-triangular Toeplitz inverse on every
truncation.  Multiplying row `ell` by `ell!` gives (12).

Distributing the `ell+1` lowering steps among the first `p+1` paired spine
slots gives the stars-and-bars factor

\[
                         {p+\ell+1\choose\ell+1}.      \tag{13}
\]

The remaining factor `2s+1=D` is the terminal rational-chart border.  Thus
(7) is exactly the product of the Hermite Hasse correction, the lowering
multiplicity, and the terminal Padé border.

## 4. Remaining proof obligation

Equations (10)--(13) give the closed candidate derivation of (7).  To turn
the audited law into a formal all-order theorem, one must write the
slope-Popov elimination of Note 1212 in the paired Bernstein basis and show:

1. all blocks earlier than `K-s+2` vanish by source causality;
2. entries below the paired diagonal in (7) vanish by the depth filtration;
3. the paired diagonal is exactly the Hasse product (12)--(13).

Once these three triangular statements are written out, (7) proves all
terminal ranks (4).  The monic relation matrix then has determinant degree
`(2s-2)K`, yielding `2s-2` equal Smith lengths `K`.

**Wedge-side update.**  Notes 1232--1234 prove these triangular statements
for the canonical high-tail wedge: its next-column inverse gives exactly
(7), with the claimed support and ranks.  One bridge remains before the
same statement is available for the entire slope-Popov quotient: the lower
quotient rows must be shown compatible with this wedge solution under the
Hermite-lowering identity (10).

## 5. Verification

Run

```text
python tools/check-interior-terminal-window.py 2 3 4 5 6 7 --prime 1000003
```

The checker compares every paired diagonal entry in the actual compressed
quotient with formula (7), in addition to checking the zero support and
block ranks.
