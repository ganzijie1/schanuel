# The cross-depth lift is one finite Ferrers correction operator

Status: exact reduction of the only gap left by Note 1068.  The diagonal
log--Pade seeds are explicit and nonzero.  This note constructs the precise
linear operator which must lift them through the intermediate deficits
`D<d<d_0`, proves its Ferrers support and its exact support size, and states
the necessary and sufficient obstruction equation.  It does **not** yet
prove that this obstruction vanishes for every `s`.

## 1. Parameters and the already constructed seed

Fix `s>=1` and put

\[
\begin{gathered}
D=2s+1,\qquad B=s^2+3s+1,\qquad J=B+s=s^2+4s+1,\\
d_0=2s^2+10s+2,qquad K=s(s+4),\qquad J=K+1.       \tag{1}
\end{gathered}
\]

Use the honest source space

\[
 V_s=\mathbb Q^{B|\mathcal F_s|},\qquad
 |\mathcal F_s|=2{s+3\choose3},                    \tag{2}
\]

with columns `(u,a,r,v)` ordered lexicographically, `0<=u<B`.  Let
`H_(q,d)` be the exact normalized rational row (7) of Note 1068.

The log--Pade construction in that note, followed by increasing-deficit
correction using the Cauchy block (31), gives a completely explicit map

\[
 S_s:\mathbb Q^{2s}\longrightarrow V_s             \tag{3}
\]

with

\[
 H_{q,d}S_s=0\quad(0\le q<J,\ 0\le d\le D),        \tag{4}
\]

and, for rows `d=2,...,D`,

\[
 (H_{J,d}S_s)_{2\le d\le D}
   =\epsilon_s I_{2s},\qquad
 \epsilon_s=(-1)^{B+s+1}
 {((B-1)!)^2(s!)^2\over(B+s-1)!(B+s)!}\ne0.        \tag{5}
\]

The correction leading from the raw seeds to (3) is triangular in `d`:
at stage `d`, the two types `(d,0,0)` and `(d-2,0,1)` alter no smaller
deficit.  Thus (5) has the displayed positive column order, not merely an
unspecified permutation of it.

## 2. Corrections which preserve the diagonal seed

Let `L_s` be the low-preservation matrix

\[
 L_s=\begin{pmatrix}
 H_{q,d}:0\le q<J,\ 0\le d\le D\\
 H_{J,d}:2\le d\le D
 \end{pmatrix}.                                   \tag{6}
\]

Put

\[
 U_s=\ker L_s.                                     \tag{7}
\]

Adding any vector in `U_s` to a column of `S_s` preserves every old row of
deficit at most `D` and also preserves its current diagonal value (5).
Conversely, the difference of any two lifts with these properties belongs
to `U_s`.  Thus (7) is the exact correction space; it is not an auxiliary
enlargement.

Let `N_s` denote the unique free-variable kernel basis obtained from the
reduced row echelon form of `L_s` in the fixed source order.  Every allowed
correction has the form

\[
 N_sZ,\qquad Z\in
 \operatorname{Mat}_{\dim U_s,2s}(\mathbb Q).     \tag{8}
\]

## 3. The intermediate Ferrers band

Define the intermediate row matrix

\[
 E_s=(H_{q,d})_{D<d<d_0,\ 0\le q<J},              \tag{9}
\]

but delete its identically zero rows.  Formula (2) of Note 1061 gives

\[
 H_{q,D+r}=0\qquad q<\left\lceil{r\over2}\right\rceil. \tag{10}
\]

Here `1<=r<=d_0-D-1=2s(s+4)=2K`.  Hence the actual row labels in (9) are

\[
 \mathfrak E_s=
 \{(r,q):1\le r\le2K,\ \lceil r/2\rceil\le q<J\}. \tag{11}
\]

This is a paired Ferrers staircase: the rows `r=2k-1,2k` begin at radial
degree `k`.  Its number of slots has the closed form

\[
\begin{aligned}
 |\mathfrak E_s|
 &=2KJ-\sum_{r=1}^{2K}\lceil r/2\rceil\\
 &=2KJ-K(K+1)=KJ\\
 &=\boxed{s(s+4)(s^2+4s+1)}.                       \tag{12}
\end{aligned}
\]

Thus the unresolved band is finite and has an exact Ferrers shape.  Rows
`d>=d_0` are absent for a proved reason: the recurrence coefficient is
divisible by `T^s` and sends them back below `q=B`.  Rows `d<=D` are absent
because they were already solved in (4)--(5).

