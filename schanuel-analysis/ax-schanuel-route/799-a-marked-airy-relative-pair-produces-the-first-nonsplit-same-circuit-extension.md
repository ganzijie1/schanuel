# A marked Airy relative pair produces the first nonsplit same-circuit extension

> **Normalization closure (Note 809).**  The `pi` mismatch left open below
> is resolved by the single global phase
> `Psi_x(z)=pi(z^3-1)-xz=pi(z^3-1+az)` with `a=-x/pi`.  Its complex marked
> boundary is exactly `y exp(-x)`, while at the chosen finite place it is the
> standard cubic Dwork family; the remaining comparison is one fixed
> ramified factor per channel.

## Status

- **POSITIVE THEOREM:** the exponential Airy connection with marked boundary
  point `z=1` has a rank-three relative de Rham module fitting into
  `0 -> E_circ -> H_rel -> H_Airy -> 0`; its boundary fibre is exactly the
  framed coefficient `y exp(-x)` and its connection row is
  `dlog(y)-dx`.
- **POSITIVE THEOREM:** the displayed extension is not split over `Qbar(x)`.
  Thus it evades the external-tensor/projection-formula failure of Note 552.
- **POSITIVE THEOREM:** a natural monomial-reduction return functional has
  horizontality defect equal to a unit on one Airy basis vector.  This is the
  first explicit controlled nonhorizontal return channel to the same circuit
  line.
- **OPEN ARITHMETIC GATE:** reconcile the Dwork `pi` normalization with the
  exact circuit row, construct the integral relative Frobenius matrix, and
  prove that the return--Frobenius commutator retains positive valuation after
  the boundary and Airy comparison factors are saturated.

## 1. The marked phase

Let `U` be a defect-one circuit chart carrying algebraic functions `x,y`,
and work over `U x A^1_z`.  Put

\[
 \phi_x(z)={z^3-1\over3}-xz.                                  \tag{1.1}
\]

Use the framed rank-one exponential connection whose formal horizontal
coefficient is

\[
 y\exp(\phi_x(z)).                                            \tag{1.2}
\]

The constant `-1/3` was inserted so that at the algebraic marked section
`i:U->{U x A^1}`, `z=1`,

\[
 y\exp(\phi_x(1))=y\exp(-x).                                  \tag{1.3}
\]

Moreover the base connection on that fibre is exactly

\[
 d\log y+d_U\phi_x(1)=d\log y-dx=:\omega.                    \tag{1.4}
\]

Thus the marked fibre is the framed circuit exponential line itself, not an
external copy with a different coefficient.

The quotient obtained by forgetting the marked point is the usual cubic
Airy exponential cohomology for the phase `z^3/3-xz`; the constant in (1.1)
does not alter its Gauss--Manin system or its intrinsic slope gap.

## 2. Relative twisted de Rham complex

Use the mapping-cone model for the pair `(A^1_z,{1})`.  With one fixed sign
convention its two-term complex is

