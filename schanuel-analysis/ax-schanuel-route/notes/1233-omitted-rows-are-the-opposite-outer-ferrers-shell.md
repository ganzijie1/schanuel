# Omitted rows are the opposite outer Ferrers shell

The canonical square subsystem of Note 1217 implies all deleted top-even
rows for a structural reason.  Current columns and omitted rows are the
two opposite outer shells of the stretched Ferrers board.

## 1. Current columns are the outer low shell

Put `m=s-3`.  A current column has `j=0` and `a=2P+delta`.  Extending the
column coordinates of Note 1227 by one order gives

\[
 \beta=0,
 \qquad X=m+1-P,
 \qquad P+X=m+1.                                    \tag{1}
\]

Thus the current packet is precisely the outer `beta=0` boundary of
`Omega_(m+1)`.  The first pair `P=0,X=m+1` is identically zero in the
whole wedge by the support inequalities.

## 2. Omitted rows are the outer high shell

The deleted rows are

\[
 (r,t)=(2m+2,2p),
 \qquad0\le p\le m+1.                               \tag{2}
\]

In the coordinates `(u,d)=(t,r-t)`, put

\[
 x=m+1-p.
\]

Then

\[
 u=2p,
 \qquad d=m-p+x+1,                                  \tag{3}
\]

which is exactly the outer `beta=1` row chain of `Omega_(m+1)`.

## 3. Block-triangular closure

By Note 1232 the inner square matrix has the branch form

\[
 U_s=\begin{pmatrix}
 A_{\rm low}&C\\0&D_{\rm high}
 \end{pmatrix},                                     \tag{4}
\]

where both diagonal blocks are invertible.  Every outer low current column
has zero entries on the inner high row block, so its right-hand side is

\[
                         \binom b0.                  \tag{5}
\]

If `(x_low,x_high)` is its coordinate vector in the old columns, the lower
equation in (4) is

\[
                         D_{\rm high}x_{\rm high}=0.
\]

Hence

\[
                         x_{\rm high}=0.             \tag{6}
\]

The same support defect (5) of Note 1232 says that every outer high row
annihilates every inner low column.  It also annihilates the outer low
current packet.  Therefore, using (6),

\[
 \text{outer-high old rows}\cdot x
 =0
 =\text{outer-high current rows}.                   \tag{7}
\]

Equation (7) proves at arbitrary order that the coordinates obtained from
the canonical square subsystem satisfy every omitted top-even row.

## 4. Consequence

The first assertion in Section 2 of Note 1217 is now an all-order theorem,
not a finite-field observation.  The remaining terminal task is to extract
the source-distance support and the Leibniz--Hasse diagonal from the low
branch solution `A_low^(-1)b`.

The outer-shell identifications, the vanishing high coordinates, and the
omitted-row closure are audited exactly over the rationals by

```text
python tools/check-canonical-wedge-outer-shell-closure.py 3 4 5 6 7 8
```
