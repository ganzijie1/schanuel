# Note 1741. Discrete alternants prove the sharp `Phi_m` degree bound

## 1. Result and relation to Note 1739

This is an independent refinement of Note 1739.  That note proves the
column filtration and generic nonvanishing by a unique highest-`b` term.
Here the same alternant expansion is kept coefficientwise in `z`, giving
the full entry-degree staircase and exact finite constants through `m=7`.

Keep the notation of Notes 1732 and 1738, and put `q=m alpha`.  If

\[
 A(z,u)=\sum_{k=0}^{m-1}A_k(z)u^k,
 \qquad
 \Phi_m(q,b)=\det([z^r]A_k(z))_{0\le r,k<m},
\]

then

\[
 \boxed{\deg_q A_{k,r}\le
 k(2m+1-2k)-\max(0,r+k-m+1)},                 \tag{1.1}
\]

where `A_{k,r}=[z^r]A_k(z)`.  In particular,

\[
 \boxed{\deg_q\Phi_m\le
 \sum_{k=0}^{m-1}k(2m+1-2k)
 ={m(m-1)(2m+5)\over6}.}                    \tag{1.2}
\]

This is exactly the degree of the collision product `Delta_m` in Note
1738.  Consequently that note's divisibility theorem upgrades to

\[
 \boxed{\Phi_m(q,b)=K_m(b)\Delta_m(q)}        \tag{1.3}
\]

for some rational function `K_m(b)`, with the possibility `K_m=0` if one
uses only the argument below.  Note 1739's highest-`b` term proves that
`K_m` is not identically zero, and Note 1740 proves that its only roots are
the displayed powers at `b=0,1`.

The argument is a discrete-alternant cancellation.  It recovers exactly
the degree that a raw Bareiss ledger misses.

## 2. A translated-alternant lemma

Let `f_1,...,f_k` be polynomials of degree at most `m`, and let
`a_1,...,a_k` be fixed.  Then

\[
 \deg_q\det(f_i(a_j-q))_{i,j=1}^k\le k(m-k+1). \tag{2.1}
\]

Indeed, replace the `f_i` by a degree-echelon basis of their span.  Its
degrees are bounded by

\[
 m,m-1,\ldots,m-k+1.
\]

The resulting evaluation determinant is alternating in its `k` arguments,
so it is divisible by their Vandermonde, of degree `binom(k,2)`.  After
division, its total degree is at most

\[
 \left(km-\binom k2\right)-\binom k2=k(m-k+1).
\]

Translation by `-q` leaves the Vandermonde constant and proves (2.1).
This is the precise finite-difference loss hidden by entrywise degree
counting.

## 3. Cauchy--Binet at the high nodes

Let

\[
 v(x)=(1,x,\ldots,x^{m-1})^t,
 \qquad H_h=q+h\quad(0\le h\le m),
\]

and let `ell_h` be the cardinal polynomial of the nodes `H_0,...,H_m`.
For the low nodes `a=1,...,m-1`, write

\[
 X_a=b^av(a),\qquad
 Y_a=R(a)=\sum_{h=0}^m b^h\ell_h(a)v(q+h).    \tag{3.1}
\]

The coefficient of `u^k` in

\[
 A(z,u)=\det(X_1-uY_1,\ldots,X_{m-1}-uY_{m-1},v(z))
\]

is a sum over a set `J` of `k` replaced low columns.  Expanding the `Y`
columns by Cauchy--Binet adds a set `I` of `k` high nodes.  Apart from
`q`-independent powers of `b`, every summand is a product of

\[
 \det(\ell_h(a))_{h\in I,a\in J}              \tag{3.2}
\]

and a Vandermonde determinant on the `k` nodes `q+h`, the `m-1-k`
unreplaced integral low nodes, and `z`.

In (3.2), `ell_h(a)=g_h(a-q)` for a polynomial `g_h` of degree `m`.
The translated-alternant lemma therefore gives

