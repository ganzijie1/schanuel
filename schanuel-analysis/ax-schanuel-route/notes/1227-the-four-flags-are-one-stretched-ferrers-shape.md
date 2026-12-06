# The four flags are one stretched Ferrers shape

The four copies of the triangle in Note 1220 are only parity charts.  Both
the row set and the column set are canonically one and the same stretched
Ferrers shape.

## 1. The common shape

Put `m=s-3` and define

\[
 \Omega_m=\left\{(u,d)\in\mathbb Z_{\ge0}^2:
 \left\lfloor{u\over2}\right\rfloor+
 \left\lfloor{d\over2}\right\rfloor\le m\right\}. \tag{1}
\]

Its four parity sectors are exactly the four copies of `Delta_s`, so

\[
 |\Omega_m|=4|\Delta_s|=2(s-1)(s-2).                \tag{2}
\]

## 2. Rows

For a row `(epsilon,eta,rho,y)`, set

\[
 u=2\rho+\varepsilon,\qquad d=2y+\eta.              \tag{3}
\]

This is a bijection onto `Omega_m`.  More importantly, the old wedge row
has the very simple form

\[
                         (r,t)=(u+d,u).              \tag{4}
\]

The primitive row boundary becomes

\[
 L(u,d)=\min\left(2s+1+\left\lfloor{u\over2}\right\rfloor,
                         3s-2-d\right).             \tag{5}
\]

Thus the two factorial walls are simply a vertical half-speed wall and a
diagonal wall on one lattice shape.

Equivalently, the coefficient coordinates of Note 1226 are

\[
 C=s+4+u+d,
 \qquad K=2s-6-u-2d.                                \tag{6}
\]

The inverse is unique: the parities of `u,d` recover `epsilon,eta`, while
their half-parts recover `rho,y`.

## 3. Columns

For a column `(delta,beta,P,X)`, set

\[
 v=2P+\delta,
 \qquad h=2X+\beta.                                 \tag{7}
\]

This is another bijection onto the same `Omega_m`.  The four column flags
are therefore only the parity pair of `(v,h)`.

In these coordinates the old raw column is

\[
 a=\begin{cases}
 v,&h\text{ even},\\
 v+h+1,&h\text{ odd},
 \end{cases}                                        \tag{8}
\]

\[
 j=s-2-\left\lfloor{v\over2}\right\rfloor
      -\mathbf1_{h\ \mathrm{even}}
       \left\lfloor{h\over2}\right\rfloor.         \tag{9}
\]

Equations (4), (8), and (9), substituted into the original formula of
Note 1217, give the entire primitive matrix on `Omega_m x Omega_m` without
any auxiliary flag notation.

## 4. Stable pivot matching is a fold

Fix a stable face `P>=2` and put `ell=m-P`.  Its two column branches are

\[
 h=2X\quad\hbox{and}\quad h=2X+1,
 \qquad0\le X\le\ell.                               \tag{10}
\]

The pivot row has `u=v` and second coordinate

\[
 \phi_\ell(h)=
 \begin{cases}
 \ell-X,&h=2X,\\
 \ell+X+1,&h=2X+1.
 \end{cases}                                        \tag{11}
\]

As `h` runs from `0` to `2ell+1`, (11) is a permutation of the same
interval: the even positions fold downward from `ell`, and the odd
positions fold upward from `ell+1`.  The apparently complicated parity
matching in Note 1224 is exactly this elementary fold.

## 5. Consequence for the proof

The primitive wedge theorem is now a determinant theorem on a single
Ferrers board:

> The normalized rational-curve Hermite coefficient matrix indexed on
> `Omega_m x Omega_m` is unimodular; after ordering each vertical face by
> the fold (11), its associated graded is unit triangular.

Together with the common-coordinate representation of Note 1226, this
removes the last artificial four-chart complication.  The remaining
calculation is to prove that the Newton factor
`z^P(z+2)^P` pairs with the folded interval (11) with diagonal one, while
all coefficients on the forbidden side vanish by degree.

The bijections, the row formulas, and every stable pivot fold are checked
by

```text
python tools/check-primitive-wedge-stretched-ferrers.py 3 4 5 6 7 8 9 10
```
