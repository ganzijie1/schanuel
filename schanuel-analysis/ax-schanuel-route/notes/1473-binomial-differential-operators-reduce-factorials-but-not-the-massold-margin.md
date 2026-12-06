# The exact denominator ledger of the binomial differential-operator matrix

## 1. The exact low-spectrum matrix

Put

\[
 B_m=\binom{\partial_t}{m}
     ={\partial_t(\partial_t-1)\cdots(\partial_t-m+1)\over m!}.
                                                               \tag{1.1}
\]

For the exponential-polynomial basis vector `t^k e^(jt)`, functional
calculus in the spectral parameter gives

\[
 b_{m,j,k}:=B_m(t^ke^{jt})|_{t=0}
 =\left.{d^k\over dz^k}\binom zm\right|_{z=j}.        \tag{1.2}
\]

We study `0<=j,k<=L<m`.  Since `binom(z,m)` vanishes at every integer
`0<=j<m`, all entries with `k=0` are zero.  They carry no denominator but
also show that one such row cannot recover the pure exponential columns.

Let

\[
 C_{m,j,r}=[X^r]\prod_{\substack{0\le a<m\\a\ne j}}(X+j-a)\in\mathbf Z.
                                                               \tag{1.3}
\]

Factoring the simple root `z-j` gives the exact integer formula

\[
 \boxed{b_{m,j,k}={k!C_{m,j,k-1}\over m!}}\qquad(k\ge1).       \tag{1.4}
\]

Equivalently, set `r=k-1`, `b=m-1-j`,

\[
 E_{j,b,r}=e_r\left(1,{1\over2},\ldots,{1\over j},
                    -1,-{1\over2},\ldots,-{1\over b}\right)
                                                               \tag{1.5}
\]

and

\[
 M_{m,j}=m\binom{m-1}{j}.
\]

Then

\[
 b_{m,j,k}=(-1)^b{k!\over M_{m,j}}E_{j,b,k-1}.        \tag{1.6}
\]

In particular the first nonzero derivative is especially simple:

\[
 \boxed{b_{m,j,1}={(-1)^{m-1-j}\over M_{m,j}}.}       \tag{1.7}
\]

This simple-root formula, rather than the formal order `m` of `B_m`, sets
the available smallness on the low spectrum.

## 2. Primitive numerator, denominator, and exact p-adic formula

Write a nonzero entry in lowest terms as `p_(m,j,k)/q_(m,j,k)`.  From
(1.4), with

\[
 d_{m,j,k}=\gcd(m!,k!C_{m,j,k-1}),                  \tag{2.1}
\]

one has exactly

\[
 p_{m,j,k}={k!C_{m,j,k-1}\over d_{m,j,k}},\qquad
 q_{m,j,k}={m!\over d_{m,j,k}}.                      \tag{2.2}
\]

Thus for every prime `p`, interpreting the valuation of zero as infinity,

\[
 v_p(q_{m,j,k})=
 \max\{0,v_p(m!)-v_p(k!)-v_p(C_{m,j,k-1})\}.         \tag{2.3}
\]

Formula (1.6) gives the equivalent cancellation-sensitive identity

\[
 v_p(q_{m,j,k})=
 \max\{0,v_p(M_{m,j})-v_p(k!)-v_p(E_{j,b,k-1})\}.    \tag{2.4}
\]

For `k=1`, no hidden cancellation remains:

\[
 v_p(q_{m,j,1})=v_p(m)+v_p\binom{m-1}{j}.            \tag{2.5}
\]

The second term is the number of base-`p` carries in
`j+(m-1-j)`, by Kummer's theorem, or explicitly

\[
 v_p\binom{m-1}{j}
 ={s_p(j)+s_p(m-1-j)-s_p(m-1)\over p-1}.             \tag{2.6}
\]

Let `Lambda_N=lcm(1,...,N)` and `psi(N)=log Lambda_N`.  Since
`Lambda_(m-1)^r E_(j,b,r)` is integral,

\[
 v_p(E_{j,b,r})\ge-r\lfloor\log_p(m-1)\rfloor.       \tag{2.7}
\]

Consequently

\[
 q_{m,j,k}\mid M_{m,j}\Lambda_{m-1}^{k-1},          \tag{2.8}
\]

and, more sharply prime by prime,

