# Elliptic logarithm and Eisenstein--Iwasawa have fixed torsion spectral support

## Status

- **THEOREM:** the geometric elliptic logarithm sheaves are obtained from the
  Poincare bundle by restriction to finite infinitesimal neighbourhoods of
  the identity in the dual universal vectorial extension.
- **THEOREM:** torsion Eisenstein specializations translate this fixed formal
  support to fixed torsion sections; moment maps vary the coefficient/weight
  degree, not the elliptic spectral point.
- **NO-GO:** these standard objects cannot by themselves provide the moving
  elliptic spectral incidence required after Note 796.  Their elliptic
  pullback gives only the same residual/Rees tower or is disjoint from the
  selected identity section.
- **CAUTION:** this does not erase the independent Katz/Iwasawa weight-space
  Fitting defect of Note 521.  It proves that a new correspondence is still
  required to couple that defect to the circuit residual.

## 1. Poincare realization of the logarithm sheaves

For an elliptic scheme `E/S`, let

\[
 0\longrightarrow V(\omega_{E/S})\longrightarrow E^\dagger
 \xrightarrow{q^\dagger}E^\vee\longrightarrow0              \tag{1.1}
\]

be the universal vectorial extension and let

\[
 {\cal P}^\dagger=(\operatorname{id}_E\times q^\dagger)^*{\cal P}
                                                                  \tag{1.2}
\]

be the Poincare bundle with universal connection.  The geometric logarithm
sheaf of level `n` is modeled by

\[
 {\cal L}_n^\dagger
 =({\rm pr}_E)_*
 \left({\cal P}^\dagger|_{E\times\operatorname {Inf}_e^nE^\dagger}
 \right).                                                       \tag{1.3}
\]

Thus its Fourier--Mukai-side spectral support is the finite infinitesimal
neighbourhood of the identity.  Increasing `n` thickens that same support;
it does not move it to a new elliptic point.

The vector fibre in (1.1) records the connection parameter.  Because the
underlying line (1.2) is pulled back from `E x E^vee`, movement in the vector
fibre changes the connection and the augmentation filtration but not the
underlying Poincare divisor in the elliptic coordinate.  This is the precise
geometric reason behind Note 553's conclusion that the additive vector fibre
cannot turn the antidiagonal equation into an algebraic copy of
`log(y)-x`.

## 2. Circuit pullback of a finite logarithm level

On a one-dimensional transverse circuit slice let `R=k[[t]]` and let the
Kronecker identity coordinate pull back to

\[
 z\longmapsto\mu(t),\qquad \mu=t\cdot u(t),\quad u(0)\ne0.    \tag{2.1}
\]

Every finite coherent quotient supported on
`Inf_e^n E^dagger` is annihilated by a power of its maximal ideal.  Under any
section meeting the identity, all its support coordinates pull into `(t)`.
Therefore every nonunit Fitting generator lies in `(t)`; after adding the
actual simple circuit ideal `I_exp=(t)`, the cross ideal is again `(t)` and
has length one.

Restricting to the underlying elliptic divisor gives the sharper calculation
of Note 796: all elementary factors are powers of `mu`.  The extra vector
coordinate can add nilpotent connection layers, but on a simple circuit DVR
it cannot create a second maximal-ideal direction.  On a nonsimple circuit
it remains supported inside the existing Artinian residual and cannot make
the cross quotient longer than that residual without a separately supplied
incidence map.

Hence the entire finite logarithm tower is a sophisticated coefficient
extension of the fixed support, not a moving spectral intersection.

## 3. Torsion specialization is translation, not movement with the circuit

Eisenstein classes arise by specializing the elliptic polylogarithm at a
torsion section `t_N`.  Fourier--Mukai-wise this translates the formal
identity support to a formal neighbourhood of the fixed torsion section.
There are two cases.

1. If `t_N` is nonzero and the circuit normal function meets the identity,
   the two sections are disjoint on a sufficiently small neighbourhood.
   Their local derived intersection is zero.
2. If an isogeny or translation brings `t_N` back to the identity, its local
   equation is the pullback of the same formal-group zero.  At prime-to-`p`
   level the map is etale and gives a unit multiple of `mu`.  At `p`-power
   level the tangent contributes the full Tate factor; primitive/unit-root
   normalization removes it and leaves `mu` again.

On an Igusa ordinary chart the formal group is integrally identified with
`Gmhat`.  In the coordinate `T`,

\[
 [m](T)=(1+T)^m-1=mT+\binom m2T^2+\cdots.                    \tag{3.1}
\]

After removing the declared tangent/comparison factor `m`, the normalized
series has unit linear term and generates the same local ideal `(T)`.  This
is the formal-support version of Note 553, equation (4.3).

A finite packet of torsion sections produces a finite union of such fixed
supports.  Fourier decomposition, sign projection, and exact-order
idempotents reorganize the packet but do not make any torsion section depend
on the circuit exponential normal coordinate.

## 4. Weight variation is a different direction

Kings's Eisenstein--Iwasawa class and Katz's measure vary in an Iwasawa
weight algebra.  Their moments land in

\[
 \operatorname {TSym}^kH,                                    \tag{4.1}
\]

and Note 521 constructs a coherent weight-space evaluation complex whose
Fitting divisor may be nontrivial.  That variation is real and is not
discarded here.

But the weight coordinate is not a moving point of `E^vee`.  The
Eisenstein--Iwasawa construction supplies:

\[
 \text{fixed torsion elliptic support}
 \quad+\quad
 \text{varying coefficient/weight moments}.                  \tag{4.2}
\]

It does not supply an algebraic map identifying the weight Fitting line with
the circuit normal coordinate.  Dense Legendre monodromy rules out a direct
horizontal projection (Note 793), and fixed elliptic support reduces to the
Rees calculation above.  Therefore the Katz/Iwasawa defect remains a valid
theta-side arithmetic source but still needs the derived coefficient
correspondence of Notes 518 and 794.

This distinguishes two claims which must not be conflated:

- the theta source can carry a primitive weight-space Yoneda class;
- that class has not been transported into a second circuit incidence.

Only the second claim is closed for the standard logarithm/Poincare maps.

## 5. The first genuinely new spectral possibility

To evade the fixed-support theorem, one needs a spectral equation

\[
 \det(zI-N(q,w))=0                                           \tag{5.1}
\]

whose coefficients vary with modular/weight parameters and whose support is
not contained in a finite infinitesimal neighbourhood of a torsion section.
Moreover the variation must be coupled to the circuit through an integral
correspondence, so that after `z=mu(t)` the resulting divisor is neither a
unit nor a power of `mu(t)`.

No standard elliptic logarithm, polylogarithm moment, torsion specialization,
or isogeny distribution relation provides (5.1).  Producing it would amount
to a new mixed spectral transform of the Eisenstein--Iwasawa class with the
framed exponential normal function.

## 6. Verdict

`CLOSED`: using finite levels of the elliptic logarithm sheaf, their torsion
translations, or their standard isogeny towers as the missing moving
Fourier--Mukai incidence.

`RETAINED`: the independent Katz/Eisenstein--Iwasawa weight-space primitive
class as an arithmetic source-half object.

`OPEN`: a new integral transform carrying that weight-space class to a
non-torsion moving elliptic spectral support coupled to the circuit
exponential coordinate, with the same-minor and saturated Fitting properties.

