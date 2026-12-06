# Note 2066. The exact scaled one-jump packet is nonsingular at the first two square scales

## 1. Direct test of the unshortened construction

Note 2065 shows that neither the corner carry nor the rank-11 outer leakage
may be removed from the lifting argument.  Before seeking a uniform Schur
proof, one can retain every term and test the exact scaled rational matrix.

For a positive integer `N`, use

\[
 (n,g,h,C,L,b,q)=(48N,4N,2N,63N,59N,7N,4N),        \tag{1.1}
\]

the source mask

\[
 \eta_m=+1\quad(m<24N),\qquad \eta_m=-1\quad(m\ge24N), \tag{1.2}
\]

and the exact derangement endpoint

\[
 \mathcal A(t^k)=(-1)^kD_k.                          \tag{1.3}
\]

No associated-graded truncation is made: the complete Chebyshev rows, both
adjacent beta arrays, every low-digit carry, and all 59 macro blocks are
included.  Reduction modulo the auxiliary prime `1000003` gives

\[
\begin{array}{c|c|c}
N&\text{matrix size}&\det\pmod {1000003}\\ \hline
1&48&63314\\
2&96&81848\\
3&144&48035\\
4=2^2&192&102457\\
5&240&77327\\
9=3^2&432&862053.
\end{array}                                          \tag{1.4}
\]

All entries are literal reductions of rational numbers whose beta
denominators are units at the auxiliary prime.  Thus every nonzero residue in
(1.4) proves that the corresponding rational determinant is nonzero.

## 2. Meaning and limitation

In particular, the first two square scales required by the proposed digit
route are exactly nonsingular:

\[
 \boxed{\det M_{4}\ne0,\qquad \det M_{9}\ne0.}       \tag{2.1}
\]

This rules out a scale-independent Chebyshev, carry, or mask kernel of the
kind found for the constant mask in Note 2063.  It also shows that the two
corrections isolated in Note 2065 do not automatically destroy the fixed
outer transversality.

It does **not** prove the required uniform theorem.  The prime in (1.4) is an
auxiliary reduction prime, whereas the final argument needs the leading
valuation at the same digit prime `p` when `N=p^2`.  A determinant can be
nonzero over `Q` while its proposed lowest `p`-adic layer cancels.  Therefore
the next step remains:

1. filter rows and columns by the two base-`p` digits;
2. eliminate the `K_(p^2)` chain without dropping `C_(p^2)`;
3. retain the rank-`11p^2` outer update;
4. identify the closure Schur quotient and prove it is a unit deformation of
   the fixed matrix of Note 2064.

The computations in (1.4) are a rigorous finite certificate and a strong
sanity check for that theorem, not an asymptotic substitute for it.