\[
 v_p(q_{m,j,k})\le
 v_p(M_{m,j})+(k-1)\lfloor\log_p(m-1)\rfloor.        \tag{2.9}
\]

One should retain both (2.3) and (2.9): the former is exact and sees
cancellation in the elementary symmetric sum; the latter is uniform but
can be very loose.

## 3. Three different denominator/content ledgers

For the nonzero window `0<=j<=L`, `1<=k<=L`, define

\[
 Q_{m,L}=\operatorname {lcm}_{j,k}q_{m,j,k}.          \tag{3.1}
\]

This is the least **full-matrix common denominator**.  It is not a typical
single-entry denominator.  If

\[
 G_{m,L}=\gcd_{j,k}|k!C_{m,j,k-1}|                  \tag{3.2}
\]

is the content after clearing by the raw operator denominator `m!`, then

\[
 \boxed{Q_{m,L}={m!\over\gcd(m!,G_{m,L})}.}          \tag{3.3}
\]

After clearing instead by the minimal denominator `Q_(m,L)`, the resulting
integer output vector has content exactly one.  Here this is stronger than
the general minimal-denominator assertion and uses a specific entry: since
`b_(m,0,1)=+/-1/m`, its raw numerator is `+/- (m-1)!`; hence
`G_(m,L)` divides `(m-1)!`, and in particular divides `m!`.  Equation
(3.3) becomes `Q_(m,L)=m!/G_(m,L)`, so the cleared content is
`G_(m,L)/G_(m,L)=1`.  Thus the large raw content in (3.2) has already been
spent in reducing `m!` to `Q_(m,L)`; it is not a second gain.

The `k=1` entries and (2.8) give the two-sided divisibility

\[
 \operatorname {lcm}_{0\le j\le L}M_{m,j}
 \mid Q_{m,L}
 \mid
 \operatorname {lcm}_{0\le j\le L}M_{m,j}\,
       \Lambda_{m-1}^{L-1}.                          \tag{3.4}
\]

In particular

\[
 \log Q_{m,L}\le
 \min\left\{\log(m!),
 (L-1)\psi(m-1)+
 \sum_{j=0}^L\log M_{m,j}\right\}.                  \tag{3.5}
\]

Using `psi(m)=O(m)` and the elementary binomial bound yields

\[
 \log Q_{m,L}
 =O\left(Lm+L^2\log{em\over L}\right),              \tag{3.6}
\]

as well as the unconditional cap `log Q_(m,L)<=log(m!)`.  Hence for fixed
`L`,

\[
                         \log Q_{m,L}=O_L(m)=o(m\log m).        \tag{3.7}
\]

This is a genuine factorial saving.  It must not be confused with an
archimedean small-value gain of the same original size.

## 4. Numerator height and the actual smallness

Let `H_N` denote the harmonic number.  From (1.5),

\[
 |E_{j,b,r}|\le{(H_j+H_b)^r\over r!}
              \le{(2H_{m-1})^r\over r!}.             \tag{4.1}
\]

Therefore

\[
 |b_{m,j,k}|\le
 {k(2H_{m-1})^{k-1}\over M_{m,j}}.                   \tag{4.2}
\]

If `h(p/q)=log max(|p|,q)` for a reduced rational, (4.2) gives

\[
 h(b_{m,j,k})\le \log q_{m,j,k}
 +\max\{0,\log k+(k-1)\log(2H_{m-1})-\log M_{m,j}\}.
                                                               \tag{4.3}
\]

The important converse is even simpler.  Every nonzero reduced rational
satisfies

\[
 W_{m,j,k}:=-\log|b_{m,j,k}|\le\log q_{m,j,k}\le\log Q_{m,L}. \tag{4.4}
\]

Thus a single nonzero **rational matrix entry** never has archimedean
smallness larger than its primitive finite-place charge.

The same statement holds in the rational constant-coefficient normal-only
toy model.  If `c_(j,k)` are integers and

\[
 S=\sum_{j,k}c_{j,k}b_{m,j,k}\ne0,                  \tag{4.5}
\]

then `Q_(m,L)S` is a nonzero integer, and hence

\[
                         -\log|S|\le\log Q_{m,L}.     \tag{4.6}
\]

For rational constants of common denominator `R`, the right side is
`log Q_(m,L)+log R`; for constants in one fixed number field it becomes
the corresponding Liouville/product-formula height.

