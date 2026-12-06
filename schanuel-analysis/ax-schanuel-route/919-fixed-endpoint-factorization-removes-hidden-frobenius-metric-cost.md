# Fixed endpoint factorization removes hidden Frobenius metric cost

## Status

THEOREM for the quotient-metric stability statement; REDUCTION for the
factorization supplied by the marked Padé companion; TARGET for its uniform
global grid descent.

## 1. Fixed-frame factorization

Let \(K_L\) be the marked algebraic cokernel frame of Note 845. The frame,
its adjugate boundary row, and the cofactor/Hasse transitions depend on L but
not on the Frobenius depth T. Note 844 identifies two consecutive returned
boundary differences with the Airy companion power. Thus, after restricting
to the Airy quotient, the returned matrix has the form

    M_(L,T) = U_L C^T V_L,                              (1.1)

where U_L and V_L are fixed integral/rational gauges for the chosen grid
point and \(C\) is the two by two companion matrix. Any fixed endpoint unit
from Note 876 is absorbed into U_L or V_L.

The critical point is that no factor depending on T is hidden in U_L,V_L.
All T-dependence is in the intrinsic companion power \(C^T\).

## 2. Quotient metric stability

For an invertible complex two by two matrix M define the intrinsic Fitting
quotient metric

    q(M) = |det(M)| / ||M||_F.                           (2.1)

This is the determinant metric divided by the norm of the first Fitting
generators, and is equivalent to the smallest singular value up to
\(\sqrt 2\).

For fixed invertible U,V, singular-value inequalities give

    (smin(U)smin(V)/sqrt(2)) q(M)
      <= q(UMV)
      <= sqrt(2)||U||_2||V||_2 q(M).                    (2.2)

Therefore

    |log q(UMV)-log q(M)|
      <= O(1)+log cond(U)+log cond(V).                  (2.3)

Applying (2.3) to (1.1) shows that the metric difference between the
algebraic returned frame and the intrinsic companion quotient is independent
of T.

The inequality is checked numerically in
tools/check_fitting_quotient_metric_stability.py; its proof is the standard
two-sided singular-value bound.

## 3. Height size of the fixed transition

Notes 842, 845, 885, and 917 give

    log cond(U_L)+log cond(V_L) = O_m(L log L)             (3.1)

after the fixed cofactor divisor is twisted away. Combining (2.3) and (3.1)
gives a total metric transition of Padé scale, with no T-linear term.

Taking T=L(log L)^2 therefore yields

    metric transition / T -> 0,

while the intrinsic quotient contributes \(T\log(q)/6+O(\log T)\).

## 4. Remaining global equality

The remaining task is no longer a metric estimate. It is to prove globally
that the same fixed endpoint gauges U_L,V_L work on the full congruence grid
and that the selected Plücker packet is the boundary row of this factorized
return matrix. Once that equality is established, the intrinsic metric
strictness from Note 918 is unconditional for the constructed packet.
