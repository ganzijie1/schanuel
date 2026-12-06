# The small birth minors are Bernstein-sign-regular, but the Ferrers theorems do not yet apply

## 1. The missing implication

For the logarithmic border presentation of Notes 1348--1349, injectivity of
the first jet proves only the local statement at `lambda=0`.  It does not
imply that the same presentation has full column rank at `lambda=1`.

This failure already occurs inside the exact `L=1` matrix.  Selecting the
active rows `(3,2)` and `(4,1)` gives the maximal minor

\[
                 D_{\rm bad}(\lambda)
                 ={\lambda^2(1-\lambda)\over2}.                 \tag{1.1}
\]

Its coefficient of `lambda^2` is nonzero, so it certifies the first-jet
rank, but `D_bad(1)=0`.  Thus no argument using only the lowest nonzero
Taylor coefficient can cross from zero to one.

## 2. A sufficient no-cancellation lemma

Write the Bernstein basis of degree `n` on `[0,1]` as

\[
 B_{j,n}(\lambda)={n\choose j}\lambda^j(1-\lambda)^{n-j}.
\]

Suppose a selected maximal minor has the form

\[
 D(\lambda)=\lambda^d\sum_{j=0}^n b_jB_{j,n}(\lambda),          \tag{2.1}
\]

where all `b_j` are strictly positive, or all are strictly negative.  Then

\[
                    D(\lambda)\ne0\qquad(0<\lambda\le1).        \tag{2.2}
\]

Indeed, the Bernstein basis is nonnegative on `[0,1]` and sums to one.
Consequently the sum in (2.1) lies between the smallest and largest
Bernstein coefficients and has their common strict sign.  This is the
precise sign-regular substitute needed beyond the local Fitting lemma.

If `P(lambda)=sum_{j=0}^n a_j lambda^j`, its Bernstein coefficients are

\[
 b_k=\sum_{j=0}^k { {k\choose j}\over {n\choose j}}a_j.
                                                                    \tag{2.3}
\]

Thus the condition is an exact rational calculation; it is not a numerical
root-location test.

## 3. Exact small birth minors

The actual quotient-pivot birth labels selected by the checker give the
following exact results over `Q`.

For `L=1`, the `X` birth rows are `(4,1),(4,3)` and

\[
 D_{1,X}(\lambda)={\lambda^2(6\lambda-7)\over12}.
\]

After dividing by `lambda^2`, its degree-one Bernstein coefficients are

\[
                         -{7\over12},\ -{1\over12}.              \tag{3.1}
\]

The reflected `Y` minor is its negative, so its coefficients are
`7/12,1/12`.  Hence both minors are nonzero throughout `(0,1]`; in
particular their values at one are `-1/12` and `1/12`.

For `L=2`, the `X` birth row is `(5,3)` and

\[
 D_{2,X}(\lambda)
 =-{2\lambda(68\lambda^2-102\lambda-13)\over177}.
\]

After dividing by `lambda`, its degree-two Bernstein coefficients are

\[
                   {26\over177},\ {128\over177},\ {94\over177}. \tag{3.2}
\]

Again the reflected `Y` coefficients have the opposite common sign.  The
values at one are respectively `94/177` and `-94/177`.

Therefore the local-to-global passage is proved exactly for the selected
birth minors at `L=1,2`.  It is not yet an all-`L` theorem.

## 4. Why Notes 1290--1292 cannot yet be invoked

Note 1290 proves nonvanishing for the **first consecutive Taylor
functionals** on a Ferrers log-power family.  Note 1292 proves a product
Stirling determinant when the row and column labels are the **same finite
lower set**, or when old and enlarged systems form a nested pair of lower
sets.

The birth labels above are obtained only after projecting away old rows and
taking quotient pivots.  They do not literally have either required form:

* already for `L=1`, `(4,1),(4,3)` are not consecutive Taylor labels and
  are not a lower set in the displayed `(q,n)` product order;
* the conversion of a row label `(q,n)` into the two Stirling derivative
  indices depends on the source face `(i,j)`, so no column-independent
  order-ideal identification has been established;
* row reduction can change signs and mix depths.  A nonzero Ferrers
  determinant before this projection does not by itself control the sign
  of the quotient birth determinant.

Thus Notes 1290--1292 remain valid algebraic engines, but their application
here is conditional on the still missing **filtered realization / critical
wedge identification**.  That map must be triangular with controlled
nonzero diagonal (and, for the present route, enough sign control to retain
Bernstein sign-regularity).  The small birth computation does not supply
that theorem.

## 5. The correct all-level target

Let `I_L` be a canonically selected set of quotient birth rows and put

\[
 D_L(\lambda)=\det M_L(\lambda)_{I_L},\qquad d_L=\dim K_L.
\]

A sufficient global statement is:

> after removing the forced factor `lambda^{d_L}`, the Bernstein
> coefficients of `D_L` on `[0,1]` all have one strict sign.

One possible proof would factor the birth presentation into totally
positive/sign-regular Stirling or Cauchy-type matrices and triangular
projection maps whose diagonal signs are known.  Notes 1290--1292 provide
the determinant part only after the filtered realization is proved; they
do not yet provide this factorization for the actual birth labels.

The status is therefore:

* `L=1,2`: exact over `Q[lambda]`, including no cancellation on `(0,1]`;
* `L=5`: first-jet and border-rank evidence is presently modular, not an
  exact characteristic-zero Bernstein certificate;
* `L=6`: `d_6=dim ker A_6^{nt}=0`, so the no-cancellation problem is
  vacuous.  The full-rank
  minor modulo `1000003` gives characteristic-zero full column rank, but
  it refutes the earlier defect formula rather than proving the proposed
  all-level sign theorem.

The checker `tools/check-log-border-birth-bernstein-sign.py` verifies
(1.1), (3.1), and (3.2) with exact rational arithmetic.
