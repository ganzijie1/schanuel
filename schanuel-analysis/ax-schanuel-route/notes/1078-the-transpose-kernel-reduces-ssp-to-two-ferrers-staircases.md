# The transpose kernel reduces SSP to two Ferrers staircases

Status: this note gives an exact kernel recursion which would prove the
shifted Stirling profile `SSP(s)`, proves the polynomial/finite-difference
part of that recursion, and derives the defect
`delta_n` and its increment `ceil(3n/2)` from two explicit Ferrers
staircases.  The remaining step is isolated as the **two-staircase kernel
lemma** below.  That lemma is verified indirectly by the exact rank ledger
for `s<=5`, but is not yet proved for arbitrary `s`.  Thus the final
all-`s` full-rank assertion is conditional on one clearly stated lemma.

## 1. Transpose formulation

Fix a page `s`, a boundary prefix `X` (an old prefix or the final current
prefix), and the decreasing-`a` saturated chart.  Write

\[
 A_h(X)_{(q,d),(u,c)}
 =b_h(u)f_{q-u-h,d,c},                           \tag{1}
\]

where `c` is a saturated type,

\[
 f_{j,d,c}=[t^jw^d]F_c(t,w),\qquad
 b_h(u)=[t^h]\left({e^t-1\over t}\right)^u.     \tag{2}
\]

The level-`m` matrix in Note 1076 is

\[
 A^{\le m}(X)=\sum_{h=0}^m A_h(X).              \tag{3}
\]

It is more useful to transpose (1).  A row relation `lambda` belongs to
the left kernel precisely when, for every source node `u` and chart type
`c`,

\[
 \sum_{(q,d)\in X}\lambda_{q,d}
 \sum_{h=0}^m b_h(u)f_{q-u-h,d,c}=0.            \tag{4}
\]

All universal relations already present in the lower block are first
factored out.  Denote the resulting residual left kernel at distance `n`
by `K_n`.  Here

\[
 n=\max(k-m-1,0)                                \tag{5}
\]

after the `k`-th old layer, and

\[
 n=s-m                                           \tag{6}
\]

at the current prefix.  Formulae (5)--(6) are exactly the shifts appearing
in (8)--(9) of Note 1076.

The desired recursion is

\[
 K_{n-1}=\ker\bigl(\bar A_{m+1}:K_n\longrightarrow J_n\bigr),        \tag{7}
\]

where `J_n` is the next source-jet quotient and `bar A_(m+1)` is induced
by the new Stirling level after all lower polynomial jets have been
removed.  No choice of complements affects the rank in (7).

## 2. The induced map really is the `u^(m+1)` jet

The coefficient `b_h(u)` is a polynomial of degree exactly `h`, with

\[
 b_h(u)={u^h\over2^hh!}+O(u^{h-1}).             \tag{8}
\]

Consequently `b_0,...,b_m` and `1,u,...,u^m` span the same polynomial
space.  If `Delta g(u)=g(u+1)-g(u)`, then

\[
 \Delta^{m+1}b_h=0\quad(h\le m),\qquad
 \Delta^{m+1}b_{m+1}=2^{-(m+1)}.                \tag{9}
\]

Thus, modulo levels `0,...,m`, the next level is a nonzero scalar multiple
of the `u^(m+1)` jet.  Equation (7) can therefore be written intrinsically
as

\[
 \boxed{K_{n-1}=\ker\bigl(u^{m+1}:K_n\to J_n\bigr).}                 \tag{10}
\]

This proves the proposed level recursion at the polynomial-symbol level;
what remains is to identify its kernel on the radial/Hermite quotient.

There is no shortage of source nodes: `0<=m<=s` and
`B=s^2+3s+1>s+1`.  Hence evaluation of degree at most `s` polynomials on
`0,...,B-1` is injective.  In falling-factorial coordinates its first
`s+1` columns form the triangular Newton matrix

\[
 \bigl(u^{\underline j}\bigr)_{0\le u,j\le s},qquad
 \det=\prod_{j=0}^s j!\ne0.                    \tag{11}
\]

Together with the fixed-`v` Hermite factor of Note 1072, this gives the
confluent Vandermonde factor

