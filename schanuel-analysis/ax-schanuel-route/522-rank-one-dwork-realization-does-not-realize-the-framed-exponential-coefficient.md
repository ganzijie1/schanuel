# Rank-one Dwork realization does not realize the framed exponential coefficient

## Status

`CORRECTED POSITIVE RESULT`: exponentially twisted de Rham cohomology does
have a substantial rational `p`-adic avatar. For an algebraic regular
potential with good reduction, Li--Zhang compare its `p`-adic twisted de
Rham cohomology with rigid cohomology carrying a Dwork isocrystal; Peigen Li
compares the toric Dwork complex with the same rigid theory. Thus Notes 489
and 492 should not be read as saying that exponential motives have no
`p`-adic cohomological realization at all.

`STRICT BARRIER`: these comparison theorems do not construct the category
`R_exp,p` requested in Note 518. Even for a rank-one exponential line they
compare rational cohomology objects after choosing a Dwork parameter
`pi^(p-1)=-p`. They do not transport the rapid-decay frame, the selected
matrix coefficient `y exp(-x)-1`, or a functorial integral lattice into a
syntomic Ext class. At the selected numerical circuit point there is also
no supplied `p`-adic specialization of the transcendental pair `(x,y)`.

`MINIMAL OBSTRUCTION`: the rank-one exponential **object** can be realized
`p`-adically; the framed coefficient is not a morphism of that object. A
realization functor cannot transport a pairing which is not first a
motivic/realization-category morphism.

## 1. The complex rank-one object

For a smooth algebraic variety `X` and a regular function `f`, the complex
de Rham realization is the irregular connection

\[
 \mathcal E^f=(\mathcal O_X,\nabla_f),
 \qquad \nabla_f(g)=dg+g\,df.                                 \tag{1.1}
\]

Its horizontal solution is locally `exp(-f)`. Bloch--Esnault and Hien
construct rapid-decay homology and its perfect period pairing with twisted
de Rham cohomology. Sabbah--Yu construct the irregular Hodge filtration for
exponential twists. Fresan--Jossen package these Betti, de Rham, Hodge,
`D`-module, and `ell`-adic structures into exponential motives. In
particular their rank-one object `E(alpha)` has period `exp(alpha)`.

For the circuit function field, the object used in Note 489 is

\[
 M=E^{-x}\oplus\mathbf 1.                                    \tag{1.2}
\]

Pairing the de Rham row `(y,-1)` with the selected Betti column `(1,1)`
gives

\[
 F_\infty=y\exp(-x)-1.                                       \tag{1.3}
\]

This is a legitimate period-matrix coefficient. It is not a determinant,
and the row `(y,-1)` is not horizontal. Consequently (1.3) is not itself a
morphism in the category of exponential motives or irregular connections.

## 2. The corrected `p`-adic picture

Let `R` be a finitely generated characteristic-zero domain, let
`f:X->A^1_R` be algebraic, and choose a good maximal ideal of residue
characteristic `p`. Let `K_p` contain an element

\[
 \pi^{p-1}=-p.                                                \tag{2.1}
\]

On the rigid affine line, the Dwork coefficient object is a rank-one
overconvergent isocrystal. In a standard trivialization its connection and
Frobenius multiplier have the form

\[
 \nabla e=\pi e\,dt,
 \qquad
 \Phi(e)=\exp\!\bigl(\pi(t-t^p)\bigr)e                       \tag{2.2}
\]

for the simplest Frobenius lift. Pulling (2.2) back by `f` gives the Dwork
twist `f^*L_pi`.

Li--Zhang prove, under explicit good-reduction and pole-multiplicity
hypotheses, comparison isomorphisms between algebraic/rigid-analytic twisted
de Rham cohomology and

\[
 H^m_{\rm rig}(X_{\mathbf F_p}/K_p,f^*L_\pi).                 \tag{2.3}
\]

