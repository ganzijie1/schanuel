# The endpoint gauge is fixed-L and Padé-small on the grid

## Status

THEOREM for the algebraic identity; REDUCTION for uniform grid descent.

## 1. The fixed algebraic cokernel frame

For the three marked Padé channels let

    Sigma_L = [ S_L ; -y Q ],
    beta_L  = ( y Q adj(S_L), det(S_L) ),

as in Note 845. The adjugate identity gives

    beta_L Sigma_L = 0.

The algebraic cokernel line is therefore framed by beta_L on every etale
chart where det(S_L) is a unit. This frame depends on L and the chart, but
not on Frobenius depth T.

## 2. Exact comparison with the period frame

Let

    lambda = ( y exp(-x), 0, 0, 1 )

be the marked complex boundary functional and put

    R_L = y( exp(-x) P - Q ).

Then, identically,

    lambda Sigma_L = R_L,

and

    (det S_L) lambda - beta_L
      = ( det(S_L) R_L S_L^(-1), 0 ).                  (2.1)

The right side is precisely the denominator-free Plucker packet of Note 842.
No companion power occurs in (2.1), so the endpoint transition has no hidden
T-dependence.

## 3. Uniformity on the etale grid

On the fixed cofactor-etale chart, det(S_L) is a fixed-L algebraic function.
After removing its declared fixed divisor, the transition in (2.1) is
controlled by the Padé remainder and the fixed inverse frame S_L^(-1).
Notes 842 and 917 give

    height(transition) = O_m(L log L)

at every bounded-conjugate Minkowski grid point. Since the transition is
defined by one algebraic formula, the same endpoint unit is used at every
grid point and at every Frobenius depth T.

## 4. Consequence for the intrinsic quotient metric

Compose (2.1) with the fixed endpoint gauges in Note 919. The returned
matrix is

    M_(L,T)=U_L C^T V_L

with U_L,V_L determined entirely by the algebraic frame and its grid
transition. The intrinsic quotient metric therefore differs from the
companion metric by O_m(L log L), uniformly in T. With

    T = L (log L)^2,

this is o(T), while the Airy quotient contributes (T/6) log q.

The remaining global statement is now reduced to showing that the selected
Plucker generator remains primitive after the fixed divisor twist; no new
T-dependent endpoint choice is allowed or needed.
