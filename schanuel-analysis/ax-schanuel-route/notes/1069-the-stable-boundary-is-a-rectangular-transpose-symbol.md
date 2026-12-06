# The stable boundary is a rectangular transpose symbol

Status: this note proves the all-page lower-strip rank and reduces every
stable positive boundary to one completely explicit finite rectangular
matrix.  It also gives the exact quotient/Schur matrix, including the sign
caused by sorting its columns.  The expected old-layer and current-layer
ranks are certified in characteristic zero for `s=1,...,5`; the `s=5`
certificate is new.  An all-`s` nonvanishing proof for the rectangular
boundary determinant is **not** claimed: the last missing step is a
multi-layer Ferrers matching, more subtle than the one-cofactor PHF
determinant of Notes 1065--1066.

## 1. The honest rectangular matrix

Put

\[
 D=2s+1,\qquad R=2(s+1)^2,\qquad
 N_s=2\binom{s+3}{3},
\]

and order the honest types `(a,r,v)` lexicographically, subject to

\[
 0\le r\le a,\qquad a+r+2v\le D.                 \tag{1}
\]

For a type `c=(a,r,v)` let

\[
 g_c(t,w)=t^rw^{a+r}(2+tw)^r(1+tw)^{-a}
                 (e^{tw^2}-1)^v.                 \tag{2}
\]

The honest radial source coordinate is `T`, with `t=log(1+T)`.  For a
source coefficient `u>=0` define

\[
 \boxed{A_s(q,d;u,c)=[T^{q-u}w^d]g_c(\log(1+T),w)}. \tag{3}
\]

It is zero when `q<u`.  Formula (3), not a selected square chart, is the
rectangular transpose symbol used below.  Its entries have the closed
finite expression

\[
\begin{split}
A_s(q,d;u,c)=
\sum_{\alpha,\ell,\beta}
 &{r\choose\alpha}2^{r-\alpha}
 (-1)^\beta {a+\beta-1\choose\beta}
 {v!S(\ell,v)\over\ell!}\\
 &\cdot {k!s(q-u,k)\over(q-u)!},                 \tag{4}
\end{split}
\]

where

\[
 k=r+\alpha+\beta+\ell,qquad
 d=a+r+\alpha+\beta+2\ell,                      \tag{5}
\]

`S` is a Stirling number of the second kind, and `s` a signed Stirling
number of the first kind.  As usual, the negative-binomial factor in (4)
is `1` for `beta=0`, and is zero for `a=0<beta`.  Thus every assertion in
this note is a statement about a displayed rational matrix.

Take the proved memory and Smith length

\[
 B=M_s=s^2+3s+1,
 \qquad
 F_s={s(s+1)(3s^2+8s+7)\over3}.                  \tag{6}
\]

Order source columns first by `u=0,...,B-1`, then by (1).  The relevant
row layers are

\[
\begin{array}{ll}
L_-:&0\le q<B,\quad 0\le d<R,\\
L_j:&q=B+j,\quad 2\le d<R\quad(0\le j<s),\\
C_s:&q=B+s,\quad 2\le d\le D.                   \tag{7}
\end{array}
\]

Notice that this finite symbol stops at `d=R-1`.  The larger safe cutoff
from Note 1061 is still needed to prove that no omitted old row changes the
actual boundary quotient; it is not needed to state or test the rank
certificate in (7).

## 2. The lower rank is an all-`s` theorem

Let `H_s(t)` be the first-`R` coefficient matrix of a decreasing-`a`
saturated chart.  Notes 1059 and 1064 prove that every rejected honest
column is a `Q[[t]]` combination of chart columns, while the chart columns
themselves occur among the honest columns.  Hence the row span of the
rectangular lower block in (7) is the row span of the width-`B` Toeplitz
truncation of `H_s`.

If the Smith exponents are `e_1,...,e_R`, its rank is

\[
 RB-\sum_i\min(B,e_i).                            \tag{8}
\]

Notes 1064--1066 prove both `sum e_i=F_s` and `max e_i=B`.  Consequently

\[
 \boxed{\operatorname {rank}L_-=RB-F_s}           \tag{9}
\]

for every `s>=1`.  This proves the first number of the boundary rank chain
without extrapolating from small pages.

## 3. Exact quotient coordinates and their sign

This section records a canonical way to expose the remaining quotient;
it is also useful for a future symbolic determinant proof.

Let `P_j` be the prefix consisting of `L_-` and `L_0,...,L_(j-1)`.
Choose its lexicographically first independent rows, and let

\[
 I=(i_0<\cdots<i_{r-1})                           \tag{10}
\]

be the lexicographically first pivot columns of that row basis.  Write
`J` for the ordered complementary columns.  In the column order `(I,J)`
the canonical right-kernel chart is

\[
 Z_j=
 \begin{pmatrix}-(P_j)_I^{-1}(P_j)_J\\ I_J\end{pmatrix}. \tag{11}
\]

Thus the **explicit old-layer quotient matrix** is

\[
 Q_j=(L_j)_J-(L_j)_I(P_j)_I^{-1}(P_j)_J,          \tag{12}
\]

