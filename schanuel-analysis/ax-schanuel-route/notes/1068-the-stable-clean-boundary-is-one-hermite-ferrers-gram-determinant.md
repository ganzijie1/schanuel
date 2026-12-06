# The stable clean boundary is one Hermite--Ferrers Gram determinant

Status: this note gives an all-`s` **exact reduction**, not yet an all-`s`
nonvanishing proof.  Notes 1064--1066 already prove the Smith memory

\[
 M_s=s^2+3s+1.
\]

Consequently every stable clean page has a finite rational interface.  The
only remaining positive-endpoint assertion is reduced below to the strict
positivity of one canonically defined `2s x 2s` Hermite--Ferrers Gram
determinant.  The definition has no pivot, basis, or column-order ambiguity.
It also separates the still missing statement from the already proved tail,
gauge, and Smith assertions.

## 1. The universal stable interface

Fix `s>=1` and put

\[
 D=2s+1,\qquad R=2(s+1)^2,\qquad
 B=M_s=s^2+3s+1,\qquad d_0=2s^2+10s+2.             \tag{1}
\]

Use every honest endpoint type

\[
 {cal F}_s=\{(a,r,v):0\le r\le a,\ a+r+2v\le D\} \tag{2}
\]

and source columns `(u,c)`, `0<=u<B`, `c in F_s`.  Thus no unsaturated
square chart is inserted into the actual source lattice.  For `c=(a,r,v)`
write

\[
 g_c(t,w)=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
                 (e^{tw^2}-1)^v.                  \tag{3}
\]

Let

\[
 \kappa_c(d,k)=[T^kw^d]g_c(\log(1+T),w),          \tag{4}
\]

with `kappa=0` for `k<0`.  Every entry is rational.  More explicitly, if
`{ell brace v}` and `s(k,m)` denote Stirling numbers of the second and
signed first kind, respectively, then

\[
\begin{split}
[t^mw^d]g_c
={}&\sum_{\substack{0\le\alpha\le r,\ \ell\ge v,\ \beta\ge0\\
 m=r+\alpha+\beta+\ell\\
 d=a+r+\alpha+\beta+2\ell}}
 {r\choose\alpha}2^{r-\alpha}(-1)^\beta
 {a+\beta-1\choose\beta}
 {v!\,{\ell\brace v}\over\ell!},                \tag{5}\\
\kappa_c(d,k)
={}&\sum_{m=0}^k[t^mw^d]g_c\,{m!s(k,m)\over k!}. \tag{6}
\end{split}
\]

At `a=0`, the binomial in (5) is interpreted as `1` for `beta=0` and
`0` otherwise.  Define the normalized row

\[
 H_{q,d}(u,c)=\kappa_c(d,q-u).                     \tag{7}
\]

The complete old matrix is

\[
 A_s=\begin{pmatrix}
 H_{q,d}:0\le q<B,\ 0\le d<d_0\\
 H_{q,d}:B\le q<B+s,\ 2\le d<d_0
 \end{pmatrix},                                   \tag{8}
\]

and the current positive matrix is

\[
 C_s=(H_{B+s,d})_{2\le d\le2s+1}.                 \tag{9}
\]

The row and column orders in (8)--(9) are lexicographic in the displayed
indices, and the types in (2) are ordered lexicographically `(a,r,v)`.

Notes 1061 and 1066 imply unconditionally that (8) contains every old
positive constraint.  Indeed the pointed tail estimate gives, for
`d>=d_0`, a recurrence coefficient divisible by `T^s`, so every omitted
row falls back to `q<B`.  Restoring `(1+tw)^L` and changing Newton
coordinates are unipotent on (8); the only apparently missing rows
`H_(q,0),H_(q,1)` vanish entrywise for `q>=B`.  Thus (8)--(9), rather than
an asymptotic or sampled matrix, are the exact stable boundary problem.

## 2. First quotient the old boundary, canonically

Put `n=B|F_s|` and let

\[
 K_s=\ker_{\mathbb Q}A_s\subset\mathbb Q^n.       \tag{10}
\]

There is a canonical rational orthogonal projector onto this kernel:

\[
 P_s=I_n-A_s^T(A_sA_s^T)^+A_s.                    \tag{11}
\]

Here `+` is the Moore--Penrose inverse over `Q`; equivalently, replace
`A_s` by its unique reduced-row-echelon matrix with zero rows removed and
use the ordinary inverse of its row Gram matrix.  Hence (11) is a rational
matrix and is independent of which old rows or pivot minor were used during
elimination.  It satisfies

\[
 P_s^2=P_s=P_s^T,\qquad \operatorname{im}P_s=K_s. \tag{12}
\]

Define the `2s x 2s` matrix

\[
 \Gamma_s=C_sP_sC_s^T                              \tag{13}
\]

and its determinant

