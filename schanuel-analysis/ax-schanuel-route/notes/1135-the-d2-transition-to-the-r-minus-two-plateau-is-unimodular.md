# The deficit-two transition to the `R-2` plateau is unimodular

## 1. Result

**Finite-Toeplitz warning.**  The unit minors below belong to the fixed
Hermite/polynomial inverse-packet symbol.  They do not assert that the same
packet columns successively pivot the truncated lower Toeplitz matrix.
Note 1136 gives an exact counterexample already at `s=1`: one packet
direction vanishes for every lower row `q<B` and first appears at `q=B`.
The theorem here organizes kernel principal parts and their leading wall
outputs; an exact lower complement must be chosen separately.

The square prefix of Note 1134 has size `s^2`.  Every remaining column of
the codimension-two chart `C_s^sharp` enters in the following disjoint
packets:

\[
 \begin{array}{c|c|c}
 \text{packet}&\text{columns}&\text{size}\\ \hline
 T_1&(2q,0,s-q),(2q,1,s-q),\ 1\le q\le s&2s\\
 T_2&(2q+1,0,s-q),\ 1\le q\le s& s\\
    &(0,0,v),(1,0,v),\ 1\le v\le s&2s\\
 U_j&(2j,0,v),(2j+1,0,v),\ 0\le v\le s-j-1
     &2(s-j),\quad1\le j\le s-1.
 \end{array}                                             \tag{1}
\]

Thus the source-layer increments after the square prefix are exactly

\[
 \boxed{2s,\ 3s,\ 2(s-1),\ 2(s-2),\ldots,2}.            \tag{2}
\]

They sum to

\[
 2s+3s+2\sum_{j=1}^{s-1}(s-j)=s^2+4s,                   \tag{3}
\]

and therefore

\[
 s^2+(s^2+4s)=2(s+1)^2-2=R-2.                           \tag{4}
\]

More importantly, every extension in (1) has an integer unit leading
minor.  With the row order prescribed below, the completed plateau minor
has sign

\[
 \boxed{\det\operatorname {in}\mathcal L_{\rm plateau}=(-1)^s.} \tag{5}
\]

## 2. Fixed-`q` quotient after the square packet

Fix `q>=1`, put `n=2q+1`, and write the Bernstein spine as

\[
 S_a=P_{a,0}=(p-1)^ap^{n-a},\qquad0\le a\le n.          \tag{6}
\]

The square packet in this block is

\[
 A_q=\{D_1^-\}\sqcup\{D_r^+,D_r^-:2\le r\le q\},      \tag{7}
\]

on the high rows `p^(n+2),...,p^(2n-1)`.  Its determinant is
`(-1)^(q-1)`.

Only one arm column remains, namely

\[
 D_1^+=(p-1)^np(p+1).                                   \tag{8}
\]

Eliminating its degree-`n+2` term by `D_1^-` gives the exact identity

\[
 D_1^+-D_1^-=-(p-1)^{n-1}p(p+1),                       \tag{9}
\]

whose degree is `n+1` and whose leading coefficient is `-1`.
For every spine column, the lowest term is

\[
 S_a=(-1)^ap^{n-a}+\text{higher powers of }p.           \tag{10}
\]

Equations (9)--(10) make all transition pivots explicit.

## 3. Atomic leading blocks and their signs

Append columns and matched rows in the following order:

\[
 \begin{array}{c|c|c|c}
 \text{columns}&\text{rows}&\text{where used}&\det\\ \hline
 (S_{n-1},D_1^+)&(p^1,p^{n+1})&T_1&-1\\
 S_n&p^0&T_2&-1\\
 (S_0,S_1)&(p^n,p^{n-1})&T_2&-1\\
 (S_{2j},S_{2j+1})&(p^{n-2j},p^{n-2j-1})&U_j&-1.
 \end{array}                                             \tag{11}
\]

The first row follows from (9) and the fact that `n-1=2q` is even.  The
other rows follow directly from (10).  Within this fixed polynomial-degree
filtration, lower coefficients occur below these pivots, so every displayed
determinant is the exact local packet Schur-complement determinant.  This
does not commute with assigning packets to finite radial source layers and
then truncating at `q<B`.

The Hermite factor

\[
 (e^{tw^2}-1)^v=(tw^2)^v+\cdots                         \tag{12}
\]

has leading coefficient `+1`.  Hence the different `v` blocks assemble
block triangularly without changing any of the signs in (11).

## 4. Global packet signs

At the end of the square prefix, Note 1134 gives

\[
 \epsilon_0=(-1)^{s(s-1)/2}.                            \tag{13}
\]

Packet `T_1` contains one `-1` atomic block for every `q=1,...,s`, so its
relative sign is `(-1)^s`.

For `T_2`, the `q=0` low pair contributes `-1`, the `q=s` top singleton
contributes `-1`, and every `1<=q<=s-1` block contains both and contributes
`(+1)`.  Thus the total relative sign of `T_2` is `+1`.

Finally `U_j` contains `s-j` spine pairs and has relative sign

\[
 (-1)^{s-j}.                                             \tag{14}
\]

After `U_1,...,U_J`, every cumulative minor is therefore a unit with sign

\[
 (-1)^{s(s-1)/2+s+Js-J(J+1)/2}.                         \tag{15}
\]

At `J=s-1`, its exponent is `s^2`, proving (5).

## 5. Why the packets exhaust `C_s^sharp`

For fixed `q>=1`, the square packet contains all arms except `D_1^+`.
Packets `T_1,T_2,U_1,...,U_(q-1)` contain that last arm and every spine
column `S_0,...,S_n`.  In the top block `q=s,v=0`, precisely `S_0,S_1`
are absent because they are the globally removed columns `c_0,c_1`.
For `q=0,v=s`, packet `T_2` supplies its two spine columns.  Hence (1) is
a disjoint partition of the complement of the square packet inside
`C_s^sharp`.

This proves both the count (4) and the unit minor at every transition
stage for arbitrary `s`.

## 6. Remaining finite-wall issue

The result is an all-`s` theorem for the inverse-packet `D`-symbol and its
prescribed Ferrers order.  Transport to the finite problem requires more
than a no-backflow check: truncation can move a packet pivot entirely onto
the wall, as the exact page-one relation of Note 1136 shows.  One must
construct a full packet-compatible basis of `ker T_B(D)` and prove the
target-row coloop property of its wall evaluation.  No additional
fixed-`q` chart determinant is missing, but the finite Toeplitz kernel/wall
coupling remains open.

## 7. Verification

Run

```text
python tools/check-d2-transition-chart-block.py --max-s 8
```

The checker verifies every fixed-`q` Schur extension over `Z`, the global
packet counts, all cumulative signs, and the final sign `(-1)^s`.
