# Note 1680. Bareiss preserves explicit column normalizations, but does not construct the primitive orbit--Hermite kernel

## 1. The answer

Bareiss exact division answers only half of the arithmetic question raised in
Note 1678.  For a fixed nested pivot chain it computes minors without
accumulating spurious powers of preceding pivots.  It therefore preserves
every **known exact column factor**, including the falling-factorial
normalization supplied by the Stieltjes--Cauchy formula.  It does not determine
the common divisor of all maximal minors, and hence does not by itself produce
the primitive orbit--Hermite kernel.

Let $A\in K[\Theta]^{m\times(m+1)}$ have full row rank and put

\[
 c_u=(-1)^u\det A_{\widehat u},\qquad
 g=\gcd(c_0,\ldots,c_m).                                    \tag{1.1}
\]

Bareiss computes every $c_u$ by exact divisions along a chosen chain.  The
primitive vector is nevertheless $(c_u/g)_u$, and obtaining $g$ still
requires all coordinates or an equivalent Smith/Fitting computation.

## 2. The normalization that bypasses the Fitting gcd

Suppose that a residual matrix has a known column factorization

\[
 A=\widehat A\,\operatorname{diag}(f_0,\ldots,f_m),
 \qquad f_u\in K^\times .                                   \tag{2.1}
\]

Then its cofactors satisfy

\[
 c_u=\left(\prod_{v\ne u}f_v\right)\widehat c_u,
 \qquad
 [c_0:\cdots:c_m]
 =\left[\frac{\widehat c_0}{f_0}:\cdots:
         \frac{\widehat c_m}{f_m}\right].                  \tag{2.2}
\]

Thus the product of all $f_v$'s is projectively common and disappears.  At a
fixed selected place, the remaining diagonal cost is only
$\max_u|\log|f_u||$, together with the normalized cofactor size.  Globally,
the exact invariant is the projective height of
$[1/f_0:\cdots:1/f_m]$; without a common-denominator lemma it is bounded by
$\sum_u h(f_u)$, not automatically by the largest individual height.  This
important integrality issue is separate from, and needs no assertion about,
the polynomial gcd $g$.

For the first quotient jet of Notes 1675--1677,

\[
 D_n(\beta)=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\beta
 = (\beta)_N\,\widehat D_n(\beta),\qquad N=ST,               \tag{2.3}
\]

up to the harmless choice between $(\beta)_N$ and
$\binom\beta N=(\beta)_N/N!$.  The Stieltjes--Cauchy normalization can
therefore be inserted before fraction-free elimination, and (2.2) shows that
its full product does not reappear in the projective auxiliary polynomial.

The same base pivot passes through the **entire** higher-jet tower.  The
reflection identity in the Stieltjes formula gives exactly

\[
 \frac{R_k(n,\beta)}{\binom\beta N}
 =(-1)^kA_N(\beta)\int_0^\infty
 \frac{s^\beta W_T(s)}{(x_n+s)^{k+1}}\,ds,                 \tag{2.3a}
\]

where $A_N(\beta)=\Gamma(N+1)/
\bigl(\Gamma(N-\beta)\Gamma(\beta+1)\bigr)$ is independent of $k$.  Thus there is no
row-dependent $(\beta-N)_k$ obstruction: $\binom\beta N$ is one legal column
factor at every level, and Bareiss can retain it throughout the Schur tower.

The $f_u$ in (2.1) are units of $K[\Theta]$.  Their removal is an
arithmetic/projective normalization, not polynomial Fitting saturation in
$\Theta$.  The two operations must not be conflated.

### 2.1 What the Cauchy lower bound now proves in the cofactor ledger

Note 1679 proves substantially more than the formal factorization (2.3).  For
fixed $S$, fixed positive distinct nodes, and

\[
 0<\beta_1<\cdots<\beta_S\le B\sqrt T,
\]

its exact positive Cauchy--Andreief integral gives

\[
 \det\!\left(\frac{D_n(\beta_j)}{\binom{\beta_j}{N}}\right)
 \ge cK_T^S\Delta(x)\Delta(\beta)
 T^{-S(S-1)/2}e^{-CT}.                                    \tag{2.4}
\]

This is already a lower bound for a **normalized full first-layer minor**,
not just a sign theorem.  Therefore, if the cofactor packet has $S$ rows
and $S+1$ ordered frequency columns all in this window, (2.4) applies to
every deletion whose remaining frequencies are distinct.  Combining (2.2)
and (2.4) gives a completely explicit projective cofactor ledger: the
falling-factorial product cancels projectively, each normalized cofactor has
the exponential lower bound (2.4), and only the coordinatewise reciprocals
$1/\binom{\beta_u}{N}$ remain.  No global Fitting gcd is needed for this
first-layer local statement; a global height ledger must still price their
joint denominator ideal.

What is **not** proved by Note 1679 is equally precise.  Theorem (2.4) does not cover
the stacked higher-jet Schur tower, a cofactor larger than the fixed
$S$-by-$S$ first layer, or the coefficient height of the resulting
$\Theta$-polynomials.  In particular it does not show that the raw
orbit--Hermite cofactors attain the target $O_S(T\log T+rS)$ height after
integral clearing.  Unknown polynomial content in $\Theta$ is no longer a
logical obstruction to writing this first-layer projective vector, but it
still matters quantitatively: without either saturating it or proving a
direct small-height construction, the only general bound is (4.3).  Thus the
selected-place estimate remains open at the passage from the proved
normalized first-layer minors to the full arithmetic auxiliary polynomial.

