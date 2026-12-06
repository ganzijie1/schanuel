# The full-staircase cokernel framing realizes the unit diagonal packet

Status: THEOREM in every rank for the algebraic cokernel identity, primitive
finite endpoint, and complex Pade comparison; TARGET for global adelic
descent with the Katz cross-adjugate metric.

This is the all-rank matrix version of the three-channel construction in
Note 845.

## 1. Algebraic cokernel complex

Let `S,Q` be `r` by `r` matrices over a commutative algebra and suppose
`det S` is a nonzerodivisor on the chosen chart.  Define

    Sigma=[ S ; -y Q ] : A^r -> A^(2r)               (1.1)

and the `r` by `2r` cofactor framing

    beta=[ y Q adj(S), (det S) I_r ].                 (1.2)

The adjugate identity gives

    beta Sigma
      =y Q adj(S)S-(det S)yQ=0.                       (1.3)

Thus `beta` frames the rank-`r` cokernel of `Sigma` wherever `S` is
invertible.  Both maps are algebraic; no exponential coefficient occurs in
them.

## 2. Exact comparison with the complex period frame

Let

    lambda=[ y exp(-x) I_r, I_r ].                    (2.1)

Then

    lambda Sigma=y(exp(-x)S-Q)=:mathcal R.            (2.2)

Moreover

    ((det S)lambda-beta)Sigma
      =(det S) mathcal R,                              (2.3)

and, before applying `Sigma`,

    (det S)lambda-beta
      =[ y(det S)(exp(-x)I_r-QS^(-1)), 0 ].           (2.4)

Hence the algebraic cokernel frame differs from the actual complex period
frame by exactly the full square Pade remainder matrix, with no scalar
selector and only the primitive source gauge `S^(-1)`.

## 3. Primitive finite endpoint in every channel

The normalized full-staircase channels may be gauged at the finite base so
that

    S(0)=Q(0)=I_r,
    y(0)=1.                                            (3.1)

Then `det S(0)=1` and

    beta(0)=[I_r,I_r].                                (3.2)

The first block of (3.2) supplies all `r` standard diagonal extension
directions simultaneously.  Therefore the diagonal hitting packet of Note
968 is primitive at the endpoint in every rank.  No knowledge of the
highest Katz Smith vector is needed.

Combining (3.2) with Notes 967--968 shows locally that the filtered
cross-adjugate packet has coordinate ideal `J_K^2` and retains twice the
highest Katz layer, while (2.3) gives the simultaneous complex-small Pade
realization.

## 4. Remaining global theorem

Equations (1.1)--(3.2) close the all-rank local endpoint test left open in
Note 968.  They do not by themselves identify the finite and complex
realizations as one adelic filtered object over every cofactor-etale chart.
The remaining construction must:

1. descend the cokernel bundle and its `r`-channel frame through the
   primitive component permutation cocycle;
2. compose it with the filtered cross-adjugate of the Katz Gram;
3. retain the quotient ideal `J_K^(-2)` without scalar principalization; and
4. prove transition height `o(r^2)`.

The determinant-one Hasse carrier of Note 779 and the integral conjugation
pairing of Note 962 supply the two transition systems separately.  Their
compatibility in the same filtered derived complex is now the sole local-to-
global chain-map issue.

The checker `tools/check_full_staircase_cokernel_framing.py` verifies the
identities and endpoint in exact matrices through rank six.
