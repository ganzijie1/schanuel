# Global denominator absorption is still the selector gap

Status: BARRIER and exact TARGET.

Let u_T be an entry of C^T that generates J_T at the selected ordinary
place. The local high-quotient scalar is

    q_T = det(C^T) / u_T.

It has selected valuation b_T and quotient-scale archimedean growth. It need
not be integral at the other finite places because u_T need not generate the
global first Fitting ideal. Define its denominator ideal

    B_T = product_v p_v^max(0, v(u_T)-v(det(C^T))).

For a Plucker value g_L in I_L, the product q_T g_L is a global algebraic
integer exactly when

    v(g_L) >= v(u_T)-v(det(C^T))

at every finite place, equivalently (g_L) is divisible by B_T. This is the
precise global absorption condition.

The exterior packet and adjugate naturality proved in Notes 934--940 preserve
the ideal-valued quotient, but do not prove that one Padé-small Plucker
combination lies in B_T I_L with coefficient height o(T). Choosing Bezout
coefficients to force this divisibility can cost the full T/6 margin, exactly
as predicted by Note 905.

There are therefore two valid exits:

1. prove a denominator-absorption theorem producing g_(L,T) in I_L with
   B_T dividing (g_(L,T)) and total additional height o(T); or
2. prove an arithmetic exceptional-intersection theorem for the positive
   metrized line D_T J_T^(-1) I_L, converting its T/6 degree and Padé-small
   jets into a fixed positive-dimensional residual support.

Neither follows from the finite matrix identities alone. This is the current
global arithmetic gap in the Ax--Schanuel route.

The place-by-place equivalence is checked in
`tools/check_global_denominator_absorption_condition.py`.