\[
 \boxed{\Delta_s=\det\Gamma_s}.                   \tag{14}
\]

This is the promised unique determinant **in the fixed honest source
coordinates (2)**.  It is not affected by a choice of basis of `K_s` or by
the order in which Gaussian elimination happens.  Replacing (2) by a
different redundant presentation can change the numerical Gram determinant,
because it changes the Euclidean metric on the source; only its vanishing or
strict positivity, equivalently the quotient rank, is presentation
invariant.  If `Z_s` is any matrix with
orthonormal columns spanning `K_s` over `R`, then

\[
 \Gamma_s=(C_sZ_s)(C_sZ_s)^T.                     \tag{15}
\]

Therefore

\[
 \boxed{\Delta_s>0
 \iff \operatorname{rank}(C_s|_{K_s})=2s.}        \tag{16}
\]

In particular its sign is fixed: it is positive when nonzero.  This avoids
the recurring error of proving a nonzero minor in one column order and then
silently changing the sign when the Ferrers columns are sorted.

For an entirely rational version, let `N_s` be the unique free-variable
kernel basis obtained from the reduced row echelon form of `A_s`.  Then

\[
 P_s=N_s(N_s^TN_s)^{-1}N_s^T                       \tag{17}
\]

and

\[
 \Delta_s={\det((C_sN_s)(N_s^TN_s)^{-1}
                         (C_sN_s)^T)}.             \tag{18}
\]

Clearing the positive square denominator `det(N_s^TN_s)` does not change
the sign.

## 3. Why this is a Hermite--Ferrers determinant

Equations (5)--(9) show directly that `A_s` and `C_s` are coefficient
matrices of the finite family

\[
 T^u\log(1+T)^r w^{a+r}(2+\log(1+T)w)^r
 (1+\log(1+T)w)^{-a}
 (e^{\log(1+T)w^2}-1)^v.                          \tag{19}
\]

The support inequalities in (5) are lower-set inequalities: after the
parity split `d=2i+epsilon`, an entry can occur only on the final Ferrers
interval `i>=j+v`.  The old rows in (8) delete the first `B+s` horizontal
levels except for the two pointed holes `d=0,1` in each boundary layer.
The rows (9) are precisely the next Ferrers rim of length `2s`.

There is also the type-I Hermite description.  Summing a fixed deficit
row over `q` changes (19), by grouping equal log powers, into

\[
 \sum_{\ell=0}^{d}\log(1+T)^\ell P_{d,\ell}(T),   \tag{20}
\]

where the `P_(d,ell)` are polynomials supplied compatibly by the same
source vector.  Thus `C_sP_s` is exactly the residual coefficient map of
the compatible Hermite--Pade tower after all earlier Ferrers coefficients
have been killed.  Formula (14) is its basis-free Gram determinant in the
fixed honest presentation, and (5) gives it Ferrers support.  This is a
Hermite--Ferrers **support reduction**, not yet an identification with a
closed confluent-Vandermonde determinant.  It is stronger and more precise than invoking normality of an
unconstrained Hermite--Pade table: the projector `P_s` retains the actual
cross-depth compatibility.

Cauchy--Binet applied to (15) gives

\[
 \Delta_s=\sum_{|J|=2s}\det((C_sZ_s)_J)^2.         \tag{21}
\]

Hence no cancellation between different Ferrers minors is possible.
To prove (14) positive it is enough to exhibit one nonzero sorted Ferrers
minor; conversely positivity proves that at least one such minor exists.
Equation (21) is the exact place where a future pointed
confluent-Vandermonde argument must enter.

### An explicit diagonal Pade seed

The first part of such a minor can in fact be written in closed form.  For
each current deficit

\[
 2\le d\le D=2s+1,                                \tag{22}
\]

the two honest types

\[
 c_d=(d,0,0),\qquad c'_d=(d-2,0,1)                \tag{23}
\]

belong to `F_s`.  At their first common deficit one has the exact identities

