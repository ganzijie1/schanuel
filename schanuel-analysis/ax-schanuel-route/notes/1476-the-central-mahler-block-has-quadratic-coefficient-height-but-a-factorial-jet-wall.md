# The central Mahler block has quadratic coefficient height but a factorial jet wall

## 1. Question and verdict

Note 1472 found, for `D<=8`, a last restricted logarithmic contact

\[
 \tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor .       \tag{1.1}
\]

The formula has the shape of a balanced exponential Hermite--Pade block.
This note constructs that block for every degree, proves its coefficient
height bound, and audits its first nonzero divided jet.

The two height questions have different answers.

* The primitive coefficient logarithmic height of the ordinary central
  type-I block is `O(D^2)`.
* Its first nonzero Hasse-jet rational height is
  `Theta(D^2 log D)`, not `O(D^2)`.

Thus computational algebra does remove the apparent `D^2 log D` cost from
the coefficients, but not from the factorial-normalized next jet.  Any
successful packet must use the adjacent-block coupling responsible for the
extra contact in Note 1472, and must prove a new Smith cancellation there.

The all-`D` rank formula (1.1) is **not** proved here.  The block constructed
below has contact `N-1`, whereas the observed full two-variable system has
contact `N`; that extra one is precisely the unresolved coupling theorem.

## 2. Exact partial-fraction construction

Fix integers `s>=0`, `m>=1`, and put

\[
 q=m-1,\qquad D=s+m-1,\qquad N=(s+1)m,
 \qquad Q(t)=\prod_{k=0}^{s}(t-k)^m.                    \tag{2.1}
\]

Write the unique partial-fraction expansion

\[
 {1\over Q(t)}=
 \sum_{k=0}^{s}\sum_{j=1}^{m}{c_{k,j}\over(t-k)^j}.     \tag{2.2}
\]

Expansion at `t=k` gives the completely explicit rational formula

\[
 c_{k,j}=[u^{m-j}]
 \prod_{\substack{0\le\ell\le s\\\ell\ne k}}
 (k-\ell+u)^{-m}.                                      \tag{2.3}
\]

Define

\[
 A_k(z)=\sum_{j=1}^{m}c_{k,j}{z^{j-1}\over(j-1)!},
 \qquad
 R(z)=\sum_{k=0}^{s}A_k(z)e^{kz}.                       \tag{2.4}
\]

This is the diagonal type-I exponential Hermite--Pade remainder.  Its exact
order follows directly, without a rank assumption.  Formally at infinity,

\[
 {\cal L}\left({z^{j-1}\over(j-1)!}e^{kz}\right)
 ={1\over(t-k)^j},                                      \tag{2.5}
\]

so (2.2) says `L(R)=1/Q`.  Since `Q` is monic of degree `N`,

\[
 {1\over Q(t)}=t^{-N}+O(t^{-N-1}).                      \tag{2.6}
\]

On the other hand, if `R(z)=sum r_n z^n/n!`, then
`L(R)=sum r_n t^(-n-1)`.  Comparing (2.6) proves

\[
 R^{(n)}(0)=0\quad(0\le n<N-1),
 \qquad R^{(N-1)}(0)=1.                                 \tag{2.7}
\]

