# The total endpoint Smith defect has a confluent-Vandermonde proof

Status: this note proves, for every clean page `s`, the closed formula for
the **sum** of the intrinsic Smith exponents.  It also gives a rigorous
`s-1 -> s` defect recurrence.  The formula for the largest exponent is
reduced to one pointed Hermite--Ferrers cofactor proposition; it is not
claimed here.

Put

\[
 D=2s+1,\qquad R=2(s+1)^2,
\]

and retain the actual endpoint generators

\[
 g_{a,r,v}=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
                 (e^{tw^2}-1)^v,                 \tag{1}
\]

where `0<=r<=a` and `a+r+2v<=D`.  The rectangular family has the
canonical Laurent rank `R` from Note 1053.  We use the decreasing-`a`
saturated chart of Note 1059, so its square coefficient matrix represents
the intrinsic lattice rather than an accidentally smaller sublattice.

## 1. The amount of `t^{-a}` in the saturated chart

Fix `v` and write

\[
 n=D-2v=2q+1,\qquad
 F_{a,r}^{(n)}(p)=(p-1)^{a+r}(p+1)^r p^{n-a}.     \tag{2}
\]

The decreasing-`a` greedy basis has `2n=4q+2` elements.  Elementary
elimination, successively at `p=1` and `p=infinity`, gives the following
number `c_a(q)` of selected elements at level `a`:

\[
 c_a(q)=\min\!\left(a+1,
 1+\mathbf 1_{q\le a\le2q}
  +\mathbf 1_{q+1\le a\le2q-1}\right),
 \quad 0\le a\le2q+1.                            \tag{3}
\]

Indeed the zero order `a+r` supplies the first triangular end and the top
degree `n+2r` supplies the second.  After their extreme coefficients are
removed, only the overlap interval in (3) can supply a third pivot.  This
also proves directly that every rejected column is a combination of
selected columns with `a_b>=a`, which is the saturation assertion used in
Note 1059.

Summing (3) gives

\[
 \sum_a c_a(q)=4q+2,
 \qquad
 A(q):=\sum_a a c_a(q)=5q^2+3q+1.                \tag{4}
\]

Consequently, if `A_s` denotes the sum of all `a`'s in the full saturated
chart, then

\[
 A_s=\sum_{q=0}^s(5q^2+3q+1)
    ={(s+1)(5s^2+7s+3)\over3}.                   \tag{5}
\]

## 2. Rees scaling turns the determinant into a Wronskian

Set

\[
 x=tw,\qquad p=1+x,\qquad \lambda=t^{-1}.
\]

Then (1) becomes

\[
 g_{a,r,v}=t^{-a}f_{a,r}(1+x)(e^{\lambda x^2}-1)^v,
 \quad
 f_{a,r}(p)=p^{-a}(p-1)^{a+r}(p+1)^r.            \tag{6}
\]

Let `G_s(t)` be the `R x R` matrix whose rows are the coefficients of
`w^0,...,w^{R-1}` in a saturated chart.  Since
`[w^d]=t^d[x^d]`, (6) gives

\[
 \det G_s(t)=t^{T-A_s}\,\Delta_s(\lambda),
 \qquad T={R(R-1)\over2}.                        \tag{7}
\]

At fixed `v`, the Laurent functions `f_{a,r}` span an interval of length

\[
 m_v=4(s-v)+2.
\]

Their first `m_v` Taylor jets at `x=0` are nonsingular (equivalently, this
is the ordinary confluent Vandermonde for consecutive Laurent monomials).
A constant column change therefore makes their initial jets
`1,x,...,x^{m_v-1}`.  Terms beyond those initial jets have strictly smaller
`lambda`-degree in (7).

## 3. The top `lambda` coefficient is nonzero

Every `m_v` is even.  Separate the even and odd Taylor rows and put

\[
 n_v={m_v\over2}=2(s-v)+1,
 \qquad N=\sum_v n_v=(s+1)^2.
\]

The top `lambda` coefficient of `Delta_s` is, up to a nonzero rational
factor, the square of the `N x N` determinant

\[
H_s=\det\left(
 [y^{i-j}](e^y-1)^v
 \right)_{
 \substack{0\le i<N\\0\le v\le s,\ 0\le j<n_v}}
 .                                                \tag{8}
\]

