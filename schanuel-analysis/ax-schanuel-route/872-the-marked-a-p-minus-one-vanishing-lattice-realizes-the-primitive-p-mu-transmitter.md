# The marked `A_(p-1)` vanishing lattice realizes the primitive `p mu` transmitter

## Status

- **THEOREM:** bordering the `A_(p-1)` Cartan lattice by one endpoint and the
  residual `mu` gives a square presentation with determinant `p mu` and a
  unit complementary minor.
- **THEOREM:** its cokernel is the cyclic module `A/(p mu)`, not the split
  module `A/(p) direct-sum A/(mu)`.
- **POSITIVE ADVANCE:** this supplies a natural vanishing-lattice realization
  of the primitive Yoneda transmitter previously postulated abstractly in
  Notes 508, 811, and 826.
- **OPEN:** strict identification of the Cartan endpoint with the marked Airy
  return and the residual entry with the actual Padé exponential period,
  including the global metric ledger.

## 1. The finite `A_(p-1)` Cartan lattice

Let `n=p-1` and let

\[
 C_n=\begin{pmatrix}
 2&-1&&0\\
 -1&2&\ddots&\\
 &\ddots&\ddots&-1\\
 0&&-1&2
 \end{pmatrix}.                                           \tag{1.1}
\]

The determinant recurrence

\[
 D_n=2D_{n-1}-D_{n-2},
 \qquad D_0=1,
 \qquad D_1=2
\]

gives

\[
 \det C_n=n+1=p.                                          \tag{1.2}
\]

Its Smith form is

\[
 \operatorname {diag}(1,\ldots,1,p).                     \tag{1.3}
\]

Indeed the leading minors of sizes `1,...,n-1` contain unit minors, while
(1.2) is the full determinant.  Geometrically this is the root lattice of
the `A_(p-1)` vanishing cycles; its discriminant group is cyclic of order
`p`.

The endpoint vector `e_1` generates that discriminant group.  Explicitly,

\[
 C_n^{-1}e_1
 =\frac1p(n,n-1,\ldots,1)^t,                              \tag{1.4}
\]

whose class has exact denominator `p`.

## 2. Marked residual border

Over

\[
 A=\mathbb Z_p[[\mu]],
\]

define the `p by p` presentation

\[
 B_p(\mu)=
 \begin{pmatrix}
 C_{p-1}&e_1\\
 0&\mu
 \end{pmatrix}.                                           \tag{2.1}
\]

Block triangularity gives

\[
 \det B_p(\mu)=p\mu.                                     \tag{2.2}
\]

Now take all of the first `p-1` rows and the columns consisting of the first
`p-2` Cartan columns together with the marked last column.  The resulting
`(p-1) by (p-1)` matrix has determinant `1` for odd `p`.  Hence

\[
 \operatorname {Fitt}_1(\operatorname {coker}B_p)=A.      \tag{2.3}
\]

The cokernel is therefore cyclic.  Combining cyclicity with (2.2) yields

\[
 \boxed{\operatorname {coker}B_p(\mu)\simeq A/(p\mu).}    \tag{2.4}
\]

The endpoint column is exactly the primitive Yoneda entry joining the
Cartan discriminant to the residual quotient.

## 3. Why this differs from the previous node blocks

Without the endpoint column, the specialization is the split presentation

\[
 C_{p-1}\oplus(\mu),
\]

whose cokernel is

\[
 A/(p)\oplus A/(\mu).                                    \tag{3.1}
\]

It has the same determinant `p mu` as (2.1), but its first Fitting ideal is
`(p,mu)`, not the unit ideal.  Thus (2.4) is genuinely nonsplit data that an
ordinary determinant cannot see.

After inverting `p`, (2.4) becomes `A[1/p]/(mu)`, retaining precisely the
complex exponential residual.  At the arithmetic specialization `mu=p`, it
becomes

\[
 \mathbb Z_p/(p^2),                                      \tag{3.2}
\]

the primitive length-two block sought throughout the theta/Airy route.

## 4. Geometric interpretation

For the singularity

\[
 s^p=a\mu,
\]

the vanishing cycles form the `A_(p-1)` chain.  Choosing one endpoint
thimble is the geometric marking represented by `e_1`.  The border (2.1)
therefore has a natural interpretation:

1. `C_(p-1)` is the integral vanishing-cycle intersection lattice;
2. `e_1` is the marked endpoint cycle;
3. `mu` is the Kummer/exponential boundary coefficient.

Unlike the isolated character calculation of Notes 868--870, the full
Cartan lattice retains its discriminant and the marking prevents the
arithmetic and residual factors from splitting.

## 5. Remaining strict comparison and metric gate

The algebraic receiver (2.1) is complete, but using it in the Schanuel proof
requires two further theorems.

### Gate A: same-period realization

Construct a filtered nearby-cycle morphism identifying:

- the Cartan discriminant line with the normalized marked Airy finite layer;
- the endpoint `e_1` with the primitive return row computed in Note 860; and
- the scalar `mu` with the actual Padé period `y exp(-x)-1` on the selected
  circuit.

### Gate B: product-formula strictness

The scalar determinant `p` in (1.2) has archimedean norm cost `log p`, so it
cannot be counted alone as surplus.  One must retain the nonsplit Fitting
filtration (2.3)--(2.4) through the adelic comparison and combine it with the
complex Padé smallness without separately principalizing the Cartan
discriminant.

If Gates A and B hold uniformly in the interpolation level, the receiver is
exactly the `p mu` transmitter needed by the minimal-circuit contradiction.
They are not proved by the present lattice calculation.

