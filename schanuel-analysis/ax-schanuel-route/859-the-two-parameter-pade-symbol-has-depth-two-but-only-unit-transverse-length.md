# The two-parameter Padé symbol has depth two but only unit transverse length

## Status

- **THEOREM:** retaining the Padé connection parameter produces the genuine
  cotangent symbol `dmu wedge dx`; thus the one-dimensional `Ext^2=0`
  obstruction does not apply before specialization.
- **NO-GO:** its primitive coefficient has Airy contraction `-2/3`, hence is
  a unit for every prime `p>=5`.  The corresponding transverse intersection
  has length one, not two.
- **TARGET:** any useful `d_2` must survive after this unit transverse Koszul
  box is cancelled.

## 1. The surviving two-dimensional symbol

Work in the completed two-parameter ring

\[
 A_p=\mathbb Z_p[[\mu,s]],
 \qquad s=x-x_0.                                             \tag{1.1}
\]

The residual direction contributes `dmu`; the Padé connection contributes
`ds`.  Hence

\[
 \operatorname {Ext}_{A_p}^2(k,k)
 =k\langle d\mu^*\wedge ds^*\rangle                         \tag{1.2}
\]

is nonzero.  This is exactly the extra cotangent direction absent on the
simple circuit DVR in Notes 574--575.

For

\[
 R=\nu+P\mu,
 \qquad
 \Omega=P\wedge D R-(DP)\wedge R,                            \tag{1.3}
\]

Note 856 gives

\[
 [\mu]\Omega=2P\wedge DP.                                    \tag{1.4}
\]

At the normalized Padé base `P=e_0`, `DP=e_1`, the leading mixed symbol is

\[
 2(e_0\wedge e_1)\otimes(d\mu\wedge ds).                     \tag{1.5}
\]

It is nonzero and primitive for `p>=5`.

## 2. Airy contraction and intersection length

The marked Airy second fundamental form satisfies

\[
 \beta(e_2)=-\frac13.
\]

Completing (1.5) in the transverse `e_2` direction yields

\[
 2\beta(e_2)=-\frac23\in\mathbb Z_p^\times
 \qquad(p\ge5).                                             \tag{2.1}
\]

Thus the associated initial Koszul box is, up to integral units,

\[
 K_{A_p}(\mu,s).
\]

Its closed-fibre intersection is

\[
 \operatorname {length}_{k[[\mu,s]]}
 k[[\mu,s]]/(\mu,s)=1.                                     \tag{2.2}
\]

This is a genuine depth-two class but only a simple transverse incidence.
As emphasized in Note 574, depth two is not the same as cross multiplicity
two.

## 3. What cancellation leaves

The unit box (2.1) may be eliminated by filtered row and column operations.
A finite gain can only occur in the Schur complement after that elimination.
If its first nonzero scalar is `eta_p`, the required statement is

\[
 \eta_p\ne0,
 \qquad v_p(\eta_p)>0,                                      \tag{3.1}
\]

with `eta_p` depending on the Padé residual rather than on a pure Airy
comparison factor.  Equivalently, the returned horizontal equation must
have order at least two after quotienting by the first residual equation.

The first divided Kummer coordinate cannot supply this: Note 858 proves it
has Jacobian one.  Ordinary Airy horizontality cannot supply it either:
Note 857 proves that its completing pivot is the unit (2.1).

## 4. Consequence for the proof route

The route has now passed the question “is there a second derived
direction?”: before specialization, yes.  The unresolved question is much
sharper:

> Does the second-page Schur complement of the residual-dependent
> Padé--Airy filtered Frobenius complex have a nonzero `p`-divisible
> primitive scalar after the complete unit Cartier box is removed?

A positive answer, with linear growth in the interpolation level and a
strict global comparison, would provide the missing finite-place input.  A
unit or zero answer closes this Padé--Airy realization and forces a new
relative `K_2`/normal-function carrier.