Their accessible global statement also proves equality of the dimensions
of (2.3) and the complex exponentially twisted de Rham cohomology on a dense
open set of primes. Peigen Li identifies the toric Adolphson--Sperber Dwork
cohomology with rigid cohomology of the Dwork isocrystal.

Therefore the following negative statement would now be false:

\[
 \text{``an exponential twist has no crystalline/rigid realization.''} \tag{2.4}
\]

The correct statement is narrower: the available realization is rational,
choice-dependent, and cohomological; it is not the integral framed
comparison required by Note 518.

## 3. The normalization mismatch is already present in rank one

The complex connection corresponding to `exp(-f)` is `d+df`. The Dwork
connection in (2.2) is `d+pi df`. The factor `pi` is essential: it makes the
Frobenius splitting function overconvergent and encodes a nontrivial
additive character of the residue field.

One can formally force the same differential by replacing `f` with
`f/pi`, but this destroys the integral model from which the reduction and
Dwork isocrystal are defined. Conversely, retaining an integral `f` gives a
local horizontal solution `exp_p(-pi f)`, not the selected complex scalar
`exp(-f)`. Li--Zhang's comparison controls cohomology and, in the most
accessible cross-characteristic statement, dimensions. It does not assert
an equality

\[
 \exp_p(-\pi f)=\exp(-f)                                     \tag{3.1}
\]

or a common framed period coordinate. Such an equality would in any case
be ill typed without a specified comparison between the complex and
`p`-adic coefficient fields.

Changing `pi` changes the additive character and the Frobenius structure.
Thus even before lattices are considered, the finite realization depends on
data which have no canonical identification with the archimedean
normalization of the exponential.

## 4. What can and cannot be made integral in rank one

For the bare module (2.2), after fixing `pi`, a Frobenius lift, a coordinate,
and a generator `e`, one can choose the evident dagger-algebra lattice
`O^dagger e`. This is a useful positive fact: there is no theorem saying
that every rank-one Dwork line is intrinsically incapable of an integral
model.

It still does not produce the required canonical lattice.

1. The rational isocrystal is unchanged by `e -> p^m e`; without the
   external framing, its top Fitting valuation changes under lattice
   rescaling exactly as in Note 492.
2. Pushforward, Fourier transform, and rigid comparison are formulated
   after inverting `p`; they do not provide a functorial integral lattice
   through the operations needed to form the circuit object.
3. The coefficient field contains the ramified element `pi`, so its value
   group has denominator `p-1`. A comparison with the unramified theta/Katz
   lattice needs a specified ramified base change and normalization.
4. Choosing a generator of the Dwork line does not choose the Betti
   rapid-decay covector or the row `(y,-1)` in (1.3).

Thus a **chosen** rank-one integral Dwork model exists locally, but a
canonical integral framed realization functor does not follow from the
known rational comparison.

## 5. The selected circuit point has no finite-place specialization

There are two distinct uses of the variables `x,y`.

At the generic circuit level they are algebraic coordinates in a finitely
generated function field. The potential `-x` is therefore an algebraic
regular function and can be reduced at good primes. In this generic sense
Dwork/rigid realization applies.

At the selected complex point, however,

\[
 y=\exp(x)                                                    \tag{5.1}
\]

is a period condition at one complex embedding. The numerical values of
`x,y` are not given as a point over a number field or as one compatible
system of complex and `p`-adic points. Reducing the generic coordinates
modulo `p` does not reduce the transcendental complex point (5.1).

Keeping `x,y` formal avoids this problem only formally. The expression
`exp(-x)` is then a comparison-period coordinate, not an algebraic function
in the base ring, and the relation (5.1) does not define an algebraic
section. A chosen `p`-adic point at which `exp_p` converges would give a new
local analytic problem; it would not be a comparison theorem identifying
that point with the selected complex period.

This is the exact specialization obstruction. It is stronger than the
absence of a preferred lattice: even a perfectly normalized rank-one
Dwork lattice has no supplied value of `y` corresponding to (5.1).

## 6. Why rapid-decay comparison does not supply the frame

