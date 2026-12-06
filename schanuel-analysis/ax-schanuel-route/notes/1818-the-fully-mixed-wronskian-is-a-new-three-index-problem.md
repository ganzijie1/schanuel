# The fully mixed Wronskian is a new three-index problem

## 1. The precise determinant

For a finite componentwise lower set `S` in `N^3`, consider the columns

\[
 f_{a,j,k}(z)=z^k(e^z-1)^a\log(1+z)^j,
 \qquad (a,j,k)\in S.                                             \tag{1.1}
\]

Put `N=|S|` and order the columns lexicographically by `(a,j,k)`.  The
initial Wronskian is

\[
 W(S)=\det\bigl(D^r f_{a,j,k}(0)\bigr)_
 {0\le r<N,\ (a,j,k)\in S}.                                      \tag{1.2}
\]

The full simplex is

\[
 S_L=\{(a,j,k):a+j+k\le L\},\qquad |S_L|={L+3\choose3}.           \tag{1.3}
\]

This note gives exact finite nonvanishing certificates and a deterministic
sign algorithm.  It does **not** prove `W(S) != 0` at all orders.  No
counterexample was found.

## 2. The exact integer matrix and column sign

The unitriangular identity

\[
 (e^z-1)^a=\sum_{i=0}^a(-1)^{a-i}{a\choose i}e^{iz}              \tag{2.1}
\]

is closed inside every componentwise lower set.  Each `(j,k)` block has
determinant one.  Therefore (1.2) is exactly equal, including sign, to the
determinant for the columns `z^k e^{az} log(1+z)^j` in the same index order.
Its entries are

\[
 A_{r,(a,j,k)}=
 {r!\over(r-k)!}j!\sum_{n=j}^{r-k}{r-k\choose n}s(n,j)a^{r-k-n}, \tag{2.2}
\]

with the usual zero convention.  Thus the matrix is integral.  Passing
from Taylor coefficients to ordinary derivatives multiplies row `r` by the
positive number `r!`, so it does not change the sign.  Any other column
ordering changes the sign by exactly the parity of its permutation from
the stated lexicographic order.

This completely controls normalization and ordering signs.  It does not
give a closed formula for the intrinsic sign of `W(S)`.

## 3. Why the tempting shifted triangular proof fails

Write

\[
 e^z-1=z+A(z),\qquad \log(1+z)=z+B(z),\qquad
 \operatorname{ord}_0A,\operatorname{ord}_0B\ge2.                 \tag{3.1}
\]

In a three-variable coefficient space, the transition
`t^k(u+A)^a(v+B)^j` indexed in rows and columns by the same lower set is
unitriangular by total degree.  The actual Wronskian is not that matrix:
its rows are the single integers `r=0,...,N-1`, after diagonal
specialization `t=u=v=z`.  Distinct multidegrees collide.

The smallest simplex already shows the missing step.  At `L=1` the columns
are

\[
 1,\quad z,\quad\log(1+z),\quad e^z-1.                            \tag{3.2}
\]

The last three all have initial term `z`, and the lexicographic determinant
is `-3`, not a unitriangular determinant with diagonal one.  A multilevel
collision lift would have to prove that diagonal compression preserves a
nonzero oriented volume.  That is precisely the new theorem still missing.

## 4. Exact full-simplex data

Exact integer elimination gives

| `L` | `N` | sign of `W(S_L)` | bit length of `|W(S_L)|` |
|---:|---:|:---:|---:|
| 0 | 1 | `+` | 1 |
| 1 | 4 | `-` | 2 |
| 2 | 10 | `+` | 30 |
| 3 | 20 | `-` | 224 |
| 4 | 35 | `-` | 961 |

The first two nontrivial values are

\[
 W(S_1)=-3,
 \qquad
 W(S_2)=640129280=2^8\cdot5\cdot7\cdot71443.                     \tag{4.1}
\]

The large prime already at `L=2` argues against importing the simple
confluent-Vandermonde product from Note 1290.  For `L=5,6,7,8`, with
`N=56,84,120,165`, two-prime modular determinants are nonzero.  This proves
the corresponding integer determinants are nonzero, although it does not
recover their real signs.

There is no simple sign pattern in the displayed order: the first signs are
`+,-,+,-,-`.  Accordingly, this note separates nonvanishing from sign
evaluation.

