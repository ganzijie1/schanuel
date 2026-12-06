# Pure tensor powers are primitive-neutral despite the higher deck anchor

The Tate anchor in Note 2336 does not by itself improve an irrationality
estimate.

Let
\[
 L(c)=Ac+B,qquad A,B\in\mathbb Z,quad\gcd(A,B)=1.   \tag{1}
\]
Then
\[
 L(c)^k=\sum_{j=0}^k{k\choose j}A^jB^{k-j}c^j.      \tag{2}
\]
The first and last coefficients are `B^k` and `A^k`, so the complete
coefficient content is one:
\[
 \gcd_j\left({k\choose j}A^jB^{k-j}\right)=1.       \tag{3}
\]
Thus pure tensoring creates no new common divisor.  Analytically,
\[
 -\log|L(c)^k|=k[-\log|L(c)|],                       \tag{4}
\]
while the coefficient height also grows by the same factor `k`.  The
normalized exponent is unchanged.

Using the divided power `L^k/k!` does not help: clearing its denominator
restores the `k!` that appears in the deck anchor `(k!)^2T^{2k}`.

Therefore the useful interpretation of Note 2336 is not “raise the old
determinant to a power.”  One must use the whole family of distinct deck
translates
\[
 F(x+iT,y+jT),\qquad0\le i,j\le k,                  \tag{5}
\]
and then take a non-square divided-power/Koszul quotient whose maximal-minor
ideal has extra content.  If the resulting packet is isomorphic over the
rationals to a pure symmetric power, it is primitive-neutral and must be
rejected.

This leaves a precise algebraic test for the next candidate: compare the
Fitting ideal of the translated deck grid with that of `Sym^k(F)`.  A strict
integral lattice index is necessary before any `k/24` content amplification
can be claimed.

Checker: `tools/check-note2337-pure-tensor-powers-primitive-neutral.py`.

