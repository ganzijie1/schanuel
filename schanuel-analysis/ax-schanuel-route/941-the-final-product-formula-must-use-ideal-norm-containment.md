# The final product formula must use ideal-norm containment

Status: CORRECTION to the sign error in Note 930, followed by a further
BARRIER: ideal-norm containment applies to ordinary absolute values of an
actual scalar, whereas the available T/2 bound is only an intrinsic quotient
metric. Note 942 isolates the missing denominator-absorption theorem.

Further correction: equation (1.1) is valid for a scalar lying in the
integral ideal, but Note 940 constructs only a section of the corresponding
metrized quotient line. Replacing its quotient norm by the ordinary norm of
a scalar is an unjustified principalization. Thus the weighted 1/6 ledger is
a target, not yet a contradiction.

The slope inequality for a nonzero morphism of metrized lines was written in
the wrong direction in Note 930. An integral morphism from a lower-degree
line to a higher-degree line is not contradictory. The valid final argument
uses the integral ideal in which the explicit section lies.

Let

    A_(L,T) = D_T J_T^(-1) I_L.

This is an integral ideal: locally, if the two Smith exponents are a_v<=b_v,
then v(D_T J_T^(-1))=b_v>=0, and I_L is integral after the fixed twist. If
the contracted selector sigma_(L,T) from Note 940 is nonzero, then

    (sigma_(L,T)) subset A_(L,T).

Consequently absolute ideal norms satisfy

    |N_K/Q(sigma_(L,T))| >= N_K/Q(A_(L,T)).       (1.1)

This is the correct product-formula inequality; it does not principalize
J_T.

For K=Q(zeta_p), the prime above p is unique and totally ramified. Hence its
local Airy exponent carries the full field-degree weight d=[K:Q]. With
q=p^f, the high quotient contributes

    d (2/3) T log q - O(L log L)

to log N(A_(L,T)). Purity bounds the sum over all d complex embeddings by

    d (1/2) T log q + O(L log L + log T).

Their difference is

    d (1/6) T log q - O(L log L + log T).          (1.2)

At T=L(log L)^2 this is positive for large L, contradicting (1.1). The
weighted calculation is checked in
`tools/check_weighted_ideal_norm_ledger.py`.

Thus the final contradiction is valid for a nonzero contracted ideal-valued
section, but for the ideal-containment reason above, not the morphism-degree
inequality previously stated. A complete Schanuel conclusion still requires
checking that the Airy moving-parameter construction covers every branch of
the minimal defect-one circuit reduction; the constant-additive branch was
left to the theta/Kummer alternative in Note 805.
