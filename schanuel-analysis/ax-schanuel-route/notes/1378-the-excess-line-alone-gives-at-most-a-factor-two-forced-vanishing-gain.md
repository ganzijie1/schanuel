# The excess line alone gives at most a factor-two forced vanishing gain

## 1. The intrinsic weighted model

Choose `n` leaf parameters with first-order vanishing and one local lift of
the cofactor line with vanishing order at least two, as in Note 1377.  The
universal forced-order ledger is the polynomial algebra

\[
 B=K[x_1,\ldots,x_n,y],
 \qquad w(x_i)=1,\quad w(y)=2,                           \tag{1.1}
\]

where ordinary algebraic cost gives every generator degree one.  A monomial

\[
                         x^\alpha y^r                  \tag{1.2}
\]

has cost `|alpha|+r` and guaranteed leaf order at least
`|alpha|+2r`.

## 2. Sharp linear bound

If the algebraic cost is at most `D`, then

\[
 |\alpha|+r\le D
 \quad\Longrightarrow\quad
 |\alpha|+2r\le2D.                                     \tag{2.1}
\]

Equality is attained by `y^D`.  Therefore powers of the cofactor lift give
exactly a factor-two forced-order gain and no superlinear gain.  The Hilbert
series recording the forced-order filtration is

\[
                         {1\over(1-t)^n(1-t^2)}.         \tag{2.2}
\]

This conclusion is independent of the choice of a local generator of the
cofactor line: rescaling changes coefficients, not weights.

## 3. Where a larger interpolation gain could come from

The ordinary degree-`D` space in `n+1` generators has dimension

\[
                         {D+n+1\choose n+1}.            \tag{3.1}
\]

There are enough coefficients over `C` to cancel many Taylor jets and, by a
dimension count, potentially force a superlinear order.  But the Taylor
matrix is evaluated at the generic point `p`; its entries generally lie in
`K(p)`, not in the number field `K`.  A complex or `K(p)`-linear kernel does
not supply the primitive number-field coefficient vector required by a
product-formula proof.

The algebraic cofactor identity avoids that problem for the first
cancellation and gives the weight-two generator `y` over `K(V)`.  Its powers
only reproduce (2.1).  Thus any gain beyond factor two requires at least one
of the following genuinely new inputs:

1. many presentation-independent algebraic jet syzygies, not powers of one
   excess line;
2. a number-field interpolation determinant proving a `K`-rational kernel
   of the Taylor conditions;
3. a regulator/comparison formula converting the `K(p)` cancellation into
   a nonzero controlled number-field determinant.

This explains why the abstract line tower of Note 1375 and the
order-doubling lift of Note 1377 are useful but insufficient by themselves.

## 4. Verification

`tools/check-cofactor-weighted-surplus.py` enumerates all monomials through
the requested dimensions and degrees, verifies the sharp `2D` maximum, and
reports the forced-order profile.  `lean_checks/CofactorWeightedSurplusCheck.lean`
proves (2.1) for all natural numbers.
