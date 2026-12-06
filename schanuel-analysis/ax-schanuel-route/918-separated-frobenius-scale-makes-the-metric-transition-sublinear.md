# A separated Frobenius scale makes the metric transition sublinear

## Status

THEOREM for the asymptotic ledger; REDUCTION for the intrinsic quotient
descent; TARGET for the final uniform transition construction.

## 1. The two scales

Fix the Padé/Hermite depth L and construct the algebraic cokernel framing,
Plücker packet, and cofactor grid section. Notes 842, 845, 885, and 917 give
the total coefficient, grid, and fixed endpoint transition cost

    E_L <= A_m L log L + O_m(L).                          (1.1)

This cost is independent of the Frobenius iteration depth T, provided the
return is measured by the intrinsic Fitting quotient metric of Note 848 and
not by a scalar generator of its fractional ideal.

Choose the independent scale

    T = floor(L (log L)^2).                               (1.2)

Then

    E_L/T -> 0.                                           (1.3)

The exact asymptotic check is in
tools/check_separated_scale_metric_ledger.py.

## 2. Airy margin dominates every fixed-L transition

The intrinsic companion quotient has finite order

    (2/3) T log q + O(log T)

and archimedean quotient metric weight

    (1/2) T log q + O(log T).

Therefore its positive Arakelov difference is

    (1/6) T log q + O(log T).                             (2.1)

Subtracting the full fixed-L transition budget (1.1) gives

    (1/6) T log q - E_L - o(T)
       = (1/6) T log q - o(T),                            (2.2)

which is positive for all sufficiently large L.

This removes the need to prove an exceptionally small constant in the
comparison gauge. The only requirement is that the gauge cost be fixed-L
Padé scale and that the intrinsic quotient metric carry all T-dependence.

## 3. Why scalar principalization is still forbidden

The conclusion uses the ideal-valued quotient metric

    Q_T = det(C^T) Fitt_1(C^T)^(-1)

from Note 848. A scalar generator of Q_T can have height proportional to T
and would reinsert the lost T/6 through the product formula. The separated
scale argument is valid only for the determinant/Fitting quotient itself,
with the endpoint transition supplied by the fixed-L algebraic framing.

## 4. Remaining global construction

The remaining theorem is now sharply quantitative:

1. spread the algebraic complex Sigma_L -> beta_L over the cofactor-etale
   chart;
2. identify its boundary Plücker packet with the same endpoint transition
   used by the intrinsic quotient metric;
3. prove the transition has cost (1.1), with no hidden T-dependent scalar;
4. apply the two-radius/Taylor small-jet estimate to the resulting
   algebraic section.

Under these four statements, (2.2) supplies the strict product-formula
surplus required by the Ax--Schanuel exceptional-intersection exit.
