# Ax--Schanuel route: the exact bridge still required

## 1. What the geometric reduction already gives

Let `a=(a_1,...,a_n)` be a counterexample of minimal arity and let
`V=Zcl_Qbar(a,exp(a))` in `G_a^n x G_m^n`.  The positive-dimensional part of
`V intersect Gamma_n` is ruled out by ordinary Ax--Schanuel together with the
minimality induction: every analytic component through the counterexample
would force `dim V >= n+dim A`, while a counterexample has `dim V<n`.

Thus the remaining object is an isolated point of an exponential graph inside
its own low-dimensional algebraic locus.  This is not yet Schanuel: Ax--
Schanuel is a generic/functional inequality and does not prevent a
transcendence-degree drop at one arithmetic fibre.

## 2. The bridge target

For a square system `P=(P_1,...,P_m)` over `Qbar` in
`Qbar[X,Y^{+-1}]`, put

\[
 \Phi_P(x)=P(x,\exp x),\qquad
 J_P(x)=\left(\partial_{X_j}P_i+Y_j\partial_{Y_j}P_i\right)_{i,j}.
\]

The exact missing statement is:

> **Arithmetic isolated-fibre bridge.** If `c` is a `Q`-linearly independent
> simple zero of `Phi_P`, then
> `trdeg_Q Q(c,exp(c)) >= m`.

By Khovanskii compression and minimal-counterexample reduction, this bridge is
equivalent to Schanuel.  Consequently, proving only the positive-dimensional
Ax--Schanuel estimate cannot complete the conjecture.

## 3. Where the stable-boundary calculation can enter

The finite Toeplitz/Ferrers determinant can be useful only after an arithmetic
specialization layer is added.  The intended chain is:

1. use a bounded-complexity packet of local inverse branches of `Phi_P`;
2. form a Hermite/Ferrers interpolation determinant whose vanishing follows
   from a hypothetical defect `trdeg<n`;
3. use the corrected stable-boundary factorization to show the determinant has
   a nonzero leading coefficient and quantify its order of vanishing;
4. take an arithmetic norm/resultant over the coefficient field;
5. obtain a product-formula lower bound contradicting the analytic upper bound.

The current work proves only finite algebraic pieces of step 3.  In
particular, the `s=5` finite-field obstruction and the uncorrected-packet
relations show that the natural terminal coordinate and naive two-attachment
continuant are not all-order inputs.  The required arithmetic norm cannot be
defined until the corrected packet lifts and their all-order nonvanishing are
established.

## 4. Non-negotiable audit conditions

Any claimed completion of the bridge must exhibit all four items explicitly:

* a finite branch packet (or a truncation theorem) at the specified algebraic
  fibre;
* an exact nonzero stable-boundary minor for the corrected packet, not merely
  a generic-symbol calculation;
* an arithmetic norm/resultant in a fixed number field;
* lower and upper bounds whose constants are uniform in the interpolation
  order.

Without the first or third item, Ax--Schanuel remains a functional theorem and
does not imply the desired pointwise arithmetic inequality.

