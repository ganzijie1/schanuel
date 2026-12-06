# The Legendre denominators have Lucas digits and an elliptic supersingular middle layer

The modular structure behind the cross-content experiment of Note 2318 is
not random.

## 1. Exact Lucas factorization

For
\[
 Q_n(B)=\sum_{k=0}^n{n\choose k}^2B^k,               \tag{1}
\]
write the base-`p` expansion `n=sum n_i p^i`.  Lucas' theorem and
`B^(p^i)=B (mod p)` give
\[
 \boxed{Q_n(B)\equiv\prod_iQ_{n_i}(B)\pmod p.}       \tag{2}
\]
Hence `p` divides `Q_n(B)` exactly when at least one digit `n_i` belongs to
the finite root set
\[
 Z_B(p)=\{0\le d<p:Q_d(B)=0\pmod p\}.                \tag{3}
\]
This reduces the first valuation layer at every order to a finite problem.

## 2. Reflection of the digit roots

The Legendre identity
\[
 Q_n(B)=(B-1)^nP_n\!\left({B+1\over B-1}\right)     \tag{4}
\]
and the characteristic-`p` reflection for `P_n` imply
\[
 Q_{p-1-d}(B)equiv(B-1)^{-2d}Q_d(B)\pmod p.          \tag{5}
\]
Therefore
\[
 d\in Z_B(p)\quad\Longleftrightarrow\quad p-1-d\in Z_B(p). \tag{6}
\]
The root catalogs observed in Note 2318 are forced to occur in reflected
pairs, except for the middle digit.

## 3. The middle digit is a supersingular condition

For `d=(p-1)/2`, (1) is the Hasse polynomial of the Legendre elliptic curve
\[
 E_B:y^2=x(x-1)(x-B).                                 \tag{7}
\]
Thus
\[
 Q_{(p-1)/2}(B)=0\pmod p
 \quad\Longleftrightarrow\quad E_B\text{ is supersingular at }p. \tag{8}
\]
For `B=2`, the curve has `j=1728`, and (8) reduces to `p=3 (mod 4)`.
The common middle roots for `B=2,3` are therefore simultaneous
supersingular primes for two fixed elliptic curves.  Up to 2000 they are
\[
 23,191,239,503,911,1151,1871.                        \tag{9}
\]

This explains why occasional cross-base gcds exist but do not form the
dense rectangular prime blocks needed by the Catalan mechanism.  It also
shows the limitation of trying to prove Note 2318 by elementary recurrence
gcd estimates alone: even the middle layer already contains a genuine
elliptic supersingularity problem.

What remains usable is (2): a successful content theorem must control not
only which digit roots occur, but their lifted `p`-adic valuations.  The next
arithmetic target is a Dwork-type lift of (2), followed by a bound for the
total simultaneous valuation of the two root systems.

Checker: `tools/check-note2319-lucas-and-supersingular-roots.py`.

