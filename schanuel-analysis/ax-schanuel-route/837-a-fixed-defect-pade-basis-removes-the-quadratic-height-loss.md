# A fixed-defect Padé basis removes the quadratic height loss

## Status

- **THEOREM:** the boundary space in Note 836 has an explicit basis of
  ordinary two-sided Padé pairs indexed by `m+2` adjacent degree splittings.
- **THEOREM:** the `m` Airy-defect equations together with the two prescribed
  input coordinates form a generalized Vandermonde matrix with an exact
  nonzero determinant.
- **THEOREM:** for fixed defect depth `m`, the two primitive rational channels
  can be cleared with divided-power logarithmic height
  `L log L + O_m(L)`, rather than the crude `O(L^2)` Pascal-minor bound.
- **THEOREM:** after that clearing, their boundary remainder at every fixed
  archimedean argument satisfies `log |R| <= -L log L + O_m(L)`.
- **TARGET:** insert the independent Frobenius depth `T` and prove that its
  second Airy Fitting gain exceeds the remaining linear finite and
  archimedean charges.  The defect depth can remain fixed if the global
  comparison uses a fixed Hasse/Ferrers jet order.

## 1. An adjacent Padé basis for the entire boundary space

Fix `m` and `L>=m+2`, and set

\[
 N=2L-m-1.
\]

For `j=0,...,m+1`, put

\[
 u_j=L-j,\qquad v_j=N-u_j=L-m-1+j.                \tag{1.1}
\]

Both degrees lie between `1` and `L`. Define

\[
 P_u(x)=\sum_{k=0}^{u}
   \frac{(u)_{\underline k}}{(N)_{\underline k}}\frac{x^k}{k!},
 \qquad
 Q_v(x)=P_v(-x),                                  \tag{1.2}
\]

where the denominator `N` is kept fixed in both coefficient formulas. The
standard Padé integral identity is

\[
 P_u(x)-e^xQ_v(x)
 =\frac{(-1)^{v+1}x^{N+1}}{N!}
   \int_0^1 t^u(1-t)^v e^{(1-t)x}\,dt.            \tag{1.3}
\]

Thus every pair has boundary order `N+1=2L-m`. The space of all degree-at-
most-`L` pairs with this order has dimension

\[
 2(L+1)-(2L-m)=m+2.
\]

The pairs in (1.1) have distinct terminal degrees, so they form a basis.

## 2. The defect matrix is a generalized Vandermonde

The divided-power coefficient of `P_u` is

\[
 A_k(u)=\frac{(u)_{\underline k}}{(N)_{\underline k}}.          \tag{2.1}
\]

Form the `m+2` row functions

\[
 F_1(u)=A_1(u),\qquad F_2(u)=A_2(u),              \tag{2.2}
\]

and, for `0<=r<m`,

\[
 F_{r+3}(u)
 =-A_{r+3}(u)-2A_{r+2}(u)-A_{r+1}(u)+rA_r(u).     \tag{2.3}
\]

They are precisely the two Airy input coordinates followed by the first `m`
coefficients of `B(P_u)`. Every `F_d` vanishes at `u=0`, has degree exactly
`d`, and has leading coefficient

\[
 c_1=(N)_{\underline1}^{-1},\quad
 c_2=(N)_{\underline2}^{-1},\quad
 c_d=-(N)_{\underline d}^{-1}\ (3\le d\le m+2).  \tag{2.4}
\]

Let `M=(F_d(u_j))`. Dividing each column by `u_j` leaves evaluation of a
degree-graded basis of degrees `0,...,m+1`. Therefore

\[
 \boxed{
 \det M
 =\left(\prod_j u_j\right)
  \left(\prod_{d=1}^{m+2}c_d\right)
  \left(\prod_{i<j}(u_j-u_i)\right)\ne0.}          \tag{2.5}
\]

Solving

\[
 M c^{(1)}=(1,0,0,\ldots,0)^t,
 \qquad
 M c^{(2)}=(0,1,0,\ldots,0)^t                    \tag{2.6}
\]

produces two combinations with defect order `m`, boundary order `2L-m`, and
the same Airy columns `(-1,-1)^t,(-1,0)^t` as before. Their determinant is
exactly `-1` over `Q`.

## 3. Sharp fixed-`m` height bound

Put

\[
 D_{L,m}=(N)_{\underline L}=\frac{N!}{(N-L)!},
 \qquad R_{L,m}=(N)_{\underline{m+2}}.             \tag{3.1}
\]

The first factor clears every divided-power coefficient of every basis pair,
because

\[
 \frac{D_{L,m}}{(N)_{\underline k}}in\mathbf Z
 \qquad(0\le k\le L).                             \tag{3.2}
\]

The matrix `M_tilde=R_(L,m) M` is integral. If

\[
 E_{L,m}=|\det M_{\rm tilde}|,                    \tag{3.3}
\]

then Cramer's rule gives `E_(L,m)c_j^(i) in Z`. For fixed `m`, (2.5) shows

\[
 \log E_{L,m}=O_m(\log L),                        \tag{3.4}
\]

and the fixed-size adjugate gives

\[
 |E_{L,m}c_j^{(i)}|\le L^{O_m(1)}.                \tag{3.5}
\]

Hence multiplication by

\[
 H_{L,m}=D_{L,m}E_{L,m}                           \tag{3.6}
\]

makes both channels integral in the divided-power lattice, with

\[
 \log H_{L,m}=L\log L+O_m(L).                     \tag{3.7}
\]

This proves the cancellation hidden by the `O(hL)` Cramer estimate in the
terminal Pascal coordinates.

## 4. Archimedean remainder after integral clearing

For `|x|<=R`, (1.3) gives

\[
 |P_u(x)-e^xQ_v(x)|
 \le e^R R^{N+1}\frac{u!v!}{N!(N+1)!}.            \tag{4.1}
\]

After multiplication by `D_(L,m)`, the `N!` cancels and the factorial ratio
is

\[
 \frac{u!v!}{(N-L)!(N+1)!}.                       \tag{4.2}
\]

Here `u=L+O_m(1)`, `v=L+O_m(1)`, and `N-L=L+O_m(1)`. Stirling's formula,
together with (3.5), therefore yields uniformly on every fixed finite set of
archimedean conjugates

\[
 \boxed{
 \log|H_{L,m}(P-e^xQ)|
 \le -L\log L+O_m(L).}                            \tag{4.3}
\]

The crucial point is that `m` is now independent of the Frobenius iteration
depth. A fixed Hermite/Ferrers comparison order needs only fixed `m`, whereas
the positive Airy Fitting valuation may still grow with a separate parameter
`T`.