This is the special case needed here of Mahler's perfect exponential
systems.  See K. Mahler, [Perfect systems](https://www.numdam.org/item/CM_1968__19_2_95_0/),
Compositio Math. 19 (1968), and F. Wielonsky,
[Hermite--Pade approximants to exponential functions and an inequality of Mahler](https://www.i2m.univ-amu.fr/perso/franck.wielonsky/9.pdf),
J. Number Theory 74 (1999).

Now set `x=1+b`, `y=1+c` and form

\[
 H_{s,m}(a,x,y)=
 \sum_{k=0}^{s}x^{s-k}y^k A_k(a).                       \tag{2.8}
\]

It has total degree at most `s+q=D`.  On the exponential leaf `y=xe^a`,

\[
 H_{s,m}(a,x,xe^a)=x^sR(a),                             \tag{2.9}
\]

and therefore has exact contact `N-1`.  For balanced `s,m`,

\[
 N=(s+1)m=\max_{0\le r\le D}(r+1)(D-r+1)
 =\left\lfloor{(D+2)^2\over4}\right\rfloor .           \tag{2.10}
\]

Equation (2.10) explains the quadratic constant and the one/two maximizing
blocks for even/odd `D`.  It does not supply the full-system extra contact.

## 3. An integral normalization

Let

\[
 \Lambda_s=\mathop{\rm lcm}(1,\ldots,s),\qquad
 L=(s!)^m\Lambda_s^q q!.                                \tag{3.1}
\]

Here `Lambda_0=1`.  Put `r=m-j`; expanding (2.3) gives

\[
 c_{k,m-r}=(-1)^r
 \sum_{\sum_{\ell\ne k}r_\ell=r}
 \prod_{\ell\ne k}
 { {m+r_\ell-1}\choose{r_\ell}}
 (k-\ell)^{-m-r_\ell}.                                 \tag{3.2}
\]

Every coefficient of `L H_(s,m)` in the `(a,b,c)` monomial basis is an
integer.  Indeed:

\[
 {(s!)^m\over\prod_{\ell\ne k}(k-\ell)^m}
 =\pm {s\choose k}^{m},                                 \tag{3.3}
\]

the product of the remaining denominator powers divides `Lambda_s^q`, and
`q!/(q-r)!` is integral.  The translations `x=1+b`, `y=1+c` are integral.

Let `G` be the gcd of all coefficients of `L H_(s,m)`.  Then the primitive
polynomial is

\[
 H^{\rm prim}_{s,m}={L\over G}H_{s,m}.                  \tag{3.4}
\]

The endpoint, top-`a` coefficients are especially useful.  At `r=0` and
`k=0,s`, (3.2) gives

\[
 [a^q b^s](L H_{s,m}),\ [a^q c^s](L H_{s,m})
 =\pm\Lambda_s^q.                                       \tag{3.5}
\]

Consequently

\[
 G\mid\Lambda_s^q,qquad
 S:={L\over G}\ge(s!)^m q!,                            \tag{3.6}
\]

and every prime factor of `S` is at most `max(s,q)<=D`.

## 4. Coefficient height is only quadratic

Although `log S` has a factorial term, it cancels against the fixed-pole
denominators inside every coefficient.  Equations (3.2)--(3.3), together
with

\[
 {s\choose k}^m\le2^{sm},\qquad
 \Lambda_s\le4^s,                                      \tag{4.1}
\]

give a uniform bound for the `L`-normalized coefficients.  The sum over
`sum r_ell=r` is bounded by the coefficient
`[z^r](1-z)^(-ms)`, and translation from `(x,y)` to `(b,c)` costs at most
another exponential in `s`.  Since `s,m,q<=D`,

\[
 \log\|L H_{s,m}\|_\infty=O(D^2).                      \tag{4.2}
\]

Primitive division by `G` only decreases the norm, hence

\[
 \boxed{\log\|H^{\rm prim}_{s,m}\|_\infty=O(D^2).}     \tag{4.3}
\]

Thus ordinary coefficient height is not the obstruction for this block.

## 5. The first nonzero jet retains the factorial wall

Use leaf coordinates

\[
 a=z_2-z_1,\qquad x=e^{z_1},\qquad y=e^{z_2}.            \tag{5.1}
\]

By (2.7), with `T=N-1`, the leading homogeneous term is

\[
 H^{\rm prim}_{s,m}|_{\rm leaf}
 ={S\over T!}(z_2-z_1)^T+O(|z|^{T+1}).                  \tag{5.2}
\]

All raw mixed derivatives of order `T` are therefore `+/-S`.  The one-column
next-jet matrix has exact Smith content

\[
 \boxed{\operatorname{cont}_{\rm raw}=S=L/G.}           \tag{5.3}
\]

The Hasse coefficient at either endpoint is `S/T!`; in lowest terms its
denominator is

\[
 B_T={T!\over\gcd(S,T!)}.                               \tag{5.4}
\]

For balanced `s,m=Theta(D)`, (3.6) and Stirling give

\[
 \log S=\Theta(D^2\log D).                              \tag{5.5}
\]

More decisively, `S` has no prime divisor above `D`.  Hence every prime
`D<p<=T` occurring in `T!` survives in `B_T`.  The prime number theorem in
Mertens form gives

\[
 \begin{split}
 \log B_T
 &\ge\sum_{D<p\le T}v_p(T!)\log p\\
 &=T\log(T/D)+O(T)
 =\Theta(D^2\log D),                                    \tag{5.6}
 \end{split}
\]

while `B_T<=T!` gives the matching upper bound.  Therefore

\[
 \boxed{h(S/T!)=\Theta(D^2\log D).}                     \tag{5.7}
\]

The numerator can contain substantial small-prime cancellation, but the
large-prime denominator alone proves (5.7).  No finite extrapolation is used
in this obstruction.

## 6. Exact finite audit

The checker constructs (2.3), verifies the polynomial identity (2.2), checks
every derivative in (2.7), expands in `(a,b,c)`, primitive-normalizes, and
computes (5.3)--(5.4) exactly.  For the first balanced block it gives:

| `D` | `(s,m)` | `T` | `log coefficient height` | `log S` | `log denominator(S/T!)` |
|---:|---:|---:|---:|---:|---:|
| 4 | (2,3) | 8 | 3.871 | 2.773 | 7.832 |
| 6 | (3,4) | 15 | 11.642 | 11.156 | 17.842 |
| 8 | (4,5) | 24 | 20.612 | 24.444 | 30.341 |
| 10 | (5,6) | 35 | 37.160 | 45.613 | 51.351 |
| 12 | (6,7) | 48 | 49.332 | 68.136 | 77.366 |
| 14 | (7,8) | 63 | 76.127 | 106.206 | 106.142 |
| 16 | (8,9) | 80 | 95.348 | 143.423 | 144.139 |
| 18 | (9,10) | 99 | 128.925 | 195.511 | 180.447 |
| 20 | (10,11) | 120 | 149.572 | 242.389 | 232.344 |

These rows are experimental evaluations of exact formulas, not an
asymptotic proof.  The asymptotic conclusions are instead (4.3) and (5.7).
For example, at `D=8`,

\[
 S/T!={1\over15030882116250},                            \tag{6.1}
\]

and at `D=20`,

\[
 {S\over T!}=
 {22325625\over
 80517204937319715274138991522165775403032357119908021115156826246699238389324842038922038153982304866}.
                                                               \tag{6.2}
\]

## 7. Consequence for computational algebra

Computational algebra has done something substantive: it identifies an
explicit all-degree block and proves that its primitive coefficients fit the
quadratic budget required by Note 1478.  It also proves that the same block
fails the divided-jet budget by a logarithmic factor.

The remaining target is therefore narrow.  One must construct the adjacent
`x^s`-block coupling that raises contact from `N-1` to `N`, then determine
the Smith content of the resulting rank-one/rank-two packet.  Only a
cancellation involving primes between `D` and `N` can remove (5.6).  An
ordinary single-block recurrence, Groebner basis, or coefficient shortening
cannot do so, because its prime support is already bounded by `D`.