This argument does **not** apply directly to the actual exceptional-
intersection construction.  There the first-layer coefficients are
sections in `K(V)`, typically products of an auxiliary coefficient with
coordinate functions on `V`.  Evaluation at the transcendental generic
point `p` does not turn such a section into an algebraic number.  Therefore
`Q_(m,L)S(p)` is generally only a complex value of a rational function,
not a nonzero algebraic integer, and (4.6) cannot be invoked.  Applying it
would assume precisely the arithmetic control the Schanuel argument is
trying to prove.

For `k=1`, the exact gain is

\[
 W_{m,j,1}=\log M_{m,j}.                              \tag{4.7}
\]

When `m` is much larger than `L`, Stirling's formula gives

\[
 \max_{j\le L}W_{m,j,1}
 =\log\left(m\binom{m-1}{L}\right)
 =(L+1)\log{m\over L}+O(L+\log m).                  \tag{4.8}
\]

It is **not** `m log(m/L)`.  The reason is geometric: `binom(z,m)` has a
simple zero, not a zero of multiplicity comparable with `m/L`, at each
low integer eigenvalue.  Higher `k` differentiates that simple root and
introduces harmonic sums; it does not restore the missing factor `m/L`.
Some special higher entries can cancel to zero, but an exact zero is a
kernel relation, not a nonzero value usable in a product-formula
contradiction.

## 5. Exact data from `m=20` through `m=200`

The checker exhaustively verifies every integer `20<=m<=200` for `L=5`
and `L=10`, and a displayed grid for `L=20`.  The following are natural
logarithms.  Here `qmax` is the largest single primitive denominator,
`Q` is (3.1), `hmax` is the largest reduced rational height, `Wmax` is the
largest nonzero archimedean smallness, and `G` is the raw `m!`-cleared
content (3.2).

| `m` | `L` | `log qmax` | `log Q` | `hmax` | `Wmax` | `log G` |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 5 | 29.164 | 33.495 | 29.164 | 12.357 | 8.841 |
| 40 | 5 | 71.543 | 78.053 | 71.543 | 17.101 | 32.268 |
| 80 | 5 | 156.344 | 165.459 | 156.344 | 21.313 | 108.215 |
| 120 | 5 | 239.329 | 248.098 | 239.329 | 23.831 | 209.714 |
| 160 | 5 | 308.932 | 328.941 | 308.932 | 25.569 | 326.544 |
| 200 | 5 | 402.988 | 415.510 | 402.988 | 26.927 | 447.722 |
| 20 | 10 | 29.164 | 34.593 | 29.243 | 16.039 | 7.742 |
| 40 | 10 | 73.607 | 88.544 | 78.490 | 23.959 | 21.776 |
| 80 | 10 | 185.687 | 200.053 | 188.970 | 32.378 | 73.620 |
| 120 | 10 | 296.316 | 317.216 | 305.315 | 37.086 | 140.597 |
| 160 | 10 | 416.374 | 433.326 | 416.374 | 40.371 | 222.159 |
| 200 | 10 | 519.416 | 543.973 | 519.723 | 42.897 | 319.259 |
| 40 | 20 | 73.607 | 90.741 | 78.490 | 30.948 | 19.579 |
| 80 | 20 | 186.940 | 225.179 | 197.902 | 46.804 | 48.494 |
| 120 | 20 | 309.124 | 363.150 | 328.733 | 56.343 | 94.662 |
| 160 | 20 | 451.588 | 503.025 | 471.285 | 62.871 | 152.459 |
| 200 | 20 | 608.540 | 644.527 | 627.687 | 67.841 | 218.705 |

At `m=200,L=10`, for example, the raw factorial cost is
`m log m` about `1059.7`, while `log Q` is `543.97`.  This finite ratio is
not an asymptotic constant: (3.7) proves that it tends to zero for fixed
`L`.  The same row also shows why finite data must not be extrapolated:
the actual `Wmax` is only `42.90`, far below both denominator heights.
The large reduced numerators account for most of the remaining height.

## 6. Several variables

Let

\[
 B_{\boldsymbol m}=\prod_{i=1}^d\binom{\delta_i}{m_i}
\]

act on

\[
 t^{\boldsymbol k}e^{\langle\boldsymbol j,t\rangle}.
\]

At the origin the output factorizes exactly:

