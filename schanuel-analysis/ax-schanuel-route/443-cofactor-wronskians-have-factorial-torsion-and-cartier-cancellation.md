# Cofactor Wronskians have factorial torsion and Cartier cancellation

## Status

`THEOREM` for the local Smith and Hasse calculations.  `BARRIER` for the
untruncated Frobenius packet.

## 1. Intrinsic moving-coordinate block

Choose two local sections \(f,g\) of the moving cofactor line with
\(t=f/g\) nonconstant, and put

\[
 \eta=g\,df-f\,dg\ne0.
\]

For a fixed degree \(M\), set

\[
 s_q=g^{M-q}f^q\quad(0\le q\le M),\qquad s_0=g^M,
\]

and use the anchored first Wronskian

\[
 \delta_{s_0}(s)=s_0,ds-s,ds_0.
\]

Direct differentiation gives the exact identity

\[
 \delta_{s_0}(s_q)
 =q\,g^{2M-q-1}f^{q-1}\eta.
\]

At every good prime where the displayed source and target monomials are
primitive, the Smith diagonal of this star block is

\[
 1,2,\ldots,M.
\]

Its total finite length is therefore

\[
 \sum_p v_p(M!)\log p=\log M!=M\log M+O(M).
\]

In particular, the column \(q=p\) is source-primitive and its Wronskian
is divisible by \(p\).  Unlike a theta weight shift of size about \(p^2\),
this intrinsic construction has degree cost \(p\).

## 2. Full Hasse packet cancels the gain

The complete Hasse derivatives satisfy

\[
 D^{[r]}(t^q)=\binom qr t^{q-r}.
\]

For \(0\le r,q\le M\), this is a Pascal unitriangular matrix and has
determinant one.  Modulo \(p\), the rows of order \(r<p\) fail to see the
new direction of \(t^p\), but the row \(r=p\) restores a unit pivot.
Thus the apparent low-order Frobenius torsion is exactly compensated by
the Cartier row in the full jet lattice.

The ordinary-derivative determinant also contains the same factor \(M!\)
at the complex places.  Hence its finite Smith volume is not a net
adelic gain.  Moreover, powers of a general cofactor ratio have height
linear in their degree; summing those costs over primes can dominate the
formal \(m^3\log m\) count.

## 3. Precise remaining target

`TARGET.` Construct a truncated, Cartier-balanced second-fundamental-form
block which simultaneously:

1. retains the low-Hasse-order Frobenius torsion;
2. has full required complex rank without reinstating the order-\(p\)
   Cartier pivots;
3. couples nonseparably to the selected-sheet form
   \(B=dc\cdot dh\); and
4. has normalized complex cost \(O(\log p)\), or smaller, per prime.

Without all four properties, the cofactor Wronskian is another exact
instance of finite divisibility being paid by the archimedean metric.

