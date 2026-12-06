# The PHF bound is attained by one pointed confluent minor

Status: for every `s>=1`, this note constructs an actual cofactor of the
decreasing-`a` saturated endpoint chart whose valuation is exactly

\[
 F_s-(s^2+3s+1).
\]

Thus the equality half of `PHF(s)` in Note 1064 holds in all degrees.  In
combination with the assignment lower bound of Note 1065, this proves the
whole pointed cofactor proposition.  The proof is not an extrapolation from
the first endpoint pages.

Put

\[
 N=(s+1)^2,\qquad R=2N,\qquad M_s=N+s=s^2+3s+1.       \tag{1}
\]

We use the block order `v=0,1,...,s`; inside the block `q=s-v`, use the
decreasing-`a`, increasing-`r` greedy order of Note 1064.  Rows are ordered
by their coefficient degree `d=0,1,...,R-1`.

## 1. The pointed actual column

In the `v=0` block put `n=2s+1`.  After multiplying by the common `p^n`,
the unscaled columns are

\[
 F_{a,r}(p)=(p-1)^{a+r}(p+1)^r p^{n-a}.             \tag{2}
\]

The greedy basis contains

\[
 c_*=(a,r,v)=(s,s,0).                               \tag{3}
\]

Indeed, its two terminal boundary strings are

\[
 \begin{array}{ll}
 a+r=n:   &(a,r)=(n,0),(n-1,1),\ldots,(s+1,s),\\
 a+r=n-1: &(a,r)=(n-1,0),(n-2,1),\ldots,(s,s).
 \end{array}                                        \tag{4}
\]

The remaining selected columns have smaller vanishing order.  Formula (4)
also follows directly during the two-ended elimination proving the profile
in Note 1064: each displayed column supplies the next unoccupied endpoint
pivot.

Let `x=p-1`.  The Laurent space of this block is

\[
 p^{-n}\langle1,x,\ldots,x^{2n-1}\rangle .          \tag{5}
\]

Hence its canonical last Taylor column is exactly

\[
 h_*=p^{-n}x^{2n-1};                                \tag{6}
\]

it is not merely congruent to this function to finite order.  Only the two
strings (4) occur when (6) is expanded in the greedy basis.  Dividing by
`p^{-n}x^{n-1}` reduces that expansion to the unique decomposition

\[
 x^n=xA(z)+pB(z),\qquad z=p(p+1)=(x+1)(x+2),
 \quad \deg A,\deg B\le s.                          \tag{7}
\]

The coefficient of `F_{s,s}` is the coefficient of `z^s` in `B`.  To
compute it, use the involution `x'=-3-x`, which fixes `z`.  If

\[
 x^n=B(z)+xD(z),
\]

then