Note 1681 removes part of this qualification for two centres.  Using (2.3a)
and one confluent Cauchy determinant, it proves for every **fixed** tower depth
$L$ a full $2L$-by-$2L$ normalized determinant bound of linear exponential
cost $e^{-C_LT}$.  This shows that neither the common base pivot nor any fixed
number of higher jets creates an intrinsic $T^2$ loss.  It does not control
the regime needed by the full auxiliary construction, where $L$ grows on the
order of $T$.  The explicit fixed-box constants and partition ratios then
depend strongly on $L$, and no $O_S(T\log T+rS)$ normalized-cofactor height
theorem follows.  The remaining issue is the growing-depth normalized
determinant/cofactor ledger together with arithmetic clearing and
$\Theta$-content, not a row-dependent falling-factorial remainder.

## 3. What a chosen Bareiss chain returns

After a fixed row and column permutation, let the relevant leading principal
minors be nonzero.  With preceding pivot $p_{k-1}$, the Bareiss update is

\[
 a^{(k+1)}_{ij}
 =\frac{a^{(k)}_{kk}a^{(k)}_{ij}
              -a^{(k)}_{ik}a^{(k)}_{kj}}{p_{k-1}}.           \tag{3.1}
\]

Desnanot--Jacobi proves every division exact and identifies the new entries as
nested minors.  Applying (3.1) to each $A_{\widehat u}$ returns (1.1).
Applying it to only one deletion returns one coordinate and cannot decide
which of its factors occur in all other coordinates.

In the examples below, an intermediate pivot can contain $\Theta-1$ when
the gcd of all cofactors is $1$; conversely a common factor can first appear
after the early chain.  Exact division removes factors forced by nested
determinant identities, not factors defined by an intersection over all
maximal minors.

## 4. General degree and height ledger

For

\[
 A_{(n,t),(i,j)}=(i+j\alpha)^t b^{in}\Theta^{jn},
 \quad 0\le n<S,\quad0\le t<T,\quad0\le i,j<r,             \tag{4.1}
\]

put $m=ST$ and choose any $m+1$ columns.  Every raw cofactor has

\[
 \deg_\Theta c_u\le
 R:=T(r-1)\frac{S(S-1)}2.                                   \tag{4.2}
\]

This is the sum over the rows of the largest possible degree $n(r-1)$.
Fraction-free elimination attains the determinant bound without adding
intermediate pivot degrees.

A direct Leibniz estimate at every place gives, up to constants depending on
the fixed number field,

\[
 \begin{aligned}
 h(c_u)\ \le\ &\log(m!)+
 \frac{ST(T-1)}2\bigl(h(\alpha)+\log(2r)+O(1)\bigr)\\
 &+T(r-1)\frac{S(S-1)}2h(b)+O(m).                            \tag{4.3}
 \end{aligned}
\]

Mignotte's factor bound shows that division by the polynomial gcd changes
this only by $O(R)$ at the level of an upper bound.  Thus Bareiss plus
primitive division is an explicit construction, but its currently proved
height bound remains quadratic in $T$ for fixed $S$.  It does not give
$O_S(T\log T+rS)$.

This is a strict limitation of Bareiss as a proof method: exact divisibility
contains no Archimedean estimate for the surviving normalized minors.  A
sharper bound may follow from a Stieltjes--Cauchy representation, but it must
estimate those normalized minors and is not a consequence of (3.1).

## 5. Exact small ledgers

For two centres and **every** $T$, use the $2T+1$ columns

\[
 (i,0),\ 0\le i\le T,\qquad (i,1),\ 0\le i<T.                \tag{5.1}
\]

Only the $T$ rows at the second centre carry $\Theta$, and every column
has $j\le1$.  Hence every cofactor has degree at most $T$, a sharper
all-$T$ instance of (4.2).  At $(\alpha,b)=(2/7,3)$, exact computations
for $T=1,2,3,4$ give polynomial gcd $1$, primitive maximum degrees
$1,2,3,4$, and normalized rational coefficient bit heights
$2,10,21,34$.  The height values are finite evidence only.

At $(\alpha,b)=(5,2)$, two three-centre ledgers are:

| $(S,T)$ | columns | nonconstant nested pivot factors | cofactor gcd | maximum primitive degree |
|---|---|---|---|---:|
| $(3,1)$ | $(0,0),(0,1),(1,0),(1,1)$ | $\Theta-1,(\Theta-1)(\Theta-2)$ | $\Theta-1$ | 2 |
| $(3,2)$ | $(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0)$ | includes $(\Theta-1)^2$, then further $\Theta$-factors | $2\Theta(\Theta-1)$ | 8 |

For comparison, the two-centre $T=2$ packet (5.1) has a final chosen pivot
proportional to $19\Theta-27$, while the gcd of all five cofactors is $1$.
No rule reading primitive saturation from one pivot chain fits all cases.

## 6. Consequence for the main route

The falling-factorial normalization is genuine progress: it can be retained
exactly and projectively without its full raw product at a selected place.
Its global denominator tuple must still be priced.  Bareiss also
prevents fake powers of Schur pivots from entering the ledger.  What remains
is the height and selected-place lower bound for the **normalized** cofactors
at growing tower depth.  Global polynomial content remains necessary if one
wants the primitive $K[\Theta]$-kernel.

Thus Note 1678's obstruction is narrowed but not removed.  Schanuel's
conjecture is not proved here.

`tools/check-bareiss-primitive-kernel.py` verifies exact Bareiss divisions,
the column-factor cofactor identity, the two-centre packets through $T=4$,
and both three-centre ledgers.
