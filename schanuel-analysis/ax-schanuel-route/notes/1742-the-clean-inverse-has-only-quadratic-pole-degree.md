# Note 1742. The clean inverse has only quadratic pole degree

## 1. Result

Let

\[
 C_m(q,b)=([z^r u^k]A(z,u))_{0\le k,r<m}
\]

be the moving-cofactor coefficient matrix of Notes 1732 and 1740.  Over
`K=Q(b)`, its largest Smith invariant in the PID `K[q]` is, up to a unit,

\[
 \boxed{S_m(q)=q^{m-1}
  \prod_{d=1}^{m-1}(q^2-d^2)^{m-d}.}                    \tag{1.1}
\]

Consequently

\[
 \boxed{S_m(q)C_m(q,b)^{-1}\in K[q]^{m\times m},
 \qquad \deg S_m=m^2-1.}                               \tag{1.2}
\]

This is the inverse-height information which is invisible in the
determinant.  The determinant has collision degree
`m(m-1)(2m+5)/6=\Theta(m^3)`, but an inverse entry has total collision-pole
degree only `m^2-1`.

The bound is exact: no polynomial of smaller degree can be a common
denominator for the generic inverse.  Thus quadratic denominator degree is
both sufficient and necessary.

There is an analogous statement in the anchor variable.  Over `Q(q)[b]`,
the largest Smith invariant is

\[
 b^{\binom m2}(b-1)^{m(m-1)}.                           \tag{1.3}
\]

In particular the single explicit product

\[
 \mathcal S_m(q,b)=
 b^{\binom m2}(b-1)^{m(m-1)}S_m(q)                     \tag{1.4}
\]

clears every nonconstant denominator of `C_m^{-1}` over `Q(b,q)`.

This closes the pole-degree part of the desired additive inverse theorem.
It does **not** yet prove the optimal coefficient-height bound for the
polynomial numerator `\mathcal S_m C_m^{-1}`.

## 2. Exact local Smith profile at a collision

Fix an integer `d` with `|d|<m`, put `epsilon=q-d`, and let

\[
 h=h_d=\begin{cases}m-1,&d=0,\\m-|d|,&d\ne0.\end{cases} \tag{2.1}
\]

As in Note 1738, replace the `u`-coefficient rows by the derivative
functionals at `u=b^d`.  This is an invertible row transformation over
`Q(b)`.  Its row of order `ell` is the coefficient vector in `z` of

\[
 \partial_u^\ell A(z,b^d;d+\epsilon).
\]

The confluent collision argument gives, for `0<=ell<h`,

\[
 \epsilon^{h-\ell}\mid
 \partial_u^\ell A(z,b^d;d+\epsilon).                  \tag{2.2}
\]

Thus in the DVR `Q(b)[[epsilon]]` the transformed matrix has a
factorization

\[
 C'_m=
 \operatorname {diag}(\epsilon^h,\epsilon^{h-1},\ldots,
                       \epsilon,1,\ldots,1)H_d.         \tag{2.3}
\]

Note 1740 and the exact `q` factorization show

\[
 \nu_{q-d}\det C_m=\binom{h+1}{2}.                     \tag{2.4}
\]

The diagonal factor in (2.3) already has precisely this determinant
valuation.  Therefore `det H_d` is a DVR unit.  Equation (2.3) is an exact
local Smith decomposition, and the local exponents are

\[
 \boxed{0^{m-h},1,2,\ldots,h.}                          \tag{2.5}
\]

In particular the inverse pole order is `h`, not the triangular sum
`binom(h+1,2)` occurring in the determinant.

In fact the entire global Smith diagonal is now determined.  Number the
invariant factors increasingly as `s_1\mid\cdots\mid s_m`.  The local
profile (2.5), together with the absence of any other `q` factors, gives

\[
 \boxed{s_i(q)=q^{i-1}
  \prod_{d=1}^{i-1}(q^2-d^2)^{i-d}},\qquad 1\le i\le m, \tag{2.6}
\]

up to units in `Q(b)`.  Indeed, at `q=0` the exponent in `s_i` is `i-1`,
while at `q=\pm d` it is `\max(0,i-d)`, exactly the sorted version of
(2.5).  Taking `i=m` proves (1.1); multiplying all (2.6) recovers
`Delta_m`, which is an independent consistency check.

## 3. The anchor Smith profiles

At `b=0`, Note 1740 gives row factors

\[
 v_k={k(k-1)+(m-k-1)(m-k)\over2},\qquad 0\le k<m.      \tag{3.1}
\]

Their sum is the exact `b` valuation of the determinant.  After removing
them the residual determinant is therefore a unit, so these are the exact
local Smith exponents.  Their maximum is

\[
 \max_kv_k=\binom m2.                                   \tag{3.2}
\]

At `b=1`, use the `(1-u')` coefficient basis of Note 1740.  The row indexed
by `j` is divisible by

\[
 (b-1)^{j(j+1)},\qquad 0\le j<m.                        \tag{3.3}
\]

Again the sum of these exponents is the exact determinant valuation, hence
the residual matrix is a unit and the largest Smith exponent is

\[
 (m-1)m.                                                \tag{3.4}
\]