\[
 D(z)={x^n-(x')^n\over x-x'}
     ={x^n+(x+3)^n\over2x+3}.                       \tag{8}
\]

The first two terms at infinity are

\[
 D(z)=x^{n-1}+{3(n-1)\over2}x^{n-2}+O(x^{n-3}).      \tag{9}
\]

Since `B=x^n-xD` and `z^s=x^{n-1}+O(x^{n-2})`, (9) gives

\[
 \boxed{[z^s]B=-{3(n-1)\over2}=-3s\ne0}.            \tag{10}
\]

Thus the canonical last odd column has filtration weight exactly `s`, and
its weight-`s` term is the actual chart column (3), with coefficient `-3s`.
This proves the column assertion for every `s>=1`.

## 2. The pointed parity determinant

For `0<=v<=s` put

\[
 n_v=2(s-v)+1,
 \qquad \sum_v n_v=N.                               \tag{11}
\]

After the canonical Taylor change, columns of parity `epsilon` are

\[
 x^{2j+\epsilon}(e^{\lambda x^2}-1)^v,
 \qquad 0\le j<n_v.                                 \tag{12}
\]

Their row `d=2i+epsilon` is

\[
 \lambda^{i-j}[y^{i-j}](e^y-1)^v.                   \tag{13}
\]

Delete the last odd row `d=R-1=2N-1` and the canonical column

\[
 \ell_*=(v,j,\epsilon)=(0,2s,1).                    \tag{14}
\]

The even block remains the full `N x N` Hermite matrix.  The odd block is
the `(N-1)x(N-1)` matrix with multiplicities

\[
 \mu_0=2s,\qquad \mu_v=2(s-v)+1\quad(1\le v\le s). \tag{15}
\]

It is nonsingular.  Here is the precise argument, including the issue caused
by unequal multiplicities.  For each fixed `j`, the available `v` form an
initial interval.  On that interval

\[
 (e^y-1)^v=\sum_{k=0}^v(-1)^{v-k}{v\choose k}e^{ky} \tag{16}
\]

is an upper-unitriangular change of columns.  Reordering from node-major to
`j`-major before (16), and back afterwards, uses inverse permutations, so
their signs cancel.  The pointed matrix is therefore transformed with
determinant `+1` into the coefficient matrix of

\[
 y^j e^{vy},\qquad 0\le v\le s,\quad 0\le j<\mu_v. \tag{17}
\]

For `K=N-1`, its determinant is the positive confluent-Vandermonde product

\[
 \boxed{
 P_s={
  \displaystyle\prod_{v=0}^s\prod_{j=0}^{\mu_v-1}j!
  \over
  \displaystyle\prod_{i=0}^{K-1}i!}
 \prod_{0\le u<v\le s}(v-u)^{\mu_u\mu_v}>0.}        \tag{18}
\]

Indeed, the entry is `v^(i-j)/(i-j)!`; multiplying row `i` by `i!`
gives the standard derivative-normalized confluent Vandermonde.  Formula
(18) proves nonvanishing and fixes the sign for every `s`, including the
single missing column.

## 3. Cauchy--Binet returns to an actual chart cofactor

This step is needed: nonvanishing of a cofactor after a column change does
not by itself identify an actual lattice cofactor.

Let `F` be the unscaled actual greedy matrix and let `H=FU` be the canonical
Taylor matrix.  Delete the last row.  For an actual column `c` and canonical
column `ell`, complementary-minor Cauchy--Binet gives

\[
 \det F_{\widehat{R-1},\widehat c}
 =\sum_\ell
   (-1)^{c+\ell}\det(U)^{-1}U_{c,\ell}
   \det H_{\widehat{R-1},\widehat\ell}.             \tag{19}
\]

Among the canonical cofactors in (19), `ell_*` is the unique one of maximal
`lambda` degree: it deletes the largest odd Taylor label `j=2s`.  By (10),

\[
 U_{c_*,\ell_*}=-3s\ne0.                            \tag{20}
\]

Therefore no other term in (19) can cancel its leading coefficient.  The
actual cofactor obtained by deleting (3) has the same top `lambda` degree
as the pointed canonical cofactor.

For completeness, all signs in this passage are controlled.  With the
orders fixed above, the sign of its leading coefficient is

\[
 (-1)^{I_r+I_c+c_*+\ell_*}
 \operatorname{sgn}(\det U)\,(-1),                 \tag{21}
\]

where

\[
 I_r={N(N-1)\over2},
\]

and

\[
 I_c=\sum_{q=0}^s{(2q+1)(2q)\over2}
     +\sum_{0\le u<v\le s}o_u n_v,
 \quad o_0=n_0-1,\quad o_u=n_u\ (u>0).             \tag{22}
\]

These are exactly the row and column inversions needed to put even parity
before odd parity.  There is also a closed sign for the Taylor change.  If
`B_q` is the fixed-`v` matrix from the ordered greedy polynomial basis (2)
to `1,x,...,x^(4q+1)`, the same two-ended elimination used in (4) gives

\[
 \det B_0=-1,\qquad \det B_q=-\det B_{q-1};
\]

the `r=0` Bernstein string supplies the unit lower pivots and the two
terminal strings supply the next outer pivot pair.  Hence

\[
 \operatorname{sgn}\det U
 =\prod_{q=0}^s(-1)^{q+1}
 =(-1)^{(s+1)(s+2)/2}.                            \tag{23}
\]

Moreover `c_*=3s+1` and `ell_*=4s+1` in zero-based column indexing.
Substitution in (21)--(23) reduces the leading-coefficient sign to

\[
 \boxed{(-1)^{\lfloor s/2\rfloor}}.               \tag{24}
\]

Thus no unspecified `+/-` remains after the declared row and column sort.

## 4. Exact valuation

Let `D_s=deg_lambda Delta_s` be the full determinant degree from Note 1064.
Deleting (14) lowers it by exactly

\[
\delta_s=(N-1)-2s.                                 \tag{25}
\]

The deleted actual column has Rees weight `a=s`.  If `T=R(R-1)/2` and
`A_s` is the full column-weight sum, the valuation of the constructed
actual minor is therefore

\[
\begin{aligned}
 &(T-(R-1))-(A_s-s)-(D_s-\delta_s)\\
 &\qquad=F_s-(R-1)+s+(N-1-2s)\\
 &\qquad=F_s-(N+s)=F_s-M_s.                         \tag{26}
\end{aligned}
\]

Consequently

\[
 \boxed{\min_{(R-1)\text{-minors}}v_t\le F_s-M_s}  \tag{27}
\]

for every `s>=1`, with equality once the assignment lower bound of Note
1065 is applied.  Hence the largest intrinsic Smith exponent is

\[
 \boxed{e_R=s^2+3s+1\qquad(s\ge1).}                 \tag{28}
\]

## 5. Mechanical audit

Run

```text
python tools/check-phf-pointed-confluent-minor.py
```

The checker has an all-parameter symbolic ledger for (1), (9)--(10),
(25)--(26), and the parity-sign count.  It additionally constructs the
actual greedy chart, verifies the coefficient `-3s`, and compares the
pointed Hermite determinant with the closed product (18) in exact rational
arithmetic for representative pages.  The finite exact tests audit the
implementation; the proof of nonvanishing for arbitrary `s` is (16)--(18).