\[
 \prod_v\prod_{j=0}^{\mu_v-1}j!
 \prod_{v<v'}(v'-v)^{\mu_v\mu_{v'}}\ne0.        \tag{12}
\]

Therefore neither coincident Newton nodes nor the Hermite confluence can
create an additional kernel.  Any remaining kernel is entirely in the
Ferrers incidence between radial deficits and saturated chart columns.

## 3. Two Ferrers staircases and the defect

Define two sets

\[
 \mathcal T_n=\{(i,j):1\le i\le n,\ 0\le j<i\},                    \tag{13}
\]

\[
 \mathcal H_n=\{(i,j):1\le i\le n,\ 0\le j<\lceil i/2\rceil\}.    \tag{14}
\]

Their `i`-th outer shells have respectively `i` and `ceil(i/2)` cells.
Thus

\[
 |\mathcal T_n|+|\mathcal H_n|
 =\sum_{i=1}^n\left(i+\left\lceil{i\over2}\right\rceil\right)
 =\sum_{i=1}^n\left\lceil{3i\over2}\right\rceil
 =\delta_n.                                      \tag{15}
\]

Equivalently,

\[
 \delta_n={n(n+1)\over2}+\left\lfloor{(n+1)^2\over4}\right\rfloor,
                                                               \tag{16}
\]

which gives

\[
 \delta_{2q}=3q^2+2q,qquad
 \delta_{2q+1}=3q^2+5q+2.                       \tag{17}
\]

Most importantly, deleting the outer shell gives

\[
 \boxed{\delta_n-\delta_{n-1}
 =n+\lceil n/2\rceil=\lceil3n/2\rceil.}         \tag{18}
\]

This derives both numerical patterns in Note 1076 without interpolation.

## 4. The one missing all-page lemma

> **Two-staircase kernel lemma `TSK(s)`.**  After quotienting the universal
> lower-block relations and applying the invertible Newton and confluent
> Vandermonde transformations (11)--(12), the residual transpose kernel at
> distance `n` has a basis
>
> \[
> \{e_{i,j}:(i,j)\in\mathcal T_n\}
> \sqcup
> \{h_{i,j}:(i,j)\in\mathcal H_n\}.             \tag{19}
> \]
>
> In this basis the induced `u^(m+1)` map has distinct nonzero pivots on
> the outer shell `i=n`, and its kernel is the span of the cells with
> `i<n`.

The pivot coefficients are expected to be products of a falling-factorial
factor from (11), the nonzero Hermite factor (12), and a signed binomial
coefficient from the decreasing-`a` chart.  Proving that the actual
radial/chart incidence can be ordered into this triangular form is the
unproved part.  Equations (8)--(12) prove that every proposed diagonal
factor outside that incidence is nonzero.

This formulation is stronger and more useful than merely asserting the
rank profile: it identifies the residual kernel and says exactly which
shell the next level removes.  Conversely its dimensions are forced by
the audited profile, so the ledgers for `s<=5` verify

\[
 \dim K_n=\delta_n,qquad
 \operatorname {rank}(K_n\to J_n)=\lceil3n/2\rceil                \tag{20}
\]

for every kernel occurring on those pages.  They do not prove the claimed
basis or triangular pivots for arbitrary `s`.

## 5. Conditional proof of `SSP(s)` and full rank at `m=s`

Assume `TSK(s)`.  Equations (10) and (19) give recursively

\[
 K_n\supset K_{n-1},qquad
 \dim K_n=\delta_n,qquad
 \operatorname {rank}(K_n/K_{n-1})
 =\lceil3n/2\rceil.                              \tag{21}
\]

For an old prefix, substitute `n=max(k-m-1,0)`.  Its deficiency is
`delta_n`, giving exactly

\[
 \rho_{s,m,k}=L_s+k(R-2)-\delta_{\max(k-m-1,0)}. \tag{22}
\]

For the current prefix, substitute `n=s-m` to obtain

\[
 \rho_{s,m,\mathrm {cur}}
 =L_s+s(R-2)+2s-\delta_{s-m}.                    \tag{23}
\]

Adding level `m+1` removes the outer shell, so its rank increment is

\[
 \delta_n-\delta_{n-1}=\lceil3n/2\rceil,        \tag{24}
\]

which is (12)--(13) of Note 1076.

Finally at `m=s` the current distance is `n=0`.  Both staircases are empty,
so

\[
 K_0=0,qquad \delta_0=0.                        \tag{25}
\]

Therefore the level-`s` current matrix has the full predicted rank, every
old layer has increment `R-2`, and the current layer has increment `2s`.
This proves `SSP(s)` and the stable positive boundary **conditional on
`TSK(s)`**.

## 6. What a complete proof must still show

It is enough to prove the following concrete triangular statement, with no
rank guesswork left:

1. Perform the fixed decreasing-`a` chart reduction block by block in `v`.
2. Apply Newton differences in the ordered nodes `u=0,...,B-1`.
3. Apply the confluent Hermite elimination in each `v` block.
4. Show that the surviving transpose rows are indexed by (13)--(14).
5. Order them by decreasing `i`; the `u^(m+1)` matrix must have nonzero
   diagonal entries on the `i=n` shell and zero entries into larger shells.

Steps 2--3 and all diagonal factors they contribute are already proved by
(9), (11), and (12).  Step 4, together with the zero pattern in step 5, is
the sole unproved Ferrers-incidence assertion.  An LGV proof may establish
it by giving the two staircases disjoint path families; a direct proof may
instead use repeated Pascal elimination on the polynomials

\[
 (p-1)^{a+r}(p+1)^r p^{2(s-v)+1-a}.              \tag{26}
\]

Until that reduction is written down uniformly, `m=s` full rank remains a
conditional theorem rather than a completed all-`s` proof.