## 5. Exhaustive lower-set search

All componentwise lower sets of sizes at most `16` were enumerated and
checked by exact integer determinants.  The numbers of shapes at sizes
`1,...,16` are

```text
1, 3, 6, 13, 24, 48, 86, 160,
282, 500, 859, 1479, 2485, 4167, 6879, 11297.
```

None has zero determinant.  In addition, 250 deterministic random-growth
lower sets at each size `20,30,40,50` were checked modulo two independent
large primes; none vanished modulo both.  The shipped checker uses the
smaller reproducible exact range through size `12` and 50 random samples at
each larger size, keeping its runtime modest.  The complete stated scan is
reproducible with

```text
python tools/check-note1818-fully-mixed-wronskian.py --extended
```

The larger scan is evidence, not part of an all-order proof.

These computations support the following explicit conjecture:

> **Fully mixed lower-set conjecture.**  For every finite componentwise
> lower set `S` in `N^3`, the consecutive-row determinant `W(S)` in (1.2)
> is nonzero.

## 6. A genuinely mixed subfamily proved by inverse Riordan matrices

There is one nontrivial all-order positive result.  Put

\[
 Y=e^z-1,\qquad X=\log(1+z),                                    \tag{6.1}
\]

and take the three coordinate axes, in lexicographic order,

\[
 1,z,z^2,\ldots,z^K,X,X^2,\ldots,X^J,Y,Y^2,\ldots,Y^A.          \tag{6.2}
\]

> **Three-axis theorem.**  For every `A,J>=1` and `K>=0`, the initial
> Wronskian of (6.2) is nonzero.  Its sign is `(-1)^(KJ)`.  In particular,
> the two-axis case `K=0` is strictly positive.

Here is a self-contained proof.  Work first with ordinary coefficient
matrices truncated to size `N=A+J+K+1`:

\[
 U_{n,a}=[z^n]Y^a,
 \qquad V_{n,j}=[z^n]X^j.                                      \tag{6.3}
\]

Substitution by `Y` and by its inverse `X` gives `VU=UV=I`.  In the
temporary order `1,Y,...,Y^A,z,...,z^K,X,...,X^J`, left multiplication by `V`
turns the column matrix into

\[
 [I_{\{0,\ldots,A\}},V_{\{1,\ldots,K\}},(V^2)_{\{1,\ldots,J\}}]. \tag{6.4}
\]

Laplace expansion along the identity columns leaves

\[
 \det [V_{R,C_K},(V^2)_{R,C_J}],\quad
 R=\{A+1,\ldots,A+K+J\},\quad C_d=\{1,\ldots,d\}.               \tag{6.5}
\]

Let `q(z)=-log(1-z)` and

\[
 Q_{n,k}=[z^n]q(z)^k={k!\over n!}{n\brack k},                    \tag{6.6}
\]

where the bracket is an unsigned Stirling number of the first kind.  With
`D=diag((-1)^n)`, one has `V=DQD`, hence `V^2=DQ^2D`.

The matrix of unsigned Stirling numbers is totally nonnegative.  One direct
proof is its finite bidiagonal factorization.  If
`L_i(t)=I+tE_{i,i-1}`, its `n` by `n` truncation is

\[
 \prod_{h=1}^{n-1}\left(
 L_n(n-h)L_{n-1}(n-h-1)\cdots L_{h+1}(1)\right),                 \tag{6.7}
\]

in the displayed left-to-right order.  Every factor is totally
nonnegative.  Positive row and column scalings show that `Q`, and hence
`Q^2`, is totally nonnegative.

The solid minors needed below are strictly positive.  The Stirling
recurrence gives, by subtracting
`(A+r-1)` times row `r-1` from row `r` from bottom to top,

\[
 \det\left({A+r\brack i}\right)_{1\le r,i\le J}=(A!)^J.          \tag{6.8}
\]

Thus

\[
 \det Q_{R,C}=
 { (A!)^J\prod_{i=1}^J i!\over\prod_{r=1}^J(A+r)!}>0.            \tag{6.9}
\]