\[
 b_{\boldsymbol m,\boldsymbol j,\boldsymbol k}
 =\prod_{i=1}^d b_{m_i,j_i,k_i}.                     \tag{6.1}
\]

For a single tensor entry, cross-coordinate cancellation is recorded by

\[
 v_p(q_{\rm tensor})=
 \max\left\{0,-\sum_i v_p(b_{m_i,j_i,k_i})\right\}. \tag{6.2}
\]

In particular `q_tensor` divides the product of the coordinatewise
primitive denominators, but can be smaller for one selected entry.

For the full cartesian windows, however, let `Q_i=Q_(m_i,L_i)`.  The
minimum `p`-adic valuation in each univariate window is `-v_p(Q_i)`.
If `v_p(Q_i)=0`, this minimum is exactly zero because the window contains

\[
 b_{m_i,0,1}={(-1)^{m_i-1}\over m_i}.                \tag{6.3}
\]

The choices in different coordinates are independent, so minima add and

\[
 \boxed{Q_{\rm full,tensor}=\prod_{i=1}^dQ_i.}       \tag{6.4}
\]

After clearing by this denominator the tensor output content is again one.
Likewise the heights and nonzero smallness add:

\[
 \log Q_{\rm tensor}=\sum_i\log Q_i,
 \qquad
 W_{\rm tensor}=\sum_i W_i\le\sum_i\log q_i.        \tag{6.5}
\]

Thus, at the level of individual rational tensor-matrix entries and
rational constant-coefficient combinations, a product of integer-valued
operators tensors both the gain and its finite-place bill.  Formula (6.4)
is only an operator-matrix denominator statement.  It does not control a
`K(V)`-valued kernel section after evaluation at a transcendental generic
point.

## 7. What this ledger does and does not decide at the Massold wall

The binomial basis solves one genuine bookkeeping problem: in a **fixed**
low spectral/Jordan window it reduces the operator-matrix common
denominator from the raw `m!` scale `m log m` to `O_L(m)`.  A rational
normal-only toy escape would require retaining an analytic gain

\[
                         W\asymp m\log(m/L)           \tag{7.1}
\]

while paying only that reduced height.  Equations (4.4)--(4.8) rule this
out only for rational or fixed-number-field constant combinations of the
displayed normal matrix.  In that toy model:

1. the guaranteed simple-root gain is only
   `Theta(L log(m/L))` when `m>>L`;
2. every nonzero rational entry obeys `W<=log q`, and every nonzero
   integral constant combination obeys (4.6);
3. the full common denominator already contains every `k=1` small-value
   denominator;
4. rational tensor-matrix entries add, rather than separate, these two
   ledgers;
5. exact zero outputs enlarge the kernel and do not yield a nonzero
   product-formula witness.

There are two unresolved interfaces.

First, (3.6)--(3.7) are asymptotic statements only when `L` is fixed (or
in another explicitly controlled slow-growth regime).  When `L=L(m)`
grows, the bound

\[
 \log Q_{m,L}\le\min\left\{\log(m!),
 O\left(Lm+L^2\log{em\over L}\right)\right\}         \tag{7.2}
\]

can already be of critical size.  The exact asymptotic of `Q_(m,L)` then
depends on simultaneous `p`-adic cancellation in the coefficients
`C_(m,j,k-1)` and in the raw content `G_(m,L)`.  The data through `m=200`
do not determine it, and this note makes no extrapolation.

Second, the actual first-layer vector lies over `K(V)`.  Clearing the
operator denominator leaves a section, not an algebraic integer.  A
structured kernel section can therefore still acquire unexpectedly small
value at the transcendental generic point; nothing in the rational matrix
ledger rules this out.  Conversely, the ledger by itself does not
guarantee such an escape.

The next precise interface is the **primitive saturated kernel lattice**
of the binomial-operator matrix over an integral model of `V`: one needs
Smith/content bounds for its generators, their pole divisors and adelic
norms, and a comparison between those norms and evaluation at `p`.  Only
after that extra arithmetic-geometric input could one decide whether a
structured kernel section produces a genuine Massold margin.  The
primitive content of that next-layer kernel lattice remains open here.

`tools/check-binomial-differential-operator-ledger.py` verifies (1.4),
(1.7), (2.2)--(2.9), (3.3)--(3.4), primitive output content, the complete
`m=20,...,200` scans stated above, and the exact tensor-product common-
denominator law.