## 4. The Hensel equation and its obstruction

A full lift of the seed is a matrix

\[
 \widetilde S_s=S_s+N_sZ                           \tag{13}
\]

which also kills (9).  Therefore it exists if and only if the finite
Hensel equation

\[
 \boxed{(E_sN_s)Z=-E_sS_s}                         \tag{14}
\]

is soluble over `Q`.

This is more specific than the Gram-rank criterion of Note 1068.  Its
unknowns are only corrections which already preserve the entire low-depth
solution, and its target is only the genuine intermediate Ferrers band.

To display the obstruction without choosing complements, let `W_s` be the
unique free-variable kernel basis of

\[
 (E_sN_s)^T.                                       \tag{15}
\]

Then the finite obstruction matrix is

\[
 \boxed{\Omega_s=W_s^TE_sS_s}.                     \tag{16}
\]

It has `2s` columns, is supported on the Ferrers board (11), and

\[
 \boxed{\Omega_s=0
 \iff \text{the explicit diagonal seeds admit a full cross-depth lift}.}
                                                               \tag{17}
\]

The number of rows in this unreduced obstruction presentation is

\[
 \dim\operatorname{coker}(E_s|_{U_s})
 =|\mathfrak E_s|-\operatorname{rank}(E_sN_s),      \tag{18}
\]

an exact finite quantity.  It includes functionals which already vanish on
the whole image of `E_s`.  The genuine obstruction quotient is

\[
 {E_s(V_s)\over E_s(U_s)},                         \tag{19}
\]

and has dimension

\[
 \boxed{
 \operatorname{rank}E_s+operatorname{rank}L_s
 -\operatorname{rank}\binom{L_s}{E_s}.}            \tag{20}
\]

Indeed
`dim E_s(U_s)=rank(L_s;E_s)-rank L_s`.  Formula (20), rather than
the much larger raw row count, is the dimension of the genuine obstruction
space.

## 5. Two-prime finite ledger and the linear-size surprise

The exact coefficient matrices were reduced independently modulo
`1000003` and `1000033`.  Both primes give the same ledger:

| `s` | `dim V_s` | `rank L_s` | `rank E_s` | `rank(L_s;E_s)` | `rank E_s|U_s` | genuine quotient (20) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 40   | 24  | 14  | 36   | 12  | 2  |
| 2 | 220  | 78  | 92  | 164  | 86  | 6  |
| 3 | 760  | 176 | 306 | 472  | 296 | 10 |
| 4 | 2030 | 330 | 754 | 1070 | 740 | 14 |

Thus, in the first four pages, the genuine obstruction dimension is

\[
 \boxed{4s-2}.                                     \tag{21}
\]

This is a substantial compression: the raw Ferrers support has order
`s^4`, but the quotient relevant to lifting has only linear dimension in
the audited pages.  Agreement at two primes is an exact characteristic-zero
minor certificate for the displayed lower ranks, but the closed formula
(21) is still a conjecture until matching all-`s` upper bounds are proved.

To inspect the quotient, independent row bases of `L_s` and `E_s` were
chosen by deterministic modular RREF, and the `4s-2` relations in their
row-space intersection were computed.  Although individual supports depend
on this RREF chart, their union obeys the striking bounds

```text
s=1: 4 <= d <=  7,
s=2: 6 <= d <= 18,
s=3: 8 <= d <= 32,
s=4:10 <= d <= 50.
```

For `s=2,3,4`, the upper endpoint is exactly

\[
 R_s=2(s+1)^2;                                     \tag{22}
\]

for `s=1` it is `R_s-1`.  No audited genuine obstruction needs the long
tail `d>R_s`, even though the safe interface extends to `d_0-1`.  This
strongly suggests that the recurrence identities first quotient the raw
Ferrers board down to `D<d\lesssim R_s`, after which only `4s-2` pointed
compatibility functionals survive.  Neither support observation is yet an
all-`s` theorem.

For `s=1,...,4`, the independently proved stable boundary ranks imply that
the explicit seed class satisfies all these compatibility functionals, so
its obstruction (16) vanishes.  The new target is therefore not
surjectivity of `E_s|U_s`--which the table disproves--but an all-`s`
identification of the `4s-2` intersection functionals and a proof that the
Pade boundary data (5) annihilate them.

Run

```text
python tools/check-cross-depth-lift-ledger.py 1 2 3 4
python tools/check-cross-depth-lift-ledger.py --supports 1 2 3 4
```

