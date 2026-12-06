# The radial bit detects Padé motion, but the circuit defect destroys scalar Padé order

## Status

- **THEOREM:** the bit `sigma` of Note 771 is exactly the criterion for a nonconstant additive exponential displacement on a direction fibre.
- **BARRIER:** after pullback to the algebraic circuit, a scalar Padé remainder generically has order one, not order `2n+1`.
- **THEOREM:** cofactor contraction kills the weighted first differential at the selected point and therefore starts at order two.
- **TARGET:** a multilevel osculating cofactor section killing all orders through `T-1` with a primitive integral coefficient lattice.

## 1. The exact additive-motion criterion

Work on the direction chart `x_j != 0` and write

\[
 x_i=a_i\lambda,\qquad a_j=1,
\]

where the direction coordinates `a_i=x_i/x_j` belong to the direction
field `F` and `lambda=x_j`.  On the geometric generic direction fibre the
`a_i` are constant.  Therefore

\[
 dx_i=a_i\,d\lambda.                               \tag{1}
\]

The bit from Note 771 is

\[
 \sigma=\operatorname {trdeg}_F F(\lambda)\in\{0,1\}.
\]

It follows immediately that:

- if `sigma=1`, `lambda` is a nonconstant additive coordinate and the
  interval exponential motive with potential `s=lambda_1-lambda_0` pulls
  back nontrivially;
- if `sigma=0`, every `x_i` is relatively constant, so every additive
  exponential displacement is zero and the Padé motive is constant on the
  direction fibre.

Thus relative cofactor motion by itself is insufficient.  It may be caused
entirely by toric motion when `sigma=0`.

## 2. Exact scalar defect formula

Assume `sigma=1` and restrict to a smooth analytic curve in the direction
fibre on which `lambda` is a local coordinate.  Choose logarithm branches
near the selected point and put

\[
 g_i(\lambda)=\log y_i(\lambda)-a_i\lambda,
 \qquad dg_i={dy_i\over y_i}-dx_i=\omega_i.         \tag{2}
\]

For a displacement `s`, the algebraic Padé residual in coordinate `j` is

\[
 L_{n,j}(\lambda,s)
 =y_j(\lambda)P_n(s)-y_j(\lambda+s)P_n(-s).         \tag{3}
\]

Since

\[
 {y_j(\lambda+s)\over y_j(\lambda)}
 =e^s e^{g_j(\lambda+s)-g_j(\lambda)},
\]

equation (3) becomes the exact decomposition

\[
 {L_{n,j}\over y_j(\lambda)}
 =E_n(s)-e^sP_n(-s)
  \left(e^{\Delta_s g_j}-1\right),                 \tag{4}
\]

where `E_n(s)=P_n(s)-e^sP_n(-s)` has order `2n+1` and
`Delta_s g_j=g_j(lambda+s)-g_j(lambda)`.

If `g_j'(lambda)` is nonzero, the second term of (4) has leading term

\[
 -P_n(0)g_j'(\lambda)s=-c_ng_j'(\lambda)s.          \tag{5}
\]

It overwhelms the Padé remainder.  Therefore ordinary pullback of the
relative exponential period to `W` does **not** preserve Padé order; the
generic algebraic circuit has only first-order contact with the exponential
transport in a single coordinate.

## 3. What the cofactor relation really buys

Let `C=(C_1,...,C_n)` generate the circuit cofactor line.  Its defining
identity is

\[
 \sum_i C_i\,dg_i=0.                                \tag{6}
\]

Choose logarithm branches with `g_i=0` at the selected exponential point
and set

\[
 \Phi=\sum_i C_i g_i.
\]

Then

\[
 d\Phi=\sum_i C_i,dg_i+\sum_i g_i,dC_i
       =\sum_i g_i,dC_i,                           \tag{7}
\]

so both `Phi` and `dPhi` vanish at the selected point.  Hence the intrinsic
cofactor contraction starts in order at least two.  Its quadratic leading
term is governed by the variation `dC` paired with the logarithmic defect
`dg`; this is the second-fundamental-form phenomenon isolated in Note 440.

Equation (7) is exactly an order-two gain, not an all-order theorem.  Higher
derivatives contain `D^r C` and `D^(r+1)g`.  The determinant-one Hasse
simplex of Note 779 can organize these channels, but smallness through order
`T-1` requires solving the full osculating system; it is not inherited from
the scalar Padé remainder.

## 4. Corrected two-branch use of Padé and theta

The direction fibre now splits more sharply.

### `sigma=1`: mixed radial Padé branch

Use `lambda=x_j` for the relative interval exponential motive, but couple
its Padé levels to the moving cofactor jets so that the defect term in (4)
is cancelled through all required orders.  Notes 782--783 provide the
primitive adjacent-level carrier and the complex period comparison.  The
open arithmetic theorem is a saturated integral solution of this osculating
system with `T>s+H`.

### `sigma=0`: purely toric branch

All additive potentials are constant.  Padé levels contribute no small
exponential period on the fibre.  One must instead use the relative
rank-two character sector of Note 771 (when non-tautological) and a
theta/Kummer comparison.  Importing the radial Padé tower here would be a
constant tensor factor and hence product-formula neutral.

## 5. Revised all-order target

For `sigma=1`, the next target is no longer merely an integral realization
of (1) in Note 783.  It is the following coupled statement:

> Find integral cofactor-Hasse coefficients `U_0,...,U_(T-1)` such that the
> joint Padé residual obtained from (4) has its first `T-1` selected jets
> zero (or exponentially small after algebraic specialization), while the
> coefficient module is primitive up to a fixed ideal and the adjacent
> Padé minors retain the `+/-2` charge of Note 782.

This formulation places the missing work at the correct order: Padé gives
the high-order model, the cofactor gives the first nontrivial cancellation,
and the Hasse/interpolation determinant must propagate that cancellation
without reintroducing the terminal factorial.

