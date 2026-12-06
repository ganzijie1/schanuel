# Diagonal Pade halves the torus cost, but additive clearing restores the boundary

## 1. Twice the contact for half the denominator degree

The Taylor substitution in Note 1411 is not optimal.  Define the scaled
diagonal Pade polynomials

\[
 \widetilde P_m(z)=
   \sum_{k=0}^m{(2m-k)!\over(m-k)!k!}z^k,
 \qquad
 \widetilde Q_m(z)=\widetilde P_m(-z).                  \tag{1.1}
\]

They have integral coefficients and

\[
 \widetilde Q_m(z)e^z-\widetilde P_m(z)
                         =O(z^{2m+1}),                  \tag{1.2}
\]

with a nonzero coefficient at order `2m+1`.  Thus a denominator of degree
`m` matches twice as many exponential Taylor coefficients.

At `z=1/Q_0`, put

\[
 A_m=Q_0^m\widetilde P_m(1/Q_0),\qquad
 B_m=Q_0^m\widetilde Q_m(1/Q_0).                        \tag{1.3}
\]

Both are integers, of logarithmic size `O(m log Q_0+m log m)`, and

\[
                         B_me^{1/Q_0}-A_m
                         =O_m(Q_0^{-(m+1)}).             \tag{1.4}
\]

This is the basic arithmetic gain absent from Taylor truncation.

## 2. The partial torus-degree threshold

Let a displaced auxiliary be a polynomial in the approximated torus
coordinate `u` of degree `delta`, and suppose its true-leaf vanishing is
preserved through order `2m+1`.  Substituting `u=A_m/B_m` and clearing the
necessary denominator `B_m^delta` turns a first-order perturbation in `u`
into the scale

\[
 B_m^{\delta-1}(B_me^{1/Q_0}-A_m)
       =O_m\left(Q_0^{(\delta-2)m-1}\right).             \tag{2.1}
\]

Therefore:

* `delta=1` leaves exponential-in-`m` decay `Q_0^(-m-1)`;
* `delta=2` leaves only `Q_0^(-1)`, with no growing Padé exponent;
* `delta>2` loses smallness before coefficient-height costs are included.

The useful invariant is the **effective character width** after factoring
one common Laurent character.  Width one means affine dependence on the
remaining torus coordinate and pays one Padé denominator.

This is only the torus part of the ledger.  If the displaced polynomial
has additive degree `a`, substituting `z=1/Q_0` and making its coefficients
integral costs a further `a log Q_0`.  The complete rational-substitution
exponent is therefore

\[
                         a+(\delta-2)m-1.                \tag{2.2}
\]

Growing decay requires `a<(2-delta)m+1`.  In particular, torus degree one
is necessary for this Padé mechanism, but is not sufficient.

## 3. The contact-dimension bound closes the apparent gain

For a polynomial affine in `u` and of additive degree at most `a`, the
space of possible functions has dimension `2(a+1)`.  Hence a nonzero
restriction to `u=e^z` has order at most `2a+1`.  To preserve a contact
order `r` with a diagonal `[m/m]` approximant one needs

\[
                         2m+1\ge r,
 \qquad a\ge {r-1\over2}.                               \tag{3.1}
\]

At maximal contact this forces `a>=m`.  Substitution in (2.2) with
`delta=1` then leaves at best exponent `-1`: only `Q_0^(-1)`, not a decay
growing with `m`.

The exact family

\[
 H_m(q;z,u)=q_y\bigl(u-E_{2m}(z)\bigr),                 \tag{3.2}
\]

has true-leaf order `2m+1` but additive degree `2m`.  After both the Padé
denominator and the additive rational substitution are cleared, the
apparent torus gain is more than spent.  At the optimal degree boundary,
the Padé form

\[
                         q_y\bigl(\widetilde Q_m(z)u-
                         \widetilde P_m(z)\bigr)         \tag{3.3}
\]

has additive degree `m` and contact `2m+1`; its full rational ledger is the
borderline `Q_0^(-1)`.  Substituting the same approximant makes it zero,
while a distinct nearby algebraic displacement cannot obtain an
`m`-growing exponent from this one section.

## 4. The remaining structural target

The Padé calculation still improves the transverse approximation cost, but
it does not by itself produce a useful integral small value.  Note 1407
shows that its Pluecker coordinates can mix several torus weights, and a
generic degree-`D` source may have effective character width growing with
`D`.  Applying (2.1) separately would then fail.

Moreover a single polynomial-exponential block with only two adjacent
frequencies and additive polynomial degree `A` has dimension `2(A+1)`;
its nonzero order at the origin is at most `2A+1`.  Thus width one alone
provides at most the factor-two contact already consumed by additive
denominator clearing.  The desired superlinear order requires an exterior
construction that shares one Padé denominator across many rows or cancels
the additive denominators primitively.

The precise next target is consequently:

\[
 \boxed{\text{a primitive bordered determinant with superlinear contact
 and total effective Pad\'e denominator exponent }o(T).}               \tag{4.1}
\]

The first concrete case to test is whether the cofactor/Ferrers determinant
has a common-character factor and a residual matrix affine in one torus
coordinate, so that the determinant denominator is paid once rather than
once per column.

## 5. Verification

`tools/check-diagonal-pade-displacement.py` verifies (1.2) with exact
rational arithmetic, integrality of (1.3), nonvanishing of the first error
coefficient, the partial torus exponents, and the restored full exponents
after additive clearing.
