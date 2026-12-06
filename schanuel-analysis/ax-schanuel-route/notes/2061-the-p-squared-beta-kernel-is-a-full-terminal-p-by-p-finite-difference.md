# Note 2061. The (p^2)-scale beta kernel is a full terminal (p\times p) finite difference

## 1. Result

At the scale (N=p^2) proposed in Note 2060, set

\[
 b=7p^2,\qquad q=4p^2,
\]

and use the Pascal-filtered beta columns

\[
 h'_{j,a}=B(j+b+1,q+a+1)
 ={(j+b)!(q+a)!\over(j+b+q+a+1)!},
 \qquad0\le a<p.                                    \tag{1.1}
\]

Write the Taylor index in two base-(p) digits,

\[
 j=sp^2+up+r,qquad0\le s<59,quad0\le u,r<p.        \tag{1.2}
\]

For every prime (p>70), (p^2h'_{j,a}\bmod p) is supported exactly on

\[
 u=p-1,qquad r=p-a-1+k,quad0\le k\le a.            \tag{1.3}
\]

On this support its exact unit is

\[
 \boxed{
 p^2h'_{sp^2+(p-1)p+r,a}
 \equiv24(-1)^{a-k}{a\choose k}U_s\pmod p,}
 \qquad U_s={1\over(s+8)_5}.                         \tag{1.4}
\]

Thus the (p) columns (a=0,\ldots,p-1) form a complete terminal
(p\times p) binomial finite-difference matrix in the last digit (r).
It is invertible over (mathbf F_p) whenever (U_s\ne0).

After summing the 59 macro blocks, the leading coefficient is multiplied
by the same scalar as in Note 2057,

\[
 S_{59}=\sum_{s=0}^{58}U_s
 ={183313\over5809446720},                            \tag{1.5}
\]

whose only prime divisor above 70 is (239).  Consequently, apart from
that fixed prime, the beta side now exposes all (p) residue directions
needed by the digit staircase.  This is the first growing beta block; it
does not yet prove that the complete (48p^2\)-row mixed determinant is
nonzero.

## 2. Two carries and one terminal factor

Put

\[
 X=j+b,qquad Y=q+a.
\]

Then

\[
 h'_{j,a}={1\over(X+Y+1){X+Y\choose X}}.             \tag{2.1}
\]

Kummer's theorem says that the binomial valuation is the number of
base-(p) carries in (X+Y).  Since (a<p), the last digit can produce
one carry.  It propagates through the middle digit precisely when
(u=p-1).  The factor (X+Y+1) contributes the complementary terminal
valuation.  As all arguments are below (p^3) for (p>70), no third
carry is possible.  Direct digit bookkeeping gives

\[
 v_p(h'_{j,a})=-2
 \Longleftrightarrow
 u=p-1,quad r\ge p-a-1.                              \tag{2.2}
\]

All other positions have valuation (0) or (-1), and therefore vanish
after multiplication by (p^2) and reduction modulo (p).

## 3. Unit factorials

For an integer (n<p^3), write

\[
 n!=p^{v_p(n!)}n!_p,qquad p\nmid n!_p.
\]

The standard recursive unit formula

\[
 n!_p\equiv(-1)^{\lfloor n/p\rfloor}
 (\lfloor n/p\rfloor)!_p\,(n\bmod p)!\pmod p        \tag{3.1}
\]

applied to the three factorials in (1.1) yields (1.4).  The two higher
digits contribute

\[
 {4!\over(s+8)(s+9)(s+10)(s+11)(s+12)}=24U_s,
\]

and the last digit contributes the signed binomial coefficient
((-1)^{a-k}{a\choose k}).

Ordering the terminal rows as

\[
 r=p-1,p-2,\ldots,0,
\]

makes the support nested: column (a) occupies its first (a+1) rows.
The boundary entry is (24(-1)^aU_s), so the complete matrix is
triangular with nonzero diagonal.

## 4. Macro blocks preserve highest digit degree

Let a digit profile have highest block term

\[
 P_j(m)=\lambda_jm^j+\text{lower degree}.
\]

The Taylor macro block (s) replaces (m) by (m+s).  Therefore

\[
 \sum_{s=0}^{58}U_sP_j(m+s)
 =S_{59}\lambda_jm^j+\text{lower degree}.            \tag{4.1}
\]

Thus macro summation changes the digit staircase by another lower
triangular matrix with diagonal (S_{59}).  It cannot collapse the first
(p) directions unless (p\mid183313), and for (p>70) that leaves only
(p=239).

Combining Notes 2059--2061, the following three transformations are now
unitriangular on the growing (p)-block:

\[
 \text{derangement digits}
 \longrightarrow \text{normalized }(1-t)^{2p^2}\text{ smoothing}
 \longrightarrow \text{complete Chebyshev core}
 \longrightarrow \text{terminal beta differences}. \tag{4.2}
\]

## 5. Remaining outer coupling

Formula (4.2) is a local core statement.  The full determinant still has
(48p^2) rows, both (P)- and (D)-channels, and a moving one-sided
tail.  The next finite theorem must assemble the (p) terminal residue
directions across the quotient and row residue classes into an outer
Frobenius/Schur block and prove that its determinant is a unit.  Only after
that can the real energy and paired content ledgers be meaningfully
recomputed at (N=p^2).
