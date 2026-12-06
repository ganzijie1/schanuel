# The scaled global cubic phase identifies the complex circuit line with the Dwork family

## Status

- **THEOREM:** one algebraic exponential connection over a number field has
  boundary exactly `y exp(-x)` at the complex place and is the standard
  integral cubic Dwork family at the chosen finite place.
- **THEOREM:** the former `pi` mismatch is only the fixed coordinate change
  `x=-pi a`; its comparison cost is one fixed ramified factor per channel,
  not a loss growing with the Frobenius level.
- **THEOREM:** the constant term needed to normalize the marked boundary is
  invisible to Dwork's splitting function for odd `p`.
- **REDUCTION:** the complex Hermite jets and the local Airy Krylov block now
  act on the same algebraic boundary connection.  The remaining gate is the
  global determinant/Fitting placement and its complete height ledger.

## 1. One phase at both places

Fix an odd prime `p!=3`, an algebraic number `pi` satisfying

\[
 \pi^{p-1}=-p,                                             \tag{1.1}
\]

and a number field containing `pi`.  Define

\[
 \boxed{
 \Psi_x(z)=\pi(z^3-1)-xz
 =\pi(z^3-1+az),\qquad a=-x/\pi.
 }                                                           \tag{1.2}
\]

At the marked section `z=1`,

\[
 \Psi_x(1)=-x.                                             \tag{1.3}
\]

Thus at every complex embedding the marked horizontal coefficient is

\[
 y\exp(\Psi_x(1))=y\exp(-x),                               \tag{1.4}
\]

and its connection row is exactly

\[
 d\log y-dx.                                               \tag{1.5}
\]

This is the original circuit line, with no rescaling of the exponential
coordinate.

At the selected `p`-adic place, write the same phase in the second form of
(1.2).  It is Dwork's cubic polynomial `z^3+az`, plus the constant `-1`.
The splitting factor of a constant `c` is

\[
 \exp(\pi(c-c^p)).                                         \tag{1.6}
\]

For `c=-1` and odd `p`, this equals one.  Hence the cochain Frobenius,
primitive Airy quotient, and marked relative cone are exactly those of Notes
802--808 after the algebraic base change `a=-x/pi`.

## 2. Relative reduction and the precise comparison factor

Using ordinary relative forms, the vertical differential of (1.2) gives
the marked relation

\[
 (3\pi z^2-x)\,dz+e_0=0.                                  \tag{2.1}
\]

With `e_1=dz`, `e_2=z dz`, the base operator is
`partial_x-z`.  Therefore

\[
 \nabla_xe_1=-e_2\,dx,
 \qquad
 \nabla_xe_2=
 \left(-{x\over3\pi}e_1+{1\over3\pi}e_0\right)dx.         \tag{2.2}
\]

The return defect is now `1/(3pi)`.  In the integral Dwork parameter `a`,
the same defect is the unit `-1/3 da` of Note 803, because

\[
 dx=-\pi\,da.                                              \tag{2.3}
\]

Thus the comparison costs exactly one power of the ramified uniformizer
per returned channel.  Its normalized `p`-adic size is

\[
 v_p(\pi)=1/(p-1).                                         \tag{2.4}
\]

It is independent of the Frobenius level `N` and the Hermite order at each
individual channel.

## 3. Compatibility with the pinned algebraic grid

To keep `a=-x/pi` integral and inside the good disk of Note 806, impose

\[
 x\equiv-\pi a_0\pmod{\pi\mathfrak p_v^m}.                 \tag{3.1}
\]

This is one fixed affine congruence coset in the number field lattice.
Note 805's argument applies verbatim: simultaneous archimedean approximation
remains `O(1/Q)`, height remains `O(log Q)`, and the adjacent displacement
is chosen in the same fixed ideal.  Therefore the exact circuit phase can
be pinned to the cyclic Airy disk without a leading height penalty.

## 4. The comparison cost is lower order than the second Smith layer

For a Ferrers carrier of size `M`, the coordinate change (2.3) contributes
at worst

\[
 {M\over p-1}                                              \tag{4.1}
\]

to the normalized local valuation ledger, plus fixed field/discriminant
terms of order `O(M)`.  Note 808 supplies `M` copies of the second Airy
layer, of size

\[
 {2MN\over3}+O(M).                                         \tag{4.2}
\]

For fixed `p` and `N` tending to infinity, (4.1) is strictly lower order
than (4.2).  The normalization mismatch therefore cannot consume the
multilevel gain.  It must still be written in the final height inequality;
it is not declared a unit.

## 5. Algebraic jet comparison

The connection `d+dPsi_x` and the marked mapping cone are algebraic over
the chosen number field.  Boundary restriction is an algebraic morphism of
connections to the rank-one circuit line (1.5).  Applying the finite Hasse
jet functor gives, for every `T`, an algebraic map to the same jet module on
which the Hermite interpolation determinant is built.

After completion at the chosen finite place and the coordinate change
(2.3), this map is the relative Dwork jet map factorized in Note 808.  At a
complex embedding, its boundary horizontal section is (1.4), so the usual
Hermite--Pade smallness estimates apply to the original residual
`y-exp(x)`.

This closes the object-level comparison: both sides are realizations of the
same algebraic exponential connection.  It does not by itself prove that a
particular global square minor uses the second Fitting quotient rather than
the balanced total determinant.

## 6. Remaining determinant gate

One must now choose the global Hermite columns and quotient rows so that:

1. the first Airy Smith layer is saturated as an already charged Fitting
   divisor;
2. the selected minor contains the second layer of Notes 806--808;
3. the Ferrers multiplicity `M`, Frobenius level `N`, and Hermite order `T`
   satisfy the full archimedean/height inequality; and
4. the resulting algebraic determinant is nonzero in the selected circuit
   conormal quotient.

Note 807 supplies nonvanishing and sign once this allocation is made.  The
remaining issue is numerical allocation and the product-formula ledger, not
the `pi` comparison or existence of a common coefficient object.

## 7. Verdict

`PROVED`: the complex same-circuit boundary and the finite-place marked
Airy crystal are two realizations of the single scaled phase (1.2).

`PROVED`: the exact comparison loss is fixed per channel and asymptotically
smaller than the second Airy Smith layer.

`OPEN`: isolate that second layer in a global nonzero Hermite/Fitting minor
with a strict final height margin.
