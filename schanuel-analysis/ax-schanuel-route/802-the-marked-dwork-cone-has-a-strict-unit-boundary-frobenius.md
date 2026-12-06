# The marked Dwork cone has a strict unit boundary Frobenius

## Status

- **THEOREM:** Haessig's inverse cochain Frobenius extends strictly to the
  mapping cone for the marked point `z=1`; no unspecified endpoint homotopy is
  needed.
- **THEOREM:** the boundary Frobenius multiplier is
  `b(a)=F(a,1)^(-1)=theta(1)^(-1)theta(a)^(-1)`, hence is a unit on the
  closed parameter disk.
- **THEOREM:** after quotienting by the boundary line, the cone is the usual
  rank-two primitive cubic Airy module.  In the monomial normal form, the
  entire off-diagonal return row is obtained by reducing
  `p F(a,z)^(-1) z^(p i)` for `i=1,2` with one explicit marked relation.
- **AUDIT:** the construction is presently an isocrystal calculation.  The
  relation contains `1/pi`; integrality and primitivity of the resulting
  return row have not yet been proved.

## 1. Haessig's inverse Frobenius

Fix a prime `p>=5`, choose `pi` with

\[
 \pi^{p-1}=-p,
\]

and put

\[
 f_a(z)=z^3+az,
 \qquad
 F(a,z)=\exp\!\bigl(\pi(f_a(z)-f_{a^p}(z^p))\bigr)
       =\theta(z^3)\theta(az).                              \tag{1.1}
\]

Here a coefficient Frobenius may be substituted for the displayed `a^p`.
On Haessig's overconvergent cochain module let

\[
 D_a=z\partial_z+\pi(3z^3+az),
 \qquad
 B_a=F(a,z)^{-1}\Phi_z,\quad \Phi_z h(z)=h(z^p).             \tag{1.2}
\]

Haessig proves that `B_a` is a right inverse to the forward Dwork operator.
Direct differentiation gives the stronger identity needed here:

\[
 \boxed{D_aB_a=pB_aD_{a^p}.}                                \tag{1.3}
\]

The advantage of (1.2), rather than the forward Cartier operator, is that
evaluation at a Frobenius-fixed marked point is literal.

## 2. The marked relative cone

Use the two-term complex

\[
 C_a^0=K_a,
 \qquad
 C_a^1=zK_a\oplus A\varepsilon,
 \qquad
 \delta_a(h)=(D_ah,h(1)\varepsilon).                        \tag{2.1}
\]

Since `1^p=1`, define

\[
 B_{\rm rel}^0=B_a,
 \qquad
 B_{\rm rel}^1(g,r\varepsilon)
   =(pB_ag,b(a)r\varepsilon),                               \tag{2.2}
\]

where

\[
 b(a)=F(a,1)^{-1}
     =\theta(1)^{-1}\theta(a)^{-1}.                         \tag{2.3}
\]

Equations (1.3) and

\[
 (B_ah)(1)=F(a,1)^{-1}h(1)
\]

give the strict cochain equality

\[
 \boxed{\delta_aB_{\rm rel}^0
       =B_{\rm rel}^1\delta_{a^p}.}                         \tag{2.4}
\]

Thus the marked relative Frobenius exists without choosing a homotopy.
Dwork's splitting function is nonzero of absolute value one on the closed
unit disk, and `theta(1)` is a `p`-th root of unity.  Therefore `b(a)` is a
unit.  This proves the slope-zero boundary hypothesis used in Notes 800--801.

## 3. Exact rank-three extension and its reduction row

Haessig proves `ker D_a=0` on the relevant cochain space and that the
primitive quotient has basis `[z],[z^2]`.  It follows from (2.1) that

\[
 0\longrightarrow A e_0\longrightarrow H^1(C_a)
 \longrightarrow M_a\longrightarrow0,                      \tag{3.1}
\]

where `e_0=[(0,epsilon)]`, and over the fraction field

\[
 H^1(C_a)=\langle e_0,e_1=[z],e_2=[z^2]\rangle.             \tag{3.2}
\]

Applying `delta_a` to `z^n` gives the complete marked reduction rule

\[
 \boxed{
 n z^n+\pi(3z^{n+3}+az^{n+1})+e_0=0
 }
 \qquad(n\ge0).                                             \tag{3.3}
\]

Consequently the inverse relative Frobenius matrix in the basis (3.2) has
the block form

\[
 \Phi_{\rm rel}^{-1}
 =\begin{pmatrix}b(a)&c_1(a)&c_2(a)\\0&&\\0&&\end{pmatrix}, \tag{3.4}
\]

where the lower-right block is the inverse primitive Airy Frobenius and the
return coefficients are defined without ambiguity by

\[
 pF(a,z)^{-1}z^{p i}
 \equiv c_i(a)e_0+\sum_{j=1}^2G_{ji}(a)e_j
 \pmod{\delta_aK_a},\qquad i=1,2.                           \tag{3.5}
\]

Formula (3.5), together with the single recurrence (3.3), is the promised
finite-place target.  It replaces the previously unspecified block `c` by a
concrete Dwork reduction functional.

## 4. The exact `pi` ledger

The parameter connection of the Dwork exponential is

\[
 \nabla_{\partial_a}=\partial_a+\pi z.
\]

On the marked boundary it is `partial_a+pi`.  After `a=-x` and insertion of
the scalar coefficient `y`, its row is

\[
 d\log y-\pi,dx,                                           \tag{4.1}
\]

not the complex row `d log y-dx`.  The discrepancy has the fixed ramified
valuation

\[
 v_p(\pi)=\frac1{p-1}.                                      \tag{4.2}
\]

At the same time, (3.3) shows why one cannot simply declare that every
return coefficient is divisible by `pi`: monomial reduction itself divides
by `pi`.  The two effects must be computed in one stable lattice.  A fixed
loss such as (4.2) would be harmless to the `N/3` gain of Note 800, but an
`N`-dependent lattice index would not be harmless.

## 5. What is now closed and what remains

The following earlier uncertainties are closed:

1. the endpoint Frobenius is a strict cochain map;
2. its multiplier is an explicit unit;
3. the relative object is a rank-three extension of the primitive Airy
   module; and
4. the return row has the exact reduction formula (3.5).

The next gate is sharply finite: at one prime, construct a stable integral
lattice for (3.2), reduce (3.5), and prove that `(c_1,c_2)` has nonzero
primitive image on the slope-`1/3` line after charging every power of `pi`.
No conclusion about Schanuel's conjecture is drawn before that calculation
and the later global Fitting descent are complete.

## 6. Verdict

`PROVED`: the marked Dwork cone carries a strict relative Frobenius with a
unit boundary block.

`PROVED`: its off-diagonal block is exactly the marked reduction of
`pF^(-1)z^(p i)` via (3.3).

`OPEN`: integral primitivity and minimal-slope nonvanishing of that block.