and, after all old layers, the **explicit current matrix** is

\[
 \boxed{
 Q_{\rm cur}=(C_s)_J-(C_s)_I(P_s)_I^{-1}(P_s)_J.} \tag{13}
\]

Equations (3)--(5) make every entry of (12)--(13) an explicit rational
number.  No arbitrary function-field chart is hidden in this definition.
The desired assertions are precisely

\[
 \operatorname {rank}Q_j=R-2\quad(0\le j<s),
 \qquad
 \operatorname {rank}Q_{\rm cur}=2s.             \tag{14}
\]

There is no unresolved sign convention in this Schur reduction.  If
`K=(k_0<...<k_{m-1})` are quotient columns used for a square minor, then

\[
 \det\begin{pmatrix}(P_j)_I&(P_j)_K\\
                     (L_j)_I&(L_j)_K\end{pmatrix}_{(I,K)}
 =\det(P_j)_I\det(Q_j)_K.                         \tag{15}
\]

If the combined columns are restored to natural increasing order, the
extra sign is

\[
 \boxed{(-1)^{\nu(I,K)}},\qquad
 \nu(I,K)=\#\{(i,k)\in I\times K:i>k\}.          \tag{16}
\]

Equivalently, moving all pivot columns to the front has sign
`(-1)^(sum_h(i_h-h))`.  Formula (16) is the column-sorting sign that must
be retained in any Cauchy--Binet or confluent-Vandermonde proof.

## 4. Structural upper bounds

The canonical Laurent space is

\[
 \bigoplus_{v=0}^s
 \langle p^jE^v:-n_v\le j<n_v\rangle,
 \quad n_v=2(s-v)+1.                              \tag{17}
\]

Deficits zero and one give two independent functionals, both in the
`v=0` block.  Retaining only `d>=2` therefore has rank at most `R-2` on
each complete old layer.  The current layer has only `D-1=2s` rows.  From
(9) the exact structural upper chain is consequently

\[
 RB-F_s+j(R-2)\quad(0\le j\le s),
 \qquad
 RB-F_s+s(R-2)+2s.                                \tag{18}
\]

Thus a nonzero minor at every step proves equality; modular reduction of
the exact rational matrix (4) is a characteristic-zero certificate for
each fixed `s`.

## 5. What the Cauchy--Vandermonde attempt gives, and where it stops

Apply the Rees change `x=tw`, `lambda=t^(-1)` and then the fixed-`v`
Taylor change of Notes 1064--1066.  Every maximal term of a minor of
(12) is supported on the two parity Ferrers boards

\[
 y^j(e^y-1)^v.                                    \tag{19}
\]

Changing `(e^y-1)^v` to `e^{vy}` is unitriangular.  Once a Ferrers
matching has been fixed, its nonzero factor is therefore the confluent
Vandermonde

\[
 {\prod_{v=0}^s\prod_{j=0}^{\mu_v-1}j!
   \over\prod_{i=0}^{K-1}i!}
 \prod_{0\le u<v\le s}(v-u)^{\mu_u\mu_v}.        \tag{20}
\]

All factors in (20) are positive in the declared node order.  The only
remaining sign is the chart/Taylor sign from Note 1066 followed by the
explicit column-sort sign (16).

For PHF one deletes a single row and column, and the weighted-window lemma
selects a unique maximal matching.  Here `s` successive rectangular
layers are present.  Several equal-weight matchings survive and their
Pluecker coefficients come from different honest source relations.  A
proof that their signed sum is nonzero is not presently available.  This
is the exact point at which merely citing the one-pointed PHF determinant
would be invalid.  In particular, the tempting construction from constant
source combinations fails: on pages `s=1,...,5` its first-jet increments
are much smaller than `R-2`; the necessary pivots genuinely use several
radial source coefficients and the rectangular relation tail.

Accordingly, (20) identifies the correct Cauchy--Vandermonde factors but
does not yet prove (14) for arbitrary `s`.

## 6. New pressure test at the fifth page

Exact rational entries reduced modulo the good prime `1000003` give

\[
\begin{array}{c|c|c|c|c}
s&N_s&R&B&F_s\\ \hline
5&112&72&41&1220.
\end{array}
\]

The complete rank chain of (7) is

\[
 \boxed{1732\to1802\to1872\to1942\to2012
              \to2082\to2092}.                  \tag{21}
\]

Thus all five old layers gain `R-2=70`, and the current ten rows gain ten.
Because the entries are reductions of (4), every arrow in (21) exhibits a
nonzero rational minor.  This proves (14) at `s=5`; it is evidence, not an
all-parameter proof.

## 7. Verification

Run

```text
python tools/check-general-stable-boundary-symbol.py 1 2 3 4
python tools/check-general-stable-boundary-symbol.py 5
```

The first command is the quick audit.  The fifth-page pressure test is
larger and takes about one minute on the current machine.  The checker uses
all honest rectangular types, the exact Newton/Stirling formula (4), and
only reduces modulo the prime after constructing those entries.