This determinant is nonzero for every `s`.  To see this without numerical
specialization, regard its columns as the first `N` Taylor coefficients of

\[
 y^j(e^y-1)^v,\qquad 0\le v\le s,\quad 0\le j<n_v. \tag{9}
\]

Expanding `(e^y-1)^v` changes (9), by a unitriangular constant matrix, into

\[
 y^j e^{vy},\qquad 0\le v\le s,\quad 0\le j<n_v.  \tag{10}
\]

The Wronskian of (10) is the standard confluent Vandermonde.  Its nonzero
part contains

\[
 \prod_{0\le u<v\le s}(v-u)^{n_u n_v},           \tag{11}
\]

times nonzero factorial factors.  Hence `H_s != 0`.  This proves both the
upper bound and its attainment:

\[
 \deg_\lambda\Delta_s
 ={1\over2}\left(
 T-\sum_{v=0}^s {m_v(m_v-1)\over2}
 \right).                                        \tag{12}
\]

Notice that (8)--(11) are an all-`s` proof, not interpolation from the
first four pages.

## 4. The total Smith defect is now a theorem

Because the chart is saturated, the valuation of its determinant is the
sum `F_s` of the intrinsic Smith exponents.  Combining (5), (7), and (12),
and using

\[
 \sum_{v=0}^s {m_v(m_v-1)\over2}
 ={(s+1)(8s^2+13s+3)\over3},
\]

gives

\[
 \boxed{
 F_s={s(s+1)(3s^2+8s+7)\over3}}
 .                                                \tag{13}
\]

Thus the previously conjectural values `12,70,232,580` are instances of
one theorem.  In particular the rigorous shell recurrence is

\[
 \boxed{F_s-F_{s-1}=s(4s^2+5s+3)},               \tag{14}
\]

while the rank grows by

\[
 R_s-R_{s-1}=4s+2.                               \tag{15}
\]

## 5. Why this is not a Smith direct-sum recurrence

The full Smith multisets for adjacent pages do **not** always nest.  The
first failure is already visible in the exact/audited data: page `s=3`
has `17^2`, whereas page `s=4` has only `17^1`.  In signed-multiset form,
the transition `3 -> 4` removes one `17` and adds nineteen entries, for net
rank growth eighteen and net valuation growth `365-17=348`.

Therefore one cannot claim

\[
 G_s\simeq G_{s-1}\oplus(\text{shell}).
\]

Any genuine Smith recursion must permit elementary modifications between
the old block and the shell.  Formula (14) survives because determinants
see the total modification even though individual invariant factors move.

## 6. The one remaining local proposition for the maximum exponent

Let `C_s` be any decreasing-`a` saturated chart matrix and put

\[
 M_s=s^2+3s+1.
\]

The following pointed Hermite--Ferrers statement is now the single local
claim needed to upgrade the observed maximum formula to a theorem:

> **Pointed cofactor proposition `PHF(s)`.**  Every `(R-1)x(R-1)` minor of
> `C_s` has `t`-valuation at least `F_s-M_s`, and at least one such minor
> has valuation exactly `F_s-M_s`.

This is chart-independent because saturated chart changes are unimodular.
The determinantal-divisor identity then gives immediately

\[
 e_{R}(C_s)=v_t(\det C_s)-min v_t(\text{cofactors})=M_s. \tag{16}
\]

Unlike merely restating a desired inverse bound, `PHF(s)` is a finite
Ferrers/Hermite determinant problem: after the scaling (6), deleting one
row and one column produces the two parity matrices (8), with one pointed
row/column defect.  The lower bound is the corresponding assignment
inequality; equality is nonvanishing of one pointed confluent-Vandermonde
minor.  This is the precise next target.  No all-`s` proof of `PHF(s)` is
asserted here.

## 7. Mechanical audit

Run

```text
python tools/check-general-smith-defect-formula.py
```

The checker verifies the closed sums, the shell recurrence, the greedy
`a`-profile, the Hermite determinant (8), and its confluent-Vandermonde
change of basis for a range of symbolic page parameters.  These checks
audit the algebra; the proof of (13) is the all-parameter argument above.