Rapid-decay Betti theory gives a rational or integral topological lattice
and a perfect complex integration pairing. It therefore controls the full
period matrix of the exponential twist. But (1.3) uses one selected Betti
covector and one nonhorizontal de Rham row.

Full period comparison is functorial for objects and morphisms. It does not
make every chosen matrix coefficient into a motivic morphism. In particular,
the vanishing of (1.3) at one embedding does not produce a subobject, a cone,
or an extension class. If it did, a realization functor could carry that
class to (2.3); without it, there is no class whose `p`-adic realization can
be requested.

Declaring `y` itself to be the period of `E^x` would make
`E^x tensor E^{-x}=1` and trivialize (1.3), but that declaration is exactly
the exponential-graph relation to be proved. In the circuit coordinate
ring, `y` is an algebraic coordinate, not an already supplied exponential
motive period.

## 7. Rigid cohomology is not yet syntomic Ext

An overconvergent `F`-isocrystal supplies rational Frobenius and connection
data. Syntomic constructions with coefficients can often be formed from a
filtered Frobenius object. This does not by itself give the package required
here:

* the irregular Hodge filtration is an archimedean filtration on twisted de
  Rham cohomology, not a theorem that the Dwork isocrystal is the filtered
  realization of one integral `p`-adic local system;
* no audited theorem constructs a syntomic regulator from the
  Fresan--Jossen exponential-motive category to the Dwork object;
* no comparison sends the rapid-decay frame in (1.3) to a syntomic frame;
  and
* rational syntomic cohomology would still forget the primitive theta
  lattice unless an integral coefficient object and the maps `a,b` of
  Note 518 are separately supplied.

Hence one may be able to write a rational cone involving `1-Phi` for the
Dwork isocrystal, but calling it the syntomic realization of
`y exp(-x)-1` would add precisely the missing comparison theorem.

## 8. Exact verdict on `R_exp,p`

For the rank-one algebraic exponential object alone, the following weak
package is constructible after choices:

\[
 (E_B,E_{dR},\operatorname {per}_{\mathbf C};
  E_{\rm rig,p},\Phi,\nabla;\ e_{dR},e_{\rm rig}).            \tag{8.1}
\]

It consists of the rapid-decay/de Rham complex realization and a rational
Dwork rigid realization, with chosen generators. It is useful for comparing
dimensions, Frobenius traces, slopes, and full cohomological objects.

It is **not** `R_exp,p` of Note 518, because (8.1) has no:

1. functorial integral lattice compatible with pushforward and theta/Katz
   coefficients;
2. Betti-to-syntomic comparison of the selected frame;
3. common specialization carrying the complex equation `y=exp(x)` to a
   finite place; or
4. morphism whose complex matrix coefficient is (1.3) and whose `p`-adic
   image is a primitive Yoneda class.

The smallest missing theorem is therefore not the existence of a Dwork
line. It is a **framed integral comparison functor** on a category containing
the direct sum `E^{-x} direct-sum 1`, together with the nonhorizontal circuit
row and the theta defect object, which promotes (1.3) to a morphism or Ext
class and preserves it before inverting `p`.

No primary source audited here proves such a theorem. The best current
strategy remains the two-stage target of Note 518: first realize the theta
defect inside an integral Eisenstein--Iwasawa object; then construct a new
framed relative Ext correspondence to the Dwork/exponential object. The
Li--Zhang comparison makes the second stage less speculative at the level
of rational objects, but leaves exactly the integral frame and specialization
needed by the proof.

## Primary sources

The complex rapid-decay and period comparison uses Bloch--Esnault and Hien;
the irregular Hodge filtration uses Sabbah--Yu; the exponential-motive
realizations use Fresan--Jossen. The rational `p`-adic correction is from
Shizhang Li--Dingxin Zhang and Peigen Li. Huyghe supplies the arithmetic
Fourier-transform formulation with the Dwork kernel. Exact bibliographic
data and the limited statements imported here are recorded in
`references.md`.
