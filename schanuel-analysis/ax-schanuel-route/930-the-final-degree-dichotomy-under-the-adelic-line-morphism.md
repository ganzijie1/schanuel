# The final degree dichotomy under the adelic line-morphism target

## Status -- corrected by Note 941

The morphism-degree inequality used below has the wrong direction. The
separated-scale calculation remains useful, but the valid contradiction is
the ideal-norm containment argument of Note 941.

## Former status

REDUCTION. The statement below is a complete final implication from the
already verified Padé/Airy estimates to the Schanuel contradiction, conditional
only on the explicit adelic line morphism of Note 923.

## 1. Quantitative inputs

For the saturated Plucker packet at a bounded-conjugate grid point, Notes 842
and 927 give, for any fixed theta in (0,1),

    log ||G_L||_infty
       <= -(2-theta) L log L + O_m(L).                    (1.1)

Notes 917, 920, and 926 bound all coefficient, grid, endpoint, and overlap
transitions by

    E_L <= A_m L log L + O_m(L).                          (1.2)

The framed companion/quotient calculation of Notes 848 and 929 gives

    deg_hat(Q_T) - deg_hat(I_L^sat)
       >= (T/6) log q - O(log T) - E_L.                  (1.3)

The exact algebraic packet is nonzero after the bounded-shift choice of Note
927.

## 2. Separated scale

Choose

    T = floor(L (log L)^2).                               (2.1)

Then (1.1)--(1.3) imply

    (T/6) log q
      - E_L
      + (2-theta)L log L
      - O(log T)
      = (T/6) log q - o(T),                               (2.2)

which is positive for all sufficiently large L.

The ledger is checked symbolically in
tools/check_final_degree_ledger.py.

## 3. The adelic line-morphism implication

Assume the local pullbacks of Note 925 glue to a nonzero adelic line
morphism

    phi_(L,T):(I_L^sat)^(-1) -> Q_T

whose complex operator norm is bounded by the packet norm in (1.1) times
the fixed transition cost (1.2), and whose finite maps are integral.
The following claimed application of the Arakelov degree inequality is
incorrect (the inequality direction is reversed):

    deg_hat(Q_T)-deg_hat(I_L^sat)
       <= - sum_sigma n_sigma log ||phi_(L,T)||_sigma.

The left side is (1.3), while the right side is bounded by the Padé-small
quantity from (1.1) and the transition cost. Equation (2.2) violates this
inequality. Hence the nonzero morphism cannot exist.

The conclusion of the preceding paragraph must not be used. Note 941 proves
the replacement: the explicit contracted section lies in the integral ideal
D_T J_T^(-1) I_L, whose absolute norm is a lower bound for the norm of every
nonzero element. The archimedean upper bound is smaller by the weighted
one-sixth margin.

## 4. Ax--Schanuel exceptional branch

The only alternative is that every bounded-shift packet map vanishes on the
selected etale chart for infinitely many L. By the directional polynomial
argument of Note 927, the saturated Plucker ideal then defines a positive
dimensional formal support through the selected exponential locus. Its
normalization gives an analytic residual arc.

The Ax--Schanuel dimension theorem places that arc in the weakly-special
closure of the circuit. Minimal defect-one choice and the lower-arity
induction exclude this closure. Thus the all-zero alternative is the
exceptional-intersection branch, while the nonzero alternative is the
degree contradiction.

## 5. Exact remaining theorem

The complete Schanuel proof is therefore reduced to one statement:

> The explicit boundary pullback of Note 925, with the cofactor overlap
> cocycle of Note 926 and the framed adjugate row of Note 929, glues to the
> adelic line morphism of Note 923 with integral finite maps.

All numerical asymptotics, nonvanishing selection, local Fitting slopes,
metric stability, and the final degree inequality are already checked
conditionally on this chain-map gluing.