Since Note 1740 proves there are no other anchor factors, (1.3)--(1.4)
follow.

## 4. Numerator degrees

Put

\[
 N_m(q,b)=\mathcal S_m(q,b)C_m(q,b)^{-1}.               \tag{4.1}
\]

It is a polynomial matrix.  The row filtration of Notes 1739 and 1741
also prevents a hidden cubic degree in its numerators.  If

\[
 e_k=k(2m+1-2k),
\]

then an adjugate entry omitting row `k` has `q` degree at most
`deg Delta_m-e_k`.  Cancellation of `Delta_m/S_m` therefore gives

\[
 \deg_q (S_m C_m^{-1})_{r,k}\le m^2-1-e_k\le m^2-1.    \tag{4.2}
\]

Thus both denominator and numerator degrees are quadratic.  Exact
computations at `b=3` give the maximum coefficient bit heights and maximum
`q` degrees of `S_mC_m^{-1}`:

\[
\begin{array}{c|rrrr}
m&1&2&3&4\\ \hline
\text{coefficient bits}&1&2&9&21\\
\text{maximum degree}&0&3&8&15.
\end{array}                                             \tag{4.3}
\]

The degrees in the second row are exactly `m^2-1` for `m>=2`.

## 5. How the residue blocks use this inverse

For every middle layer `j`, the side block of Note 1732 is the product of

1. the coefficient matrix `C_m`;
2. evaluation of degree-`<m` polynomials at the consecutive nodes
   `alpha*j,1+alpha*j,...,(m-1)+alpha*j`;
3. the diagonal weights `1,b,...,b^(m-1)`.

The inverse of the evaluation factor is explicit.  Its `i`-th cardinal
polynomial is

\[
 {(-1)^{m-1-i}\over i!(m-1-i)!}
 \prod_{\substack{0\le a<m\\a\ne i}}
 (z-\alpha j-a).                                       \tag{5.1}
\]

Hence this factor costs only `O(m(h(alpha)+log m))` height per entry; the
`m-1` blocks do not multiply that cost because the inverse is block
diagonal.  The finite-difference elimination uses

\[
 \lambda_i=(-1)^{m+i}{m\choose i}b^{m-i},              \tag{5.2}
\]

again only `O(m(h(b)+log m))` height.

The zero-residue block is dual to the same `C_m`.  Note 1737 writes its
bivariate coefficient matrix as the product of `C_m` with the explicit
falling-factorial operator `mathscr L`; endpoint elimination and evaluation
at `0,alpha,...,(m-1)alpha` add only explicit Vandermonde, factorial,
`alpha`, `b`, and `b-1` factors of total quadratic height.  Thus no second
large determinant inversion is needed.

Consequently the full normalized clean-star inverse reduces to the single
polynomial numerator `N_m`.  If `H_m` denotes its logarithmic coefficient
height, the block formulas give the concrete bound

\[
 h(\text{clean certificate})
 \le B+H_m+O\!\left(m^2(h(\alpha)+h(b)+\log(m+1))\right). \tag{5.3}
\]

Here `B` is the height of the vector to which the inverse is applied.  The
coefficient `1` target has `B=0`.

## 6. What height is currently proved

A direct determinant/Hadamard estimate on the `m` by `m` adjugate, after the
explicit cancellations above, gives only

\[
 H_m=O(m^3\log(m+1))                                    \tag{6.1}
\]

for fixed-height symbolic parameters.  Therefore the unconditional bound
currently supplied by this route is cubic in `m`, although its pole degree
is optimally quadratic.

The desired additive theorem is now the sharper and very concrete
numerator statement

\[
 \boxed{H_m=O(m^2\log(m+1)).}                            \tag{6.2}
\]

Unlike the old full determinant problem, (6.2) concerns an explicit
`m` by `m` polynomial matrix of degree at most `m^2-1`.  The small data in
(4.3) support it but do not prove it.  A fraction-free recurrence for
`N_m`, or a direct discrete-Selberg formula for its entries, is still
needed.

## 7. Actual constant certificates

At `(alpha,b)=(2/7,3)`, solving the complete normalized clean-star system
against the constant coefficient vector gives:

\[
\begin{array}{c|rrrr}
m&1&2&3&4\\ \hline
\text{matrix size}&2&5&10&17\\
\text{certificate support}&2&5&10&17\\
\text{input coefficient bits}&5&14&31&51\\
\text{certificate bits}&5&18&38&74\\
\text{full determinant bits}&4&34&149&482.
\end{array}                                             \tag{7.1}
\]

The certificate is the actual first column of the inverse, not a
determinant proxy.  Its modest growth compared with the determinant is
consistent with the Smith compression theorem.  Four packets remain
finite evidence, not an asymptotic proof of (6.2).

## 8. Exact checker

`tools/check-clean-star-inverse-pole-compression.py` verifies the symbolic
common denominator in `Q(b,q)` for `m=2,3`, the exact `q` denominator and
numerator data through `m=4`, every collision residual unit and Smith
profile through `m=6`, and the complete constant certificates through
`m=4`.  It also audits all exponent and degree identities through `m=30`.
