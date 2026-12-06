# A candidate `(1,3)` Hilbert model for the RCI endpoint remainder

**Status.**  The count in this note is exact, but the proposed identification
of both copies with the two kernel generators is not yet proved.  With the
differential oriented from source columns to target columns, the `R` arrow
covers targets with `r>=1` and the `H` arrow covers targets with `v>=1`.
Hence their target cokernel is the pure-`a` axis `(r,v)=(0,0)`; the half arm
comes from the `R/H` syzygy kernel.  A correct upper-bound proof must use this
two-level cokernel/kernel complex.  The Hilbert equality below must not be
used as a substitute for its exactness.

## 1. The endpoint normal-form space

The split adjacent-cap row of Note 1121 has two local kernel generators,

\[
 K_R=(-U_S^{-1}U_R,1,0),\qquad
 K_H=(-U_S^{-1}U_H,0,1).                      \tag{1}
\]

On the infinite source fan the `S` section kills both as obstructions.  At
the finite wall `u=B-1`, they are the only possible terminal generators.
The Ferrers depth advances by one under the common `x` shift, while a return
to the same endpoint arm after passing one odd cap corner costs three depth
units.  Introduce symbols

\[
 \deg z=1,\qquad\deg w=3.                     \tag{2}
\]

The resulting candidate endpoint normal-form space on page `s` is

\[
 \boxed{
 \mathcal Q_s=
 \bigoplus_{\epsilon\in\{R,H\}}
 \operatorname{span}_{\mathbf Q}
 \{e_\epsilon z^{n-3b}w^b:
 2\le n\le s+1,\ 0\le3b\le n\}.}             \tag{3}
\]

The two-copy presentation in (3) is a convenient candidate normal form.  It
is compatible with the exact free kernel (1), but one copy must ultimately
be identified through the pure-`a` target cokernel and the other through the
`R/H` syzygy kernel.  The weight three is the all-page odd-corner spacing
`q=s+2-3h` of Note 1120.

## 2. Exact Hilbert count

At fixed `n`, (3) has dimension

\[
 2\left(\left\lfloor{n\over3}\right\rfloor+1\right). \tag{4}
\]

Therefore

\[
 \dim\mathcal Q_s
 =2\sum_{n=2}^{s+1}
 \left(\left\lfloor{n\over3}\right\rfloor+1\right). \tag{5}
\]

Grouping by the exponent `b` instead gives

\[
 \dim\mathcal Q_s
 =2s+2\sum_{b=1}^{\lfloor(s+1)/3\rfloor}(s+2-3b). \tag{6}
\]

This is exactly the cascade count `c_s` of Note 1111.  In residue classes,

\[
 \boxed{
\begin{aligned}
 c_{3h}&=3h^2+7h,\\
 c_{3h+1}&=3h^2+9h+2,\\
 c_{3h+2}&=3h^2+11h+6.
\end{aligned}}                                \tag{7}
\]

The page increment is

\[
 c_s-c_{s-1}=2\left\lfloor{s+4\over3}\right\rfloor. \tag{8}
\]

Thus the jump at `s=5` is the first new `w`-monomial, rather than an
exception to a linear rank law.

## 3. Matching the explicit cascade

The `b=0` part of (3) has two cells for every `n=2,...,s+1`, hence `2s`
cells.  These are the top rim.

For every `b>=1`, the two endpoint arms have total length

\[
 2(s+2-3b).                                    \tag{9}
\]

In the original rim indexing this splits as

\[
 (s+1-3b)+(s+3-3b),                           \tag{10}
\]

which are precisely the ordinary-rim interval and its odd-boundary
completion after reindexing the second sum of Note 1111 by `b-1`.
Consequently the explicit cascade supplies one row for every standard
monomial in (3).  The negative-binomial minor of Note 1111 proves that these
symbols are independent.

## 4. The upper-bound map and its exact missing condition

Filter a common row in `row(E_s) cap row(L_s^0)` by the last source block at
which the `S` section of Note 1121 fails.  Away from `u=B-1`, apply the split
homotopy and remove its leading packet.  At the wall, reduce the remainder
in the kernel basis (1), then order it by Ferrers depth and odd-corner count.
This defines the endpoint-symbol map

\[
 \Pi_s:
 \operatorname{row}(E_s)\cap\operatorname{row}(L_s^0)
 \longrightarrow\mathcal Q_s.                \tag{11}
\]

If the finite-fan division has no hidden terminal homology, `Pi_s` is
injective.  Equations (5)--(7) then give the desired all-page upper bound

\[
 \dim(\operatorname{row}(E_s)\cap\operatorname{row}(L_s^0))
 \le c_s.                                     \tag{12}
\]

Together with the independent contained cascade, (12) would be equality.

The exact condition needed for injectivity is:

> **Endpoint Koszul normal form `EKN(s)`.**  After truncating the source
> shifts to `0<=u<B`, every terminal remainder of the split row (3) of Note
> 1121 has a unique normal form (3).  Equivalently, all overlaps between an
> `S`-reduction and an `R`- or `H`-reduction reduce to zero, and the only
> unmatched boundary cells are the two `(1,3)` arms in (3).

This is the upper-bound version of terminal-source no-backflow.  The local
Koszul calculation proves that there are at most two generators before
truncation, but truncation can create extra homology unless `EKN(s)` is
proved.  Hence the Hilbert equality alone must not be presented as the upper
bound proof.

## 5. Comparison of `L_s^0` and `L_s`

The current strip consists of the `2s` rows

\[
 H_{J,d},\qquad2\le d\le D.                   \tag{13}
\]

At source block `u`, these use Newton degree `J-u`; every row of `E_s` and
`L_s^0` has `q<J` and hence degree at most `J-1-u` in the same block.  This
one-degree separation identifies the expected leading pivots, but the
coefficient vectors live on the same finite type fan and can cancel after
radial/Hermite reduction.  Proving that they do not cancel is exactly the
terminal `(s+1)`-block Hermite determinant/JNB problem noted in Note 1071.

Thus equality

\[
 \operatorname{row}(E_s)\cap\operatorname{row}(L_s)
 =\operatorname{row}(E_s)\cap\operatorname{row}(L_s^0)           \tag{14}
\]

requires the current-strip companion of `EKN(s)`: the `2s` current leading
packets remain independent after adjoining the endpoint normal forms (3).
Finite ranks through `s=5` verify (14), but the split infinite-fan homotopy
does not prove it.

## 6. Proven reduction

The upper-bound problem is now reduced to one finite endpoint assertion,
not an unrestricted intersection calculation:

1. the only local Koszul generators are the two rows (1);
2. their admissible Ferrers standard cells are exactly (3);
3. their Hilbert length is exactly `c_s`;
4. the explicit cascade has one independent row per standard cell;
5. `EKN(s)` gives the old-intersection upper bound;
6. its current-strip companion gives (14).

The remaining proof must therefore establish the monic endpoint division,
or exhibit the first extra terminal homology class.  Additional finite rank
data cannot substitute for this step.