\[
 \deg_q(3.2)\le k(m-k+1).                    \tag{3.3}
\]

## 4. The mixed Vandermonde ledger

In the second determinant, high--high and low--low differences do not
depend on `q`.  There are `k(m-1-k)` high--fixed-low differences.  The
remaining high factors are

\[
 \prod_{h\in I}(z-q-h).
\]

To extract `z^r`, at least

\[
 \max(0,r-(m-1-k))=\max(0,r+k-m+1)
\]

of those `k` factors must contribute their `z` term.  Hence the coefficient
of `z^r` in the mixed Vandermonde has `q`-degree at most

\[
 k(m-k)-\max(0,r+k-m+1).                     \tag{4.1}
\]

Adding (3.3) and (4.1) proves (1.1).  Taking the maximum in each coefficient
column and summing over `k` proves (1.2).  There is no genericity or
positivity assumption in this argument.

For comparison, entrywise interpolation degrees followed by an assignment
bound give

\[
 D_m={m(m-1)(2m+5)\over6}+3\binom m3.
\]

The alternant step removes exactly the spurious `3 binom(m,3)` degrees.
Fraction-free Bareiss elimination is useful for auditing the resulting
polynomials, but by itself does not explain this cancellation.

## 5. Exact profiles and constants through `m=7`

At `b=3`, exact rational arithmetic gives

\[
 (\deg_q\Phi_m)_{m=1}^7=(0,3,11,26,50,85,133).          \tag{5.1}
\]

Moreover

\[
 \Phi_m(q,3)=C_m,3^{\sum_{a=1}^{m-1}a^2}
 2^{m(m^2-1)/3}\Delta_m(q),                            \tag{5.2}
\]

with

\[
\begin{array}{c|c}
m&C_m\\ \hline
1&1\\
2&-1/2\\
3&-1/72\\
4&1/124416\\
5&1/14929920000\\
6&-1/120932352000000000\\
7&-1/48018049696512000000000000.
\end{array}                                             \tag{5.3}
\]

The signs are `(-1)^binom(m,2)`.  The successive absolute denominator
ratios are

\[
 2,36,1728,120000,8100000,397065375.                    \tag{5.4}
\]

No all-`m` recurrence is inferred from these seven values.  The same
normalization in (5.2), with `3,2` replaced by `b,b-1`, is checked exactly
at `b=2,5` as well.  It is a symbolic identity in `b` only through `m=4`
from the earlier calculations; the finite extra specializations do not
prove the all-`b` formula.

The coefficient-entry degrees at `b=3` attain the bound (1.1) for every
entry through `m=7`.  Thus the leading coefficient matrix has a staircase:
after scaling column `k` by `q^{-k(2m+1-2k)}`, only rows
`r<=m-1-k` can survive.  Its determinant is controlled by the unique
anti-diagonal matching.  Evaluating those anti-diagonal limits uniformly
in `m` gives an alternative structural explanation of Note 1740: the
limits are discrete Selberg/Krawtchouk sums.  Note 1740's global
`b`-valuation argument already proves the required nonvanishing more
economically.

## 6. Scope

Combining (1.2) with Note 1738 proves that there are no additional
`q`-dependent factors whenever `K_m(b)` is nonzero.  Note 1739 proves
generic nonvanishing for arbitrary `m`; the calculations here prove
nonvanishing at the displayed fixed positive anchors through `m=7`, and
Note 1740 excludes every other fixed-anchor root except `b=0,1`.  Thus the
clean adjacent-star rank theorem is closed.  The inverse-height theorem and
the extension to the economic window remain separate.

`tools/check-phi-sharp-degree-profile.py` constructs `Phi_m` without
floating point arithmetic, verifies the full entry-degree profiles, the
sharp degrees and normalized constants through `m=7`, and independently
checks enough noncollision values to certify the fixed-`b` polynomial
identities using Note 1738's divisibility theorem.