Expand the `Q^2` block in
`[Q_{R,C_K},(Q^2)_{R,C_J}]` by Cauchy--Binet and multilinearity.  A term
with intermediate set `M` vanishes if `M` meets `C_K`, because the first
block already contains every column `1,...,K`.  Every surviving `M` lies
strictly to the right of `C_K`; hence sorting the combined columns creates
no permutation sign.  Total nonnegativity makes every surviving summand
nonnegative.  The choice
`M={K+1,...,K+J}` is strictly positive by (6.9), both for the combined solid
minor and for `Q_{M,C_J}`.  Therefore the unsigned version of (6.5) is
strictly positive.

It remains to count signs.  Checkerboard conjugation contributes the row
and column signs in (6.5).  Moving from the temporary block order to (6.2)
moves the `A` positive powers of `Y` past `K+J` columns.  Modulo two the
total exponent reduces to

\[
 {K+J\choose2}+K+J+{K+1\choose2}+{J+1\choose2}+A(K+J)
 +A(K+J)\equiv KJ.                                               \tag{6.10}
\]

Ordinary derivative rows add only positive factorials.  This proves the
theorem with the claimed canonical sign.

This theorem includes pure powers on the `z` axis, but not Ferrers products
such as `z^kX^j`, `z^kY^a`, or interior columns with `a,j>0`.  Multiplication
of inverse-Riordan columns is not matrix composition, so the reduction to a
concatenated minor of `Q` and `Q^2` stops exactly there.

## 7. A positive-parameter obstruction to a generic proof

Introduce

\[
 z^k(e^{\alpha z}-1)^a\log(1+\gamma z)^j.                         \tag{7.1}
\]

For `S_2`, set `t=alpha/gamma` and remove the nonzero monomial powers of
`alpha,gamma`.  Exact symbolic elimination gives the remaining factor

\[
\begin{aligned}
P(t)={}&4t^{14}+114t^{13}+1530t^{12}+12495t^{11}+67668t^{10}
+253800t^9\\
&+675216t^8+1256940t^7+1584720t^6+1458432t^5+988416t^4\\
&-920160t^3-3628800t^2-3214080t-1036800,                         \tag{7.2}
\end{aligned}
\]

and

\[
 W_{\alpha,1}(S_2)=-256\alpha^{13}P(\alpha).                     \tag{7.3}
\]

Here `P(1)=-2500505<0`, whereas `P(11/10)>0`.  Hence a positive parameter
ratio in `(1,11/10)` makes the determinant zero.  General positivity in
`alpha,gamma`, or deformation from a convenient positive parameter, cannot
prove the target.  A proof at `(alpha,gamma)=(1,1)` must exploit the special
inverse-series identity

\[
                 \log(1+(e^z-1))=z.                               \tag{7.4}
\]

The checker certifies (6.3) without trusting a symbolic factorization: the
a priori degree is at most `35`, and it verifies the identity at 36 distinct integer
values of `alpha`.

## 8. Exact sign algorithm

For any fixed `S`, fraction-free Bareiss elimination gives a deterministic
integer recursion.  With `B^(0)=A`, previous pivot `p_{-1}=1`, and an exact
row swap whenever the current pivot is zero, set

\[
 B^{(q+1)}_{rs}=
 {B^{(q)}_{qq}B^{(q)}_{rs}-B^{(q)}_{rq}B^{(q)}_{qs}\over p_{q-1}}. \tag{8.1}
\]

Exact divisibility holds at every step.  If a pivot column has no nonzero
entry below it, the determinant is zero.  Otherwise the last pivot,
multiplied by `(-1)` for each row swap, is `W(S)`.  This controls the sign
exactly and reproducibly for every finite shape.  It is an algorithm, not a
closed all-order sign theorem.

The inverse-Riordan theorem shows that total positivity is useful before
the two column families are multiplied.  The next structural route is now
sharply isolated: turn the full inverse pair
`e^z-1` and `log(1+z)` into an exponential-Riordan, Neville-elimination, or
Lindstroem--Gessel--Viennot model whose diagonal collision map has nonzero
minors on every lower ideal.  The positive-parameter counterexample shows
that such a model, if it exists, is special to the inverse pair.

Run

```text
python tools/check-note1818-fully-mixed-wronskian.py
```

to verify the entry formula, determinant-preserving column transform, the
all-order mixed-axis reduction in finite symbolic instances,
full-simplex exact and modular data, exhaustive small lower sets, randomized
large lower sets, Bareiss sign recursion, and the parameter-ratio
obstruction.
