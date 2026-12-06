# The principal cross-Fitting factor has zero adelic degree

## Status

NO-GO THEOREM for using the factor `4S_(r,r/2)` by itself in a scalar
product-formula contradiction.  This corrects the *formal* window in Note
989: the local Smith identity is valid, but its Katz factor is principal and
has total adelic degree zero.

## 1. The same scalar at every place

Let `F` be a number field, let `r=2k`, and suppose that `K,D` are defined
over `F`.  On a chart on which the relevant determinants are nonzero, put

    C=-adj(K) D adj(K)

and

    b_(I,J)(M)=det(M[I,J])^2/det(M).

The Smith-coordinate calculation of Note 989 is an identity in `F^*`, not
merely an identity of valuations:

    b_(I,J)(C)=u_K b_(I,J)(D).                         (1.1)

For diagonal `K=diag(t^a_1,...,t^a_r)` and the bottom `k` directions,

    u_K=t^(4S),
    4S=2A-4A_bottom.                                  (1.2)

Consequently the normalized product formula gives

    sum_v n_v log|u_K|_v=0.                           (1.3)

In particular, when `F=Q` and `t=7`, the apparent finite gain
`4S log 7` is exactly paid by the ordinary real size of the same rational
factor:

    log|u_K|_infinity=4S log 7,
    log|u_K|_7       =-4S log 7.                      (1.4)

The sign changes if one writes degrees rather than logarithmic norms, but
the cancellation is invariant.

## 2. Why a quotient metric cannot keep only one side

There are only two product-formula-compatible choices.

1. Use the actual cross-adjugate coordinate `b(C)`.  Then `u_K` occurs at
   every place and contributes zero total adelic degree by (1.3).  Its real
   size cannot be replaced by the MacMahon size of `b(D)`.
2. Trivialize the line by dividing by `u_K`.  The normalized coordinate is
   `b(C)/u_K=b(D)` at every place.  This removes both the real cost and the
   `7`-adic gain.

A metric which divides by `u_K` only at infinity while retaining its
`7`-adic valuation changes the adelic line by a non-product-formula metric
of degree `4S log 7`.  That number is then an inserted metric parameter, not
an arithmetic consequence of the Katz--Pade complex.

The ideal notation

    Q_mid(K)^2 tensor C_mid(D)

does not evade this.  A global section that is represented locally by
`b(C)` has transition factor `u_K`; the covolume/quotient metric of the
fractional ideal supplies exactly the compensating archimedean term.  A
fractional ideal can avoid choosing a generator, but it cannot turn a
principal vertical divisor into positive adelic degree.

## 3. Consequence for the claimed constant window

The number

    (7/12) log 7 - ((9/4) log 3 - 3 log 2)

in Note 989 is only a **formal local-place subtraction**.  It is not yet a
product-formula margin.  After the mandatory contribution of `u_K` is
included, the `4S log 7` Katz term cancels globally.  Thus the proposed
MIDDLE CROSS-FITTING METRIC THEOREM, in the form that keeps (1.5) of Note
989 while bounding the complex norm only by (2.4), is impossible.

This does not invalidate the middle Fitting line or the cross-adjugate
identity.  It identifies what a successful replacement must add: a
counterexample-dependent **horizontal algebraic coefficient** `h_r(W)` for
which

    b(C)=u_K h_r(W),                                  (3.1)

and whose own normalized adelic ledger has strict negative total height
unless `h_r(W)=0`.  The factor `u_K` cancels out of that ledger.  Therefore
the required exponential gain must come from Padé/Hermite smallness of the
same algebraic coefficient, together with subquadratic denominators at all
other places; it cannot come from the vertical Katz divisor alone.

Equivalently, Katz slopes may still select a useful direction or force an
exceptional subspace, but they cannot be counted as a free scalar
product-formula contribution.  Their legitimate use must be vectorial
(successive minima/weighted subspace theorem) or must create an exact
horizontal vanishing relation.

The checker `tools/check_principal_cross_fitting_product_formula.py`
verifies (1.2)--(1.4) for the Katz slope sequence in arbitrary tested even
rank and verifies that quotient normalization removes the finite and
infinite contributions simultaneously.

