# Scalar denominator absorption is exactly degree-neutral

Status: BARRIER for the scalar-selector exit; REDUCTION to a positive-degree
exceptional-intersection theorem.

Work over K=Q(zeta_p), of degree d, and choose the recurrence entry u_T from
Note 922. Along the simultaneous noncancelling subsequence, purity gives

    log |N_K/Q(u_T)| = d (1/2) T log q + o(T).

At the unique prime above p, u_T has the low slope

    log N((u_T)_p) = d (1/3) T log q + o(T).

The determinant det(C^T) is supported at that prime, up to a root of unity.
Therefore the denominator ideal of det(C^T)/u_T away from p has norm

    log N(B_T) = d (1/6) T log q + o(T).             (1.1)

If a Plucker scalar g_(L,T) absorbs B_T, then

    |N_K/Q(g_(L,T))| >= N(B_T).

Thus its total archimedean height costs at least the same
d T log(q)/6+o(T) that the high quotient appeared to gain over weight 1/2.
The scalar product-formula ledger becomes equality at leading order. This is
not an artefact of a poor Bezout algorithm; it is forced by the norm of the
chosen low-slope entry.

The exact slope subtraction is checked in
`tools/check_selector_denominator_neutrality.py`.

Consequently the denominator-absorption alternative of Note 942 cannot yield
a strict contradiction on this recurrence subsequence. The surviving route
must keep D_T J_T^(-1) I_L as a positive metrized line and prove that its
Padé-small jets force a fixed positive-dimensional support or compatible
formal arc. That is an arithmetic exceptional-intersection statement, not an
ordinary scalar product-formula inequality.
