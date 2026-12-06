# A mixed-radix Ferrers minor removes one full power of the factorial cost

## 1. Truncate the logarithm before taking the arithmetic determinant

Put

\[
 G_L(t)=\sum_{r=1}^{L}{(-1)^{r+1}\over r}t^r,
 \qquad g_L=[t^L]G_L(t)={(-1)^{L+1}\over L}.             \tag{1.1}
\]

For a finite Ferrers set `S` of pairs `(i,j)` with nonnegative coordinates,
consider the polynomial columns

\[
 F_{i,j}(t)=(a+G_L(t))^i b^j(1+t)^j,qquad (i,j)\in S. \tag{1.2}
\]

Assume

\[
                  L>\max_{(i,j),(i',j')\in S}|j-j'|.  \tag{1.3}
\]

Then the mixed-radix degrees

\[
                              d(i,j)=iL+j             \tag{1.4}
\]

are pairwise distinct.  Use precisely the coefficient rows `[t^{d(i,j)}]`,
ordered in the same increasing order as the columns.

## 2. Exact triangular determinant and sign

Column `(i,j)` has degree `d(i,j)` and leading coefficient

\[
                              g_L^i b^j.              \tag{2.1}
\]

The additive centre `a` changes only lower powers of `G_L`; it cannot alter
the leading term.  In the selected coefficient matrix, an entry below a
column's degree is arbitrary, while every row above its degree is zero.
With the common degree ordering the matrix is triangular, so

\[
 \boxed{\det M_{S,L}(a,b)
        =g_L^{I(S)}b^{J(S)}},
 \qquad I(S)=\sum_{(i,j)\in S}i,\quad
        J(S)=\sum_{(i,j)\in S}j.                       \tag{2.2}
\]

There is no unspecified sign when rows and columns use the same degree
order.  For real `b>0`, the sign is exactly

\[
                         (-1)^{(L+1)I(S)}.             \tag{2.3}
\]

The proof uses only distinct leading degrees.  Ferrers downward closure is
not needed for nonvanishing, but it is the natural condition matching the
source monomial packet and its filtered quotients.

This proves, for every relevant finite Ferrers shape, both rational
nonvanishing and the column-order sign after the ordering has been fixed.

## 3. Total-degree triangle

For

\[
                         S_D=\{(i,j):i+j\le D\},       \tag{3.1}
\]

take `L>D`.  Then

\[
 |S_D|=\binom{D+2}{2},\qquad
 I(S_D)=J(S_D)=\binom{D+2}{3}.                         \tag{3.2}
\]

Consequently

\[
 \det M_{S_D,L}(a,b)
   =\left({(-1)^{L+1}\over L}\right)^{\binom{D+2}{3}}
      b^{\binom{D+2}{3}}.                             \tag{3.3}
\]

With the minimal choice `L=D+1`, the entire rational denominator cost is

\[
 \binom{D+2}{3}\log(D+1)
                 ={1\over6}D^3\log D+O(D^3).          \tag{3.4}
\]

By contrast, Note 1421 gives the complete true-exponential consecutive-jet
determinant a loss of order `D^4 log D` (and `1/8 D^4 log D` for the
total-degree multiplicity profile).  The mixed-radix minor therefore removes
one full power of `D` from the arithmetic determinant cost.

## 4. Why this does not yet finish the analytic comparison

The determinant in (2.2) belongs to the **truncated arithmetic matrix**.
To compare it with the true leaf, write

\[
                  G_L(t)=\log(1+t)+\tau_L(t),qquad
                  \operatorname{ord}_0\tau_L=L+1.     \tag{4.1}
\]

Expanding every arithmetic row in true-leaf rows and powers of `tau_L`
produces the same two alternatives as the pi determinant argument:

1. few tail powers, where repeated analytic types must give a collision
   saving;
2. many tail powers, where the order `(L+1)` of every tail supplies the
   saving.

Formula (3.4) makes the required target plausible: the arithmetic loss is
now only cubic-logarithmic, whereas a determinant with `N=Theta(D^2)` rows
has a potential quadratic-in-`N`, hence quartic, Taylor-collision budget.

But the comparison is not automatic.  Coefficient extraction in rows as
large as `iL+j=Theta(D^2)` can spend tail order through Cauchy factors.  One
must prove a row-expansion dichotomy in which the **total** tail exponent or
the **total** collision exponent exceeds (3.4), uniformly over every term.
That is the next quantitative lemma; (2.2) supplies its exact nonzero lower
side.

## 5. Multivariable tensor and simplex forms

For independent coordinates, tensoring mixed-radix packets preserves the
factorization: determinants of Kronecker products obey the usual power law,
and every parameter centre contributes only its fixed torus character.
For a non-product total-degree simplex, choose separated radix scales

\[
                         L_1\gg L_2\gg\cdots\gg1       \tag{5.1}
\]

so that the leading degrees are distinct lexicographic encodings.  The same
triangular argument proves nonvanishing, although optimizing the sum of
radix-weighted source exponents is a separate ledger.

Thus the remaining issue is no longer Ferrers nonvanishing or sign.  It is
the analytic tail/collision inequality for the same sparse rows.

## 6. Verification

`tools/check-mixed-radix-ferrers-minor.py` checks arbitrary lower Ferrers
shapes and non-lower sparse shapes, exact determinant and sign, independence
of the additive centre, the total-degree formulas, and the cubic-logarithmic
denominator asymptotic.

