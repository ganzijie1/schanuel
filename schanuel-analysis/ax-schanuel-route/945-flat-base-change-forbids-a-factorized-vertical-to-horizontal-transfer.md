# Flat base change forbids a factorized vertical-to-horizontal transfer

Status: THEOREM and architectural BARRIER.

Fitting ideals commute with arbitrary base change. Let R be an integral
arithmetic circuit ring and let H be a finite presented R-module. If its
relevant Fitting equation factors as

    p^(b_T) mu_L,

then after complex base change R -> R tensor C the prime p is a unit and

    (p^(b_T) mu_L) R_C = (mu_L) R_C.

The horizontal multiplicity is independent of T. A module supported only on
the vertical divisor (p) vanishes completely after complex base change.
Consequently no flat comparison theorem can turn a factorized vertical
Airy length into unbounded complex m-adic length.

The elementary characteristic-zero calculation is checked in
`tools/check_vertical_factor_base_change_no_go.py`.

This identifies the necessary redesign. The Frobenius depth must enter a
nonfactorizable presentation depending on the horizontal residual parameter
mu before taking Fitting ideals. A viable target has the form

    B_T(mu) = bordered companion/interpolation matrix,

such that:

1. its selected p-adic filtered quotient retains the 2T/3 Airy layer;
2. after complex base change, a normalized minor of B_T(mu) has increasing
   mu-adic order rather than merely a scalar p-power factor;
3. the normalized minors are compatible under truncation in the completed
   circuit ring; and
4. the presentation remains primitive, so the horizontal order is not paid
   back by a determinant denominator.

The current block A_T X_L factorizes its determinant as
det(C^T) det(X_L), so it cannot satisfy item 2. Multilevel theta lifting or
an interpolation determinant is useful only if it creates this genuinely
mixed mu-dependent companion, not if it is attached as an external block.