\[
 [w^d]g_{c_d}=1,\qquad [w^d]g_{c'_d}=t.           \tag{24}
\]

Both generators have zero coefficients at every deficit smaller than `d`.
Consequently source polynomials `P(T),Q(T)` on the two columns (23) give

\[
 [w^d]\{P(T)g_{c_d}+Q(T)g_{c'_d}\}
   =P(T)+\log(1+T)Q(T).                            \tag{25}
\]

Put `m=B-1`, `n=s`.  The explicit log--Pade denominator

\[
 Q_{m,n}(T)=\sum_{j=0}^n
 {n\choose j}{m\choose j}{m+n\choose j}^{-1}T^j \tag{26}
\]

and the degree-`m` Taylor cancellation polynomial `P_(m,n)` satisfy

\[
 P_{m,n}(T)+\log(1+T)Q_{m,n}(T)
 =\epsilon_{m,n}T^{B+s}+O(T^{B+s+1}),             \tag{27}
\]

where

\[
 \epsilon_{m,n}=(-1)^{B+s+1}
 {((B-1)!)^2(s!)^2\over(B+s-1)!(B+s)!}\ne0.       \tag{28}
\]
Both degrees are `<B`.  Hence (23)--(28) produce, for every `d` in (22),
an honest source vector which kills all rows of radial degree `<B+s` at
every deficit `<=d`, and whose current value at deficit `d` is the same
nonzero number `epsilon_(m,n)`.  Ordered by increasing deficit, these
`2s` seeds have diagonal current matrix

\[
 \epsilon_{B-1,s}I_{2s}                            \tag{29}
\]

before the higher-deficit equations are imposed.

There is also an exact interpolation statement behind the correction
step.  Modulo `T^(B+s)`, the map

\[
 (P,Q),\quad \deg P,\deg Q<B,
 \longmapsto P+\log(1+T)Q                         \tag{30}
\]

is onto.  Indeed `P` controls the first `B` coefficients.  On the last `s`
coefficients, restrict `Q` to the monomials
`T^(B-s),...,T^(B-1)`.  Apart from row and column signs the resulting
matrix is the Cauchy matrix

\[
 \left({1\over s+i-j}\right)_{0\le i,j<s},         \tag{31}
\]

whose determinant is

\[
 {\displaystyle\prod_{0\le i<k<s}(k-i)^2
  \over
  \displaystyle\prod_{i,j=0}^{s-1}(s+i-j)}
\quad\text{up to the declared checkerboard sign}, \tag{32}
\]

and is nonzero.  Thus arbitrary old jets can be removed one deficit at a
time as long as the two types (23) exist.

This proves a concrete triangular lift through all deficits `d<=D`.  It
also pinpoints the obstruction rather than hiding it in (14): for

\[
 D<d<d_0                                             \tag{33}
\]

the types `(d,0,0)` and `(d-2,0,1)` no longer belong to `F_s`.  The
remaining rows must be removed by compatible combinations of the lower
types, using their rational `w`-recurrences.  The Smith/tail theorem only
starts at `d=d_0`, so it does not perform this intermediate lift.  Proving
that the corrections in (33) can be chosen without changing the diagonal
(29) is precisely the unresolved cross-depth compatibility theorem.  Once
that lift is proved, (29) gives a concrete summand in (21), with sorted-minor
sign

\[
 \operatorname{sgn}=\operatorname{sgn}
   (\epsilon_{B-1,s}^{,2s})=+1.                  \tag{34}
\]

## 4. Exact all-page equivalence

We can now state the remaining stable theorem without hiding any rank
assumption.

> **Stable-boundary equivalence.**  For a fixed `s>=1`, the current
> positive endpoint contributes all `2s` expected ranks modulo every old
> positive row if and only if `Delta_s>0`.

**Proof.**  By the finite-interface theorem, annihilating every old row is
exactly membership in `K_s`.  The current quotient is therefore the map
`C_s|_(K_s)`.  Its target has dimension `2s`; (15)--(16) say exactly that
this map is onto if and only if `Delta_s>0`.  QED.

Consequently the desired all-`s` stable positive-boundary theorem is now
the single statement

\[
 \boxed{\Delta_s>0\quad\text{for every }s\ge1.}    \tag{35}
\]

After support separation, reflection supplies an independent copy, so
(22) would give the total stable endpoint jump `4s`.  It would still not
cover the overlapping/pre-stable values of `L`, the terminal pages, or the
central arithmetic bridge.

## 5. What is proved and what remains

The following inputs are now theorems for every `s`:

1. Laurent rank `R=2(s+1)^2` and Smith defect
   `F_s=s(s+1)(3s^2+8s+7)/3`;
2. maximum Smith exponent `M_s=s^2+3s+1`;
3. the safe finite cutoff `d_0=2s^2+10s+2` supplied by the general
   valuation estimate (the exact recurrence may permit a smaller cutoff);
4. invariance of the interface under the actual unit gauge and Newton
   substitution;
5. equivalence of current surjectivity with the one determinant (14).

What is **not** proved here is (22).  The computations at `s=1,2,3,4`
show it in those four cases through the exact rank ledgers

```text
s=1: current positive gain 2,
s=2: current positive gain 4,
s=3: current positive gain 6,
s=4: current positive gain 8.
```

Those values motivate, but do not prove, the all-page statement.  The next
legitimate target is now narrower than generic Hermite--Pade normality:
lift the explicit seeds (23)--(29) through exactly the intermediate band
(33), using the rational `w`-recurrence, while preserving their lower
triangular current matrix.  This would identify a concrete nonzero summand
in (21).  Merely proving ordinary Hermite--Pade normality without this
cross-depth lift would not settle (35).
