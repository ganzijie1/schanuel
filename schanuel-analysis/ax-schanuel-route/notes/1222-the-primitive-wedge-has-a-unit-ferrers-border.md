# The primitive wedge has a unit Ferrers border

The Ferrers coordinates of Note 1220 expose a canonical border which is
provably unit triangular at every order.  Peeling it reduces unimodularity
to one exact Schur-core identity.

## 1. The boundary columns

Use column coordinates

\[
                         (\delta,\beta,p,x)
 \in\{0,1\}^2\times\Delta_s.                       \tag{1}
\]

Take the face

\[
                         p=0.                       \tag{2}
\]

It contains `4(s-2)` columns.  Match the column
`(delta,beta,0,x)` to the row

\[
 \begin{cases}
 (\varepsilon,\eta,p,x_r)
   =(\delta,0,s-3-x,0),&\beta=0,\\
 (\varepsilon,\eta,p,x_r)
   =(\delta,1,s-3-x,x),&\beta=1.
 \end{cases}                                        \tag{3}
\]

These rows are distinct and also number `4(s-2)`.

## 2. Unit triangularity

Order the matched labels by

\[
 (0,0,s-3),(1,0,s-3),\ldots,(0,0,0),(1,0,0),
 (0,1,0),(1,1,0),\ldots,(0,1,s-3),(1,1,s-3).       \tag{4}
\]

Let `B_s` be the corresponding border submatrix of the primitive matrix
`U_s`.

For a low-side row `(delta,0,x)` and low-side column
`(e,0,y)`, the lower binomial index is

\[
                         k=2(x-y)+e-\delta.          \tag{5}
\]

Thus a nonzero entry requires either `x>y`, or `x=y` and
`delta<=e`; this is weakly above the diagonal in the order (4).

Every high-side-row/low-side-column entry has

\[
                         k=e-\delta-2x-2y-2<0,       \tag{6}
\]

so the lower-left flag block vanishes.

For a high-side row `(delta,1,x)` and high-side column
`(e,1,y)`,

\[
                         k=2(y-x)+e-\delta.          \tag{7}
\]

Again nonzero entries are weakly above the diagonal in (4).  On the
diagonal, `k=0`, the factorial level equals the row boundary, and the
column content is zero.  Hence every diagonal entry is one.

Therefore

\[
                         B_s\text{ is unit upper triangular},
 \qquad\det B_s=1.                                  \tag{8}
\]

This is an all-order proof, not an audit.

## 3. The remaining Ferrers core

After deleting (2)--(3), the remaining rows become four copies of
`Delta_(s-1)` by

\[
 (\varepsilon,0,p,x)\mapsto(\varepsilon,0,p,x-1),
 \qquad
 (\varepsilon,1,p,x)\mapsto(\varepsilon,1,p,x),    \tag{9}
\]

and the remaining columns become four copies of `Delta_(s-1)` by

\[
 (\delta,\beta,p,x)\mapsto(\delta,\beta,p-1,x).    \tag{10}
\]

Write the reordered matrix as

\[
 \begin{pmatrix}B_s&C_s\\D_s&E_s\end{pmatrix}      \tag{11}
\]

and define the integral Schur core

\[
 S_s=E_s-D_sB_s^{-1}C_s.                            \tag{12}
\]

Because `B_s` is integral unit triangular, `B_s^(-1)` and `S_s` are
integral.

The row permutation in (11) is even.  The column permutation has sign
`(-1)^s`.  Consequently

\[
                         \det U_s=(-1)^s\det S_s.    \tag{13}
\]

## 4. The single remaining induction identity

Exact computation through `s=10` gives

\[
                         \boxed{\det S_s=\det U_{s-1}.} \tag{14}
\]

If (14) is proved for arbitrary `s`, then (13) and the base case give

\[
 \det U_s=(-1)^{\lfloor(s-1)/2\rfloor},             \tag{15}
\]

closing the primitive wedge theorem.

Thus the all-order determinant problem has been reduced from an
`N_s x N_s` evaluation to the exact core identity (14).  The expected proof
of (14) is the Toeplitz/Hermite lowering change of row basis: under (10),
the new column has type `a+2`, while (9) changes the two row flags by the
two coefficient shifts induced by

\[
                         f_{a+2}={z^2\over(1+z)^2}f_a. \tag{16}
\]

The border elimination supplies exactly the missing endpoint corrections.

## 5. Verification

Run

```text
python tools/check-primitive-wedge-border-peeling.py 3 4 5 6 7 8 9 10
```

The checker verifies the explicit unit triangular border, permutation
signs, integrality of the Schur core, and identity (14) in exact arithmetic.
