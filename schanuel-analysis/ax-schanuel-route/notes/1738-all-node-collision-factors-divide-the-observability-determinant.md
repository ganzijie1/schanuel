# Note 1738. All node-collision factors divide the observability determinant

## 1. Statement

Put `q=m alpha` and regard the moving-cofactor determinant `Phi_m` as a
polynomial in `q` over `Q(b)`.  Define

\[
 \Delta_m(q)=q^{\binom m2}
 \prod_{d=1}^{m-1}(q^2-d^2)^{\binom{m-d+1}{2}}.           \tag{1.1}
\]

Then

\[
 \boxed{\Delta_m(q)\mid\Phi_m(q,b)\quad\text{in }\mathbf Q(b)[q].} \tag{1.2}
\]

Every factor in (1.1) is forced by collision of a fixed bottom node with a
top interpolation node.  The proof also gives the exact lower bound on the
order at each collision.  What remains is to prove that there are no extra
`q` factors.

## 2. The overlap at an integral displacement

The fixed bottom nodes are `1,...,m-1`; the high nodes are
`q,q+1,...,q+m`.  At `q=d`, `|d|<m`, let `h_d` be the overlap size.  Thus

\[
 h_0=m-1,qquad h_d=m-|d|\quad(d\ne0).                    \tag{2.1}
\]

If a bottom node `a` equals `d+i`, interpolation gives

\[
 R_d(a)=b^iv(a)=b^{-d}b^av(a).                           \tag{2.2}
\]

The corresponding fixed Schur column specializes to

\[
 s_a(d,u)=(1-ub^{-d})b^av(a).                            \tag{2.3}
\]

Hence all `h_d` overlapping columns carry the same linear `u` factor.

## 3. Confluent valuation lemma

Write `q=d+epsilon`.  In the determinant

\[
 A(z,u;q)=\det(s_1(q,u),\ldots,s_{m-1}(q,u),v(z)),        \tag{3.1}
\]

consider the coefficient of `epsilon^t`.  It is a sum of terms obtained by
distributing a total of `t` derivatives among the fixed columns.  At most
`t` distinct overlapping columns can be differentiated.  Therefore, for
`0<=t<h_d`, at least `h_d-t` overlapping columns remain undifferentiated,
and

\[
 [\epsilon^t]A(z,u;d+\epsilon)
 \quad\text{is divisible by}\quad(1-ub^{-d})^{h_d-t}.    \tag{3.2}
\]

Replace the monomial `u`-coefficient functionals by the derivative
functionals at `u=b^d`.  This is an invertible confluent-Vandermonde change
of basis.  From (3.2), for `0<=ell<h_d`,

\[
 \partial_u^\ell A(z,b^d;d+\epsilon)
 \quad\text{is divisible by}\quad\epsilon^{h_d-\ell}.   \tag{3.3}
\]

The determinant of all `u`-coefficient polynomials therefore contains

\[
 \epsilon^{h_d+(h_d-1)+\cdots+1}
 =\epsilon^{\binom{h_d+1}{2}}.                           \tag{3.4}
\]

For `d=0`, (3.4) gives `binom(m,2)`.  For nonzero `d`, it gives
`binom(m-|d|+1,2)`.  Multiplying the distinct collision factors proves
(1.2).

## 4. The sharp degree target

The degree of the forced product is

\[
 \deg\Delta_m
 =\binom m2+2\sum_{s=2}^{m}\binom s2
 ={m(m-1)(2m+5)\over6}.                                 \tag{4.1}
\]

Exact calculations for `m<=4` give equality with `deg_q Phi_m`; in fact

\[
 \Phi_m(q,b)=C_m
 b^{\sum_{a=1}^{m-1}a^2}
 (b-1)^{m(m^2-1)/3}\Delta_m(q)                           \tag{4.2}
\]

in those packets, with a nonzero rational constant `C_m`.  Evaluations at
`q=1/2`, `b=3` remain consistent with (4.2) through `m=7`.  These finite
facts motivate but do not prove the general formula.

By (1.2), a sufficient remaining lemma is now very precise:

> **Sharp collision-degree lemma.**  `Phi_m` is not the zero polynomial and
> `deg_q Phi_m <= m(m-1)(2m+5)/6`.

It would force `Phi_m` to be a nonzero `Q(b)`-multiple of `Delta_m` and
prove generic cyclicity in `(alpha,b)`.  For cyclicity at every fixed
positive `b != 1`, one must additionally show that this `b`-dependent
multiple has no extra positive roots.  Note 1739 proves the sharp degree
lemma and records this remaining specialization issue explicitly.

It would not supply the inverse-height theorem or the economic-window
extension.

## 5. Exact checker

`tools/check-clean-collision-divisor.py` factors `Phi_m(q,3)` through
`m=4`, verifies every collision multiplicity and the sharp degree, and
computes the normalized nonzero constants at `q=1/2` through `m=7`.
The general divisibility assertion is the determinant argument of Section
3, not an inference from these finite calculations.
