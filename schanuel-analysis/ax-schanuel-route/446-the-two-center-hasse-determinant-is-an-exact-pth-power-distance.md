# The two-center Hasse determinant is an exact p-th-power distance

## Status

`THEOREM` for the exact determinant.  `REDUCTION` of the Cartier
cross-symbol to arithmetic approximation of the selected center.

## 1. Exact confluent determinant

Let \(z,w\) lie in a characteristic-zero field and use the columns

\[
 1,T,\ldots,T^p.
\]

Take the first \(p\) rows to be Hasse derivatives
\(D^{[r]}|_{T=z}\), for \(0\le r<p\), and take the last row to be
evaluation at \(T=w\).  Denote the resulting \((p+1)\)-square matrix by
\(M_p(z,w)\).

`THEOREM.`

\[
 \det M_p(z,w)=(w-z)^p.
\]

The minor on \(1,T,\ldots,T^{p-1}\) is unitriangular with determinant
one.  The exact kernel of the first \(p\) rows is the coefficient vector
of \((T-z)^p\).  The bordered-matrix formula of Note 445 therefore
identifies the determinant with its last-row evaluation, namely
\((w-z)^p\).

This is stronger than the characteristic-\(p\) statement
\(w^p-z^p=(w-z)^p\): it is an exact characteristic-zero identity and
already includes all binomial correction terms.

## 2. Finite gain and complex contraction are the same scalar

If \(z,w\) are integral algebraic points and \(w\equiv z\pmod{\mathfrak p}\),
then

\[
 v_{\mathfrak p}(\det M_p(z,w))
 =p\,v_{\mathfrak p}(w-z).
\]

At a complex embedding where \(|w-z|<1\), the same determinant has
contraction

\[
 \log|\det M_p(z,w)|=p\log|w-z|.
\]

Thus the most elementary truncated-Cartier block does not have separate
finite and infinite mechanisms: both are powers of one two-center
distance.  For algebraic \(z,w\), the product formula and the height of
\(w-z\) account for the complete ledger.

## 3. Interface with the circuit point

Take \(z\) to be an algebraic specialization of the moving cofactor
coordinate and \(w=t_*\) its value at the selected exponential circuit
point.  Then \((t_*-z)^p\) can be analytically small, but it is no longer
an algebraic determinant and has no number-field product-formula lower
bound.  Replacing \(t_*\) by an algebraic \(w\) restores arithmeticity but
loses the exact selected-sheet collision unless one can approximate the
two simultaneously.

`REDUCTION.` In the rank-one Cartier-kernel model, the two-center slope
problem of Note 444 is exactly the problem of constructing algebraic
centers \(w\) that:

1. satisfy enough finite congruences \(w\equiv z\pmod{\mathfrak p}\);
2. approach the selected transcendental coordinate at the required
   complex rate;
3. have height below the total finite plus analytic gain; and
4. preserve the nonzero second-fundamental-form coupling.

Ordinary weak approximation supplies (1) and complex approximation
separately, but its height cost is precisely what the determinant ledger
must beat.  Hence this identity turns the proposed two-center slope
theorem into a quantitative adelic approximation statement rather than
an abstract formal-leaf question.

