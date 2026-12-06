# The two critical body blocks are the two depth parities

## 1. Remove the fixed-`j` unit shear

For an `i=0` source column `c=(0,j,u,v)`, Note 1291 gives

\[
 \mathcal F_c(t,y)=
 y^{L+j}(1+ty)^j(e^{ty^2}-1)^v(e^t-1)^u.          \tag{1.1}
\]

Its reflected mate has symbol

\[
 \mathcal F_{R(c)}(t,y)=
 y^{L-j}(1+ty)^j(e^{ty^2}-1)^u(e^t-1)^v.          \tag{1.2}
\]

On any successor-closed `(q,D)` coefficient wedge, multiplication by
`(1+ty)^j` is a unit lower-triangular row shear.  Formally divide it out
and take the plus or minus reflection combination.  The normalized parity
symbol is

\[
 \boxed{
 H_{j,u,v}^{\pm}(t,y)=
 y^{L+j}(e^{ty^2}-1)^v(e^t-1)^u
 \ \pm\ y^{L-j}(e^{ty^2}-1)^u(e^t-1)^v.}         \tag{1.3}
\]

This is an exact row operation with diagonal one whenever the retained
wedge contains its required predecessors.  Verifying that finite-window
condition for the actual critical quotient (including its bottom edge) is
part of the wedge identification in Section 4; the formal identity itself
has no such hypothesis.

## 2. Exact two-Stirling entry

Let

\[
                         D=L+j+2k.                 \tag{2.1}
\]

Using `T_p(u)=u!S(p,u)`, the coefficient of `t^q/q!` at depth `D` in
(1.3) is

\[
 \boxed{
 {q!\over(q-k)!k!}T_{q-k}(u)T_k(v)
 \ \pm\
 {q!\over(q-k-j)!(k+j)!}
 T_{q-k-j}(v)T_{k+j}(u),}                         \tag{2.2}
\]

with the convention that a term with a negative factorial index is zero.
Formula (2.2) is simply the product of the two exponential generating
functions in (1.3).  It keeps both Stirling indices visible and is the
exact bridge to the order-ideal interpolation theorem of Note 1292.

## 3. The block orders follow from parity

After the tail depths `2,...,L-1` are removed, the critical body is

\[
                         L\le D\le2s+1.            \tag{3.1}
\]

The normalized `j=1` symbol is supported only when

\[
                         D\equiv L+1\pmod2,
\]

and the normalized `j=2` symbol only when

\[
                         D\equiv L\pmod2.          \tag{3.2}
\]

The interval (3.1) has `2s-L+2` elements.  Hence the two parity classes
have sizes

\[
 \boxed{
 a=\left\lfloor{2s-L+2\over2}\right\rfloor,
 \qquad
 b=\left\lceil{2s-L+2\over2}\right\rceil.}       \tag{3.3}
\]

This proves the body orders in Note 1289(1.3) for the normalized symbol.
Transferring them to the actual quotient requires the finite-window check
stated above.  In the coordinate (2.1),
the current `j=1` rows are `k=0,...,a-1`, while the current `j=2` rows are
`k=-1,...,b-2`.  The exceptional `k=-1` row uses only the reflected term
of (2.2); it is the source-wall exchange visible in the finite pivots.

## 4. Remaining wedge statement

The analytic parity calculation is now closed.  For each `j=1,2`, one must
check the unit shear at the finite boundary and show that the old rows and
source cells in (2.2) form nested product-order lower sets before and after
adjoining the current `k`-interval.  Once this **fixed-`j` wedge
identification** is proved, Note 1292 gives the Schur determinant
immediately.

Thus the earlier coupled body problem has split into two independent
combinatorial assertions, one for each depth parity.  No interaction
between `j=1` and `j=2` remains once the finite-window unit shear is
justified.

## 5. Exact audit

The checker compares the original two reflected endpoint sums with the
convolution of `(1+ty)^j` and (2.2), including all factorial scalings:

```text
python tools/check-fixed-j-parity-symbol.py
```

It verifies 205200 identities over the integers.  The all-order proof is
the formal multiplication in Sections 1--2; the computation is an
independent index and normalization audit.