The first command gives the rank table modulo `1000003`; importing
`audit(s, prime=1000033)` gives the independent second-prime ledger.  The
second command reports deterministic support ranges for a basis of the
row-space intersection.

## 6. Recurrence interpretation

Choose the decreasing-`a` saturated chart and let

\[
 G_s=(h_0^T,\ldots,h_{R-1}^T)^T,
 \qquad c_d=h_dG_s^{-1}.                            \tag{23}
\]

For a source correction `x`, put `y=G_sx`.  The rows of (14) are exactly
the negative/low radial coefficients of

\[
 c_d(T)y(T),\qquad D<d<d_0.                        \tag{24}
\]

The conditions `x in U_s` say that the first `D+1` components of `y`
vanish to order `J`, and that their order-`J` components in deficits
`2,...,D` vanish as well.  Thus (14) is a genuine Hensel lifting problem
for the rational recurrence (19), with fixed boundary data (5).

The tempting argument "`G_s` is invertible, therefore choose the high
components of `y` freely" is invalid: `x` must be a polynomial of degree
`<B`, while `G_s^{-1}` has a pole of order `B`.  Truncating a formal
solution for `x` creates an error beginning at degree `B`, inside the old
boundary interval `B,...,J-1`.  This is precisely what (14) records.
Likewise, Smith memory alone kills `d>=d_0` but does not imply that (14) is
onto in the intermediate band.

## 7. Exact remaining theorem

The following statement is now sufficient for the all-`s` stable boundary:

> **Cross-depth Hensel theorem.**  For every `s>=1`, the obstruction
> class of the explicit seed in the genuine quotient (19) vanishes.

If it holds, (13) kills every old positive row by (4), (9), and the proved
tail recurrence, while (5) survives unchanged.  Hence the current positive
endpoint has rank `2s`; reflection gives total stable jump `4s`.

For `s=1,2,3,4`, the already verified stable boundary ranks imply this
vanishing.  Those four values do not prove the Hensel theorem.  The finite
ledger shows that `E_s|U_s` is not onto, so an attempted proof of blanket
surjectivity would be false.  A genuine all-page proof must identify the
apparently `4s-2` recurrence functionals and verify the Pade seed against
them, or construct a recurrence-compatible right inverse whose boundary
remainder is identically zero.  This is the sole local stable-boundary gap
left by the present reduction.

## 8. Sharper target: the intersection must not grow

Let `L_s^0` be `L_s` with the `2s` current rows
`H_(J,d), 2<=d<=D`, deleted.  The explicit Pade seed (3)--(5) proves for
every `s` that

\[
 \operatorname {rank}L_s-\operatorname {rank}L_s^0=2s. \tag{25}
\]

Indeed its columns annihilate `L_s^0`, while the current rows on them form
the nonsingular matrix `epsilon_s I_(2s)`.  The full cross-depth theorem is
therefore reduced to the pure row-space identity

\[
 \boxed{\operatorname {row}(E_s)\cap\operatorname {row}(L_s)
 =\operatorname {row}(E_s)\cap\operatorname {row}(L_s^0).} \tag{26}
\]

Equivalently,

\[
 \operatorname {rank}\binom{L_s}{E_s}
 -\operatorname {rank}\binom{L_s^0}{E_s}=2s.       \tag{27}
\]

The two-prime audit gives:

| `s` | `rank L_s^0` | `rank(L_s^0;E_s)` | current gain | old intersection | growth |
|---:|---:|---:|---:|---:|---:|
| 1 | 22  | 34   | 2 | 2  | 0 |
| 2 | 74  | 160  | 4 | 6  | 0 |
| 3 | 170 | 466  | 6 | 10 | 0 |
| 4 | 322 | 1062 | 8 | 14 | 0 |

The deterministic RREF relations also have empty support on every current
row in all four pages.  Thus the audit checks (26), not only a coincidental
dimension equality.

Filtering by the last `h` source shifts gives the current-row gains

```text
s=1: 1,2,2,2
s=2: 1,3,4,4,4,4
s=3: 2,5,5,6,6,6,6,6
s=4: 2,5,7,7,8,8,8,8,8,8.
```

The full `2s` gain is already visible in `s+1` terminal blocks in these
pages.  A last-block determinant alone has only `ceil(s/2)` gain, so the
present structural conjecture is an `(s+1)`-level triangular Hermite
determinant: its nonzero diagonal pivots should prove (27) directly,
without first classifying all `4s-2` old compatibility functionals.
