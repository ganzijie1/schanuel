# Note 1778. A unimodular shift separates the universal Smith layer

## 1. Result and present boundary

Let `G_n` be the coefficient matrix of Note 1772,

\[
 g_s(z)=\sum_{j=0}^n(G_n)_{sj}z^j,
 \qquad {P(t,z)\over(z-d)(z-d-1)}=\sum_{s=0}^ng_s(z)t^s,
 \quad d=n+1.
\]

This note constructs two explicit integral unimodular changes of basis:

1. Taylor-shift the row pencil from `t=0` to `t=-b^d`;
2. replace powers of `z` by falling factorials.

Both transformations preserve every Smith invariant over `Z` after an
integral specialization of `b`, and their entry height is

\[
 O(n^2h(b)+n\log(n+1)).                                \tag{1.1}
\]

The first transformed row and its complete content are obtained in closed
form.  Exact local computations then reveal a parameter-independent Smith
layer away from primes dividing `b(b-1)`.  This latter observation is
verified through `n=7`; it is recorded as a conjectural all-`n` pattern,
not a theorem.

No primitive-height theorem follows yet.  Smith factors of the square
matrix alone do not give a lower bound for the primitive augmented tuple:
one must add the special leakage column and compute the determinantal
divisors of the augmentation.

## 2. The two unimodular transformations

Put `t_0=-b^d` and define

\[
 T_{rs}=\begin{cases}
 \binom sr t_0^{s-r},&r\le s,\\
 0,&r>s.
 \end{cases}                                           \tag{2.1}
\]

Then `T` is upper triangular with diagonal one and

\[
 (TG_n)_{r,*}
 =\operatorname {coeff}_z\left(
 {1\over r!}\partial_t^r
 {P(t,z)\over(z-d)(z-d-1)}\bigg|_{t=t_0}\right).       \tag{2.2}
\]

Let `U=(U_(kj))` be the power-to-falling-factorial matrix

\[
 z^k=\sum_{j=0}^k {k\brace j}z^{\underline j},
 \qquad U_{kj}={k\brace j}.                            \tag{2.3}
\]

It is also upper triangular with diagonal one.  Thus

\[
 \boxed{K_n=T G_n U}                                   \tag{2.4}
\]

has exactly the same Smith normal form as `G_n` over `Z`.

The largest exponent in `T` is `dn=n(n+1)`, while
`{k\brace j}<=j^k<=n^n`.  Hence

\[
 h(T),h(U)=O(n^2h(b)+n\log(n+1)),                     \tag{2.5}
\]

which proves (1.1).  This is an actual low-height integral basis change,
not a rational diagonal normalization.

## 3. The first row and its exact content

Note 1775 proves

\[
 {P(t_0,z)\over(z-d)(z-d-1)}
 =C_n(b)\prod_{j=1}^n(z-j),                            \tag{3.1}
\]

where

\[
 \boxed{C_n(b)=b^{1+n(n+1)/2}\prod_{j=1}^{n+1}j!.}    \tag{3.2}
\]

The first row of `K_n` is therefore `C_n(b)` times the
falling-factorial coefficient vector of `prod_(j=1)^n(z-j)`.  That vector
is primitive: its top coefficient is one.  Consequently, for integral
`b`,

\[
 \boxed{\gcd((K_n)_{00},\ldots,(K_n)_{0n})=|C_n(b)|.}  \tag{3.3}
\]

This is the first exact Smith-content extraction from `G_n`.  In
particular the first determinantal divisor divides `C_n(b)`.  Formula
(3.3) does not say that the first determinantal divisor equals `C_n(b)`,
because later rows can have smaller common content.

## 4. Local Smith data

Write the Smith diagonal as

\[
 s_0\mid s_1\mid\cdots\mid s_n.
\]

For every checked `n<=7`, the vectors

\[
 (v_p(s_0),\ldots,v_p(s_n))                            \tag{4.1}
\]

are identical at `b=2` and `b=3` for every `p>=5`; these are precisely
the primes avoiding both endpoint products `2(2-1)` and `3(3-1)`.
Some representative universal vectors are

\[
\begin{array}{c|c|l}
n&p&(v_p(s_i))_{i=0}^n\\ \hline
2&5&(0,1,2)\\
2&7&(0,0,1)\\
3&5&(0,1,2,3)\\
3&7&(0,1,2,3)\\
4&7&(0,1,2,3,4)\\
4&11&(0,0,0,0,1)\\
5&11&(0,0,0,1,2,3)\\
5&13&(0,0,0,0,0,1)\\
6&11&(0,0,1,2,3,4,5)\\
6&13&(0,0,0,0,1,2,3).
\end{array}                                             \tag{4.2}
\]

This motivates the following precise conjecture.

> **Universal Smith-layer conjecture.**  There are integers
> `u_(n,0)|...|u_(n,n)`, independent of `b`, such that for every prime
> `p` with `p` not dividing `b(b-1)`,
> \[
>  v_p(s_i(G_n(b)))=v_p(u_{n,i})\quad(0\le i\le n).
> \]
> The remaining local factors are supported on `b(b-1)`.

The data (4.2) do not yet identify a closed formula for `u_(n,i)`.
Their staircase shape is consistent with factorial determinantal divisors
in a divided-difference matrix, but finite agreement at two anchors is
not an all-`n` proof.

## 5. Why the square determinant cannot decide primitive height

Even if `prod_(r=1)^n(r!)^r` divides `det G_n`, this only controls the last
determinantal divisor of the square matrix.  For an integral augmented matrix

\[
 \mathcal A_n=(G_n\mid c_n),                            \tag{5.1}
\]

the primitive Cramer tuple is governed by the gcd of its maximal minors,
namely the `n+1`-st determinantal divisor of `mathcal A_n`.  The relevant
quotient is

\[
 {\det G_n\over \Delta_{n+1}(\mathcal A_n)},           \tag{5.2}
\]

not `det G_n` itself.  If the special column is rational with least
denominator `q`, the base homogeneous coordinate is `q det G_n`; Note
1780 gives the corrected weighted divisor.  A cubic valuation in both
numerator and augmented content cancels projectively.

Therefore the current Smith data establish neither a cubic primitive
obstruction nor a quadratic primitive bound.  A rigorous cubic lower
bound would require a prime `p` for which the valuation of (5.2) is
`Omega(n^3 log n)`; no such prime has been found.  Conversely, the desired
quadratic theorem would follow from

\[
 \log\left|{\det G_n\over
 \Delta_{n+1}(\mathcal A_n)}\right|
 =O(n^2(\log(n+1)+h(b)))                               \tag{5.3}
\]

together with the analogous bounds for the remaining primitive minors.

The transformations `T` and `U` may be applied simultaneously to the
special column in (5.1), at the cost (1.1), so they reduce the next task
without changing its determinantal divisors.

## 6. Exact checker

`tools/check-unimodular-shift-smith-layer.py` verifies (2.2)--(3.3),
checks that both transformations have determinant one, compares the full
Smith diagonals at `b=2,3` away from primes `2,3`, and audits (4.2) through
`n=7`.
