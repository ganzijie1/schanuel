# Note 2152. The Cayley resolvent block pays its denominator by one lattice covolume

## 1. Integral Newton lattice

On the integer Newton basis
\[
e_j(h)={h\choose j},\qquad0\le j\le r,                \tag{1.1}
\]
translation satisfies
\[
Se_j=e_j+e_{j-1},\qquad S=I+N,quad N^{r+1}=0,         \tag{1.2}
\]
so \(S\in\operatorname{GL}_{r+1}(\mathbf Z)\).

For an integer exponential eigenvalue \(b\ne-1\), put
\[
A=E+I=bS+I=(b+1)I+bN.                                \tag{1.3}
\]
Then
\[
\boxed{\det A=(b+1)^{r+1}.}                          \tag{1.4}
\]

## 2. Exact denominator lattice

For \(m\ge1\), define
\[
\Lambda_m=A^{-m}\mathbf Z^{r+1}\subset\mathbf Q^{r+1}. \tag{2.1}
\]
Its covolume is
\[
\boxed{\operatorname{covol}(\Lambda_m)
=|b+1|^{-m(r+1)}.}                                   \tag{2.2}
\]
Equivalently, a whole integral basis of the resolvent block pays total
denominator determinant
\[
|b+1|^{m(r+1)},                                      \tag{2.3}
\]
not one maximal entry denominator for every column.

Indeed,
\[
A^{-m}=(b+1)^{-m}
\sum_{j=0}^{r}(-1)^j{m+j-1\choose j}
\left({b\over b+1}\right)^jN^j.                     \tag{2.4}
\]
Entrywise clearing by \((b+1)^{m+r}\) would charge
\((b+1)^{(m+r)(r+1)}\) to a square block.  The saturated lattice removes
the spurious factor
\[
\boxed{|b+1|^{r(r+1)}}                               \tag{2.5}
\]
before any further Smith divisibility is used.

## 3. Cayley powers

Since \(E-I=bS-I\) is integral and commutes with \(A\),
\[
X^m=(E-I)^m(E+I)^{-m}                                \tag{3.1}
\]
maps the lattice \(\Lambda_m\) through an integral numerator.  Thus (2.3)
is a valid determinant-level denominator bound for every Cayley power.
Tensor products over logarithmic coordinates multiply these covolumes.

This is the exact analogue of Note 2137's principle: a whole block pays one
lattice determinant, not an independent cofactor/denominator for each
column.

## 4. What this does and does not recover

The gain (2.5) removes the Jordan-thickness overhead that appears in
entrywise clearing.  It does **not** remove the main
\(m(r+1)\log|b+1|\) term, and it does not yet control the common odd lcm in
the sum
\[
2\sum_{k<N}{X^{2k+1}\over2k+1}.                      \tag{4.1}
\]
For fixed Ferrers thickness \(r\), (2.5) is independent of \(N\), so it
cannot by itself reverse the scalar no-go of Note 2151.  A winning packet
still needs either:

1. growing but structured Ferrers thickness, making (2.5) a same-scale
   content term; or
2. a joint Smith theorem for all odd Cayley powers in (4.1), recovering a
   positive fraction of their main denominator.

This note proves the first collective denominator theorem but not the full
RDC inequality.

Run `python tools/check-note2152-cayley-block-covolume.py`.

