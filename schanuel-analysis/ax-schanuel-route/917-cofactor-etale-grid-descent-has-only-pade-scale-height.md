# Cofactor-etale grid descent has only Pade-scale height

## Status

THEOREM under the fixed-etale-chart hypotheses of Notes 773 and 845; TARGET
for the remaining primitive Fitting-line compatibility.

## 1. Algebraic section bounds

On the fixed cofactor-etale chart, the three Pade channels satisfy

    degree(P_i), degree(Q_i) = O(L),
    h(P_i), h(Q_i) = O_m(L log L).

The matrices S_L, adj(S_L), and the Plucker determinants G_(k,ell) of Notes
842 and 845 use a fixed number of additions and multiplications. Hence

    degree(G_(k,ell)) <= B_m L,
    h(G_(k,ell)) <= A_m L log L.                         (1.1)

The same estimate holds for the algebraic cokernel framing beta_L after the
fixed divisor of det(S_L) is twisted away.

## 2. Specialization to the simultaneous grid

Let z_Q be an algebraic lift of a Minkowski grid point from Note 773. The
finite-etale chart has fixed degree and bounded local inverse constants, so

    h(z_Q) <= C_W log Q + O_W(1).                         (2.1)

For a polynomial or rational section G of degree d and coefficient height
h(G), standard height functoriality gives

    h(G(z_Q)) <= h(G) + d h(z_Q) + O_W(d+1).              (2.2)

Combining (1.1) and (2.1), if Q=L^kappa with fixed kappa>0, then

    h(G_(k,ell)(z_Q)) = O_m(L log L).                    (2.3)

The same bound applies to every fixed-size cofactor/Hasse/Plucker packet and
to the determinant of the fixed certificate transition matrices.

The checker tools/check_grid_descent_height_ledger.py verifies the asymptotic
coefficient in (2.3) symbolically.

## 3. Why this is the correct scale

The Airy quotient contributes a finite-place Arakelov difference

    (1/6) T log q + O(log T),

while the entire Pade/cofactor/grid specialization costs only

    A'_m L log L + O_m(L).

Taking T=C L log L with C sufficiently large therefore absorbs this cost,
provided the selected Plucker/Fitting section has the intrinsic quotient
metric and the comparison distortion is o(T). The grid itself does not
create a hidden T-linear term.

## 4. Remaining conditions

This note proves the height budget, not the final contradiction. The
remaining conditions are:

1. the specialized Plucker packet is nonzero and primitive on the selected
   Fitting line;
2. its complex jets satisfy the required Pade smallness after the same
   cofactor transition; and
3. the local Airy quotient metric from Note 848 descends through the same
   transition with o(T) distortion.

Conditions 1 and the local part of 2 are supplied by Notes 842, 845, 885,
and 914. Conditions 2--3 still require a uniform global grid statement.
