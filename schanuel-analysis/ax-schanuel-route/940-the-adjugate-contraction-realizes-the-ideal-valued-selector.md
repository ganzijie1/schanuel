# The adjugate contraction realizes the ideal-valued selector

Status: THEOREM for the local channel square and its DVR quotient; BARRIER
for the claimed global scalar consequence. Note 942 gives the correction.

Correction: det(A_T X_L) is an actual scalar with determinant-scale complex
growth. Passing to the T/2 quotient norm divides by the first Fitting ideal
only as a metrized-line operation; it does not construct a scalar generator
of that inverse ideal. Therefore the local contraction alone does not yet
produce an element with both high finite order and quotient-scale ordinary
archimedean absolute value.

Keep the two Hasse/cofactor channels as a column pair

    X_L = [P_L, s_L],
    s_L = nu_L + mu P_L.

Their wedge satisfies the exact residual cancellation

    det[P_L,s_L] = det[P_L,nu_L].                    (1.1)

Let A_T=adj(C^T). The nonsplit receiver is the single contracted pair

    Y_(L,T) = A_T X_L.

It is not the external product of a Plucker scalar and an Airy determinant.
Indeed,

    det Y_(L,T)
      = det(A_T) det[P_L,nu_L]
      = det(C^T) det[P_L,nu_L],                      (1.2)

while the coordinate ideal of A_T is J_T. Dividing the exterior packet by
that coordinate ideal gives the canonical ideal-valued section

    sigma_(L,T) in D_T J_T^(-1) I_L,

which is exactly Hom(I_L^(-1),Q_T) from Note 932. The division is by the
ideal sheaf J_T, not by a chosen scalar generator.

At a selected DVR with Smith exponents a_T<=b_T, equation (1.2) has total
order a_T+b_T plus the integral Plucker order, while the coordinate ideal
has order a_T. Hence sigma has the required high order b_T plus the Plucker
order. At the complex place, the intrinsic quotient norm of A_T contributes
T log(q)/2+O(log T), and (1.1) contributes the Padé-small Plucker norm.
Thus the finite/complex difference remains T log(q)/6 before the fixed
O(L log L) transitions.

The exact residual and DVR checks are in
`tools/check_nonsplit_contracted_selector.py`. Together with Notes 934--938,
the local expressions transform by the same determinant-line cocycle, so
they define one ideal-valued adelic section after the fixed cofactor twist.
The remaining task is now the final Arakelov degree inequality and the
Ax--Schanuel exceptional-arc exit, with every transition cost entered in the
ledger.