\[
 k(x)[z]\longrightarrow k(x)[z],dz\oplus k(x)\varepsilon,
\quad
 f\longmapsto
 \left((f'+(z^2-x)f)dz,\ f(1)\varepsilon\right).             \tag{2.1}
\]

The ordinary Airy twisted de Rham `H^0` is zero.  The localization sequence
therefore gives

\[
 0\longrightarrow k(x)\varepsilon
 \longrightarrow H^1_{\rm rel}
 \longrightarrow H^1_{\rm Airy}\longrightarrow0.            \tag{2.2}
\]

Polynomial reduction in (2.1) gives the basis

\[
 e_0=\varepsilon,\qquad e_1=dz,\qquad e_2=z,dz.              \tag{2.3}
\]

Indeed the relation from `f=1` is

\[
 (z^2-x)dz+e_0=0,
 \qquad z^2dz=xe_1-e_0,                                      \tag{2.4}
\]

and the higher monomials reduce recursively.  Modulo `e_0`, (2.4) is the
standard rank-two Airy relation `z^2dz=x dz`.

## 3. Exact Gauss--Manin matrix

Remove temporarily the common Kummer scalar `dlog y`.  Differentiation in
`x` acts on the exponential twist by

\[
 D_x=\partial_x-z.                                            \tag{3.1}
\]

Equations (2.3)--(2.4) give

\[
 D_xe_0=-e_0,\qquad
 D_xe_1=-e_2,\qquad
 D_xe_2=e_0-xe_1.                                             \tag{3.2}
\]

Restoring the Kummer frame, the full base connection is

\[
 \begin{aligned}
 \nabla e_0&=(d\log y-dx)e_0,\\
 \nabla e_1&=d\log y\,e_1-dx\,e_2,\\
 \nabla e_2&=dx\,e_0-xdx\,e_1+d\log y\,e_2.
 \end{aligned}                                                \tag{3.3}
\]

The first equation proves that the subobject in (2.2) is exactly the circuit
line with row `omega`.  The last equation contains a unit off-diagonal entry

\[
 e_2\longmapsto dx\,e_0.                                     \tag{3.4}
\]

This coupling is created by the marked relative boundary.  It is absent from
the closed Airy pushforward of Note 552 and cannot be removed by projection
formula.

## 4. Algebraic nonsplitting

Again remove the common `dlog y` scalar.  Suppose (2.2) split over `k(x)`.
An invariant complement could be written

\[
 v_1=e_1+u_1(x)e_0,\qquad v_2=e_2+u_2(x)e_0.                 \tag{4.1}
\]

Using (3.2), invariance of their span requires

\[
 u_1'-u_1+u_2=0,
 \qquad
 1+u_2'-u_2+xu_1=0.                                          \tag{4.2}
\]

Eliminating `u_2` yields

\[
 -u_1''+2u_1'+(x-1)u_1+1=0.                                 \tag{4.3}
\]

Equation (4.3) has no rational solution.  At a finite pole of order `m>0`,
the term `-u_1''` has the unique pole of order `m+2`, contradiction.  Hence a
rational solution would be a polynomial.  For a nonzero polynomial of degree
`d`, the term `x u_1` has the unique degree `d+1`, again a contradiction;
`u_1=0` leaves the constant `1`.  Therefore (2.2) is nonsplit over `k(x)`.

This is stronger than a nonzero matrix entry in one basis: it proves that the
unit coupling (3.4) represents a genuine connection-extension class.

## 5. A controlled nonhorizontal return functional

The polynomial-reduction normal form (2.3) supplies a declared algebraic
functional

\[
 \ell(e_0)=1,\qquad\ell(e_1)=\ell(e_2)=0.                    \tag{5.1}
\]

It depends on the marked point and monomial reduction, so it is additional
framing rather than a morphism of connections.  Its failure of horizontality
is nevertheless exact and minimal.  Let the target line carry the boundary
connection `D_x(1)=-1`.  From (3.2),

\[
 (D\ell)(e_0)=0,\qquad
 (D\ell)(e_1)=0,\qquad
 (D\ell)(e_2)=-1.                                             \tag{5.2}
\]

Thus

\[
 \boxed{D\ell=(0,0,-1)\,dx.}                                \tag{5.3}
\]

The return commutator is a unit, not an unknown analytic coefficient.  This
is exactly the kind of controlled non-Frobenius/nonhorizontal return left
open by Notes 552 and 555.  It also explains why no horizontal return exists:
such a return would split (2.2), contradicting Section 4.

## 6. Integral structure before Frobenius

The reduction relations (2.4) and (3.2) have coefficients in
`Z[1/3,x]`; no factorial or growing denominator appears.  With `y` retained
as a Kummer frame, (3.3) is defined over the algebraic circuit ring localized
away from `3y`.  Hence the de Rham coefficient map and its unit commutator
have an honest fixed integral model at every prime `p != 3`.

This does not yet prove the required arithmetic slope.  A relative Dwork
realization must compare the exponential phase with the `p`-adic splitting
function.  The boundary fibre, Airy quotient, and relative middle lattice can
carry different comparison factors.  They must be included before measuring
the off-diagonal Frobenius entry.

There is also the normalization mismatch already isolated in Note 552.  The
standard Dwork exponential object has connection `d+pi dphi`, so its marked
boundary row is

\[
 d\log y-\pi dx,                                               \tag{6.1}
\]

not the de Rham row `dlog y-dx`.  Replacing `x` by `x/pi` recovers the row
rationally but changes the integral lattice.  Thus the marked pair repairs
the incidence and return-channel defects of the closed Airy pushforward; it
does **not** by itself repair the Dwork normalization.  The valuation of this
ramified comparison must be charged in the final Frobenius ledger.

## 7. The finite-place matrix target

At a good prime, seek a Frobenius matrix in the basis `(e_0,e_1,e_2)` of the
form

\[
 \Phi_p=
 \begin{pmatrix}
 a_p & c_{1,p} & c_{2,p}\\
 0   &          &          \\
 0   &          & A_p
 \end{pmatrix},                                               \tag{7.1}
\]

where `a_p` is the boundary factor and `A_p` is the rank-two Airy Frobenius.
For the known cubic Airy fibres, `A_p` can have slopes `1/3,2/3` after the
standard normalization.  The new information is the relative extension row
`c_p=(c_1,c_2)`.

The return functional (5.1) has Frobenius commutator

\[
 \ell\Phi_p-a_p\,\sigma(\ell)=(0,c_{1,p},c_{2,p}).            \tag{7.2}
\]

Unlike the closed-Airy round trip, (7.2) is not forced to vanish by the
same-slope lemma because `ell` is deliberately not Frobenius equivariant.
Equation (5.3) constrains its Gauss--Manin derivative.  The decisive next
calculation is whether, after dividing the declared boundary/Airy comparison
factors, one component of (7.2) has positive residual valuation or a
primitive Bockstein class compatible with the theta packet.

## 8. Acceptance gates

The marked relative Airy candidate now passes four gates that previous
irregular pushforwards failed:

| gate | marked relative Airy pair |
|---|---|
| exact framed circuit row over the de Rham/complex field | boundary equation (1.4) |
| higher-rank positive-slope quotient | cubic Airy quotient |
| nonsplit coefficient incidence | proved by (4.3) |
| explicit return functional | (5.1), with unit defect (5.3) |

Two arithmetic gates remain:

1. construct an integral relative Dwork/rigid-cohomology lattice compatible
   with the boundary exact sequence and account for the `pi` comparison in
   (6.1); and
2. compute (7.2) and show a strict residual divisor remains after every
   comparison factor and source content is removed.

If both hold and the resulting class is linked to the primitive theta/Katz
line, Note 798 converts its strict descent into the desired contradiction.

## 9. Verdict

`PROVED`: the first algebraic de Rham, nonsplit, higher-rank irregular
extension whose subline is exactly the framed circuit exponential and which
has an explicit unit nonhorizontal return defect.

`NOT YET PROVED`: positive integral Frobenius/Fitting surplus.  The proof
route has advanced from searching for an object to computing one explicit
relative Dwork matrix (7.1).
