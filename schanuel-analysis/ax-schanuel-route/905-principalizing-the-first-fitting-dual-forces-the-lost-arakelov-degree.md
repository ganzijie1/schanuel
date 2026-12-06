# Principalizing the first Fitting dual forces the lost Arakelov degree

## Status

- **THEOREM (rank-one arithmetic model):** a scalar trivialization of
  (J_T^{-1}) necessarily pays its positive finite divisor in the
  archimedean product formula.
- **BARRIER:** changing the source/boundary frame cannot remove this cost;
  the quotient metric is a line-bundle degree, not a missing matrix pivot.
- **REDUCTION:** the current route must either supply a genuinely geometric
  trivialization or use the positive metrized quotient line directly in an
  exceptional-intersection argument.

## 1. Model calculation

Take `A=Z` and a diagonal companion model

  `M_T=diag(p^a_T,p^b_T)`,  `a_T=T/3`,  `b_T=2T/3`.

Then `J_T=(p^a_T)`, `D_T=(p^(a_T+b_T))`, and

  `Q_T=D_T J_T^(-1)=(p^b_T)`.

A scalar `ell_T` in `J_T^(-1)` with selected finite order
`v_p(ell_T)=-a_T` has archimedean product at least `p^a_T`, by the
ordinary product formula. Multiplying `ell_T` with the determinant section
therefore restores the first-layer degree. No integral row operation changes
this equality.

## 2. Arakelov interpretation

The intrinsic quotient norm of `Q_T` is the smallest-singular-value norm,
of complex size `q^(T/2+O(log T))`, while its selected finite order is
`2T/3+O(1)`. Their difference is the positive metrized-line degree

  `deg_hat(Q_T)= (1/6) T log q + O(log T)`.

Principalizing `J_T`, or selecting a scalar generator of `Q_T`, transfers this
degree into the selector height. The source-kernel correction of Notes
901--902 does not affect this line-bundle degree.

## 3. Consequence for the proof strategy

The ideal-valued receiver cannot yield a contradiction from the ordinary
product formula alone. A successful completion needs one of two genuinely
new inputs:

1. a geometric trivialization identifying the quotient line with the Padé
   determinant line while preserving the quotient metric; or
2. an arithmetic exceptional-intersection theorem saying that a sequence of
   sections of positive degree, with the prescribed finite divisor and
   Padé-small complex jet, forces a nonconstant residual arc.

The second option is closer to the Ax--Schanuel route: the positive degree is
then converted into excess intersection rather than incorrectly declared an
impossible scalar product-formula inequality.

## 4. Exact next target

Construct an adelic slope/zero theorem for the filtered line
`Q_T tensor L_L` whose positive degree is `T/6 log q-O(L log L)`, and prove
that its Padé-small section has an archimedean zero in the residual circuit.
The Ax--Schanuel dimension estimate would then contradict the minimal
defect-one circuit without principalizing `J_T`.

