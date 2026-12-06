# The relative exponential fixed-part theorem forces the Yoneda class to be specialization-sensitive

## Status

- **IMPORTED:** the 2026 relative exponential Nori--Ayoub theorem gives an
  injective generic functional-period map for finite tensor-generated
  exponential data; algebraic functional relations are exactly tensor
  relations on a dense lisse open.
- **THEOREM (route consequence):** a proposed theta-to-exponential Yoneda
  class which is a generic horizontal morphism in that category cannot create
  a new relation `y exp(-x)-1=0` at the generic circuit point unless the
  relation is already a tensor relation.
- **BARRIER:** the theorem explicitly does not control extra numerical
  relations after specialization to an algebraic point.  It therefore cannot
  supply the missing integral Yoneda class by itself.
- **REDUCTION:** the required class must be specialization-sensitive: its
  complex realization may be the framed coefficient, but its nontriviality
  must live in an integral finite-place lattice/Bockstein not visible in the
  generic differential category.

## 1. Imported functional theorem

Let `S` be a smooth algebraic base and let `T` be a finite tensor-generated
subcategory of the generic relative Kontsevich--Zagier exponential envelope.
The recent relative exponential fixed-part theorem constructs a relative
Nori category and proves, after imposing algebraic relations among constant
exponential periods, that the generic relative formal period map is
injective.  Equivalently, every algebraic functional relation among a finite
packet of relative exponential periods on a dense lisse open is induced by a
tensor relation in the category.

The same paper separates this from the numerical problem: new relations
created after specializing the base to an algebraic point are not covered by
the functional theorem.  The fixed-part result also says that algebraic
horizontal sections come from maximal constant exponential submotives.

These are exactly the two facts needed for the present audit.

## 2. Consequence for a generic Yoneda construction

Suppose, contrary to the route target, that there were a generic horizontal
Yoneda morphism

\[
 \mathcal E_{\rm theta}
 \longrightarrow
 \mathcal E_{\rm exp}                              \tag{2.1}
\]

in the relative exponential Nori category, with complex matrix coefficient

\[
 \mu_{\rm exp}=y\exp(-x)-1.                         \tag{2.2}
\]

If (2.1) made (2.2) vanish as a generic functional relation on the defect
one circuit base, injectivity of the generic period map would imply that
(2.2) is induced by an actual tensor relation.  But the circuit logarithmic
forms

\[
 d\mu_i|_{\mu=0}=d\log y_i-dx_i
\]

are independent at the selected minimal circuit (the residual Jacobian
calculation already recorded in the route).  Thus no such relation exists
on the generic base.  A generic horizontal map cannot simultaneously
produce the desired vanishing and retain a nonzero Airy extension class.

If instead the map is horizontal only after passing to a constant subobject,
the fixed-part theorem forces that subobject to be constant.  It then
reduces to the fixed-support/constant-channel cases already excluded in
Notes 795--798.

Therefore a generic categorical Yoneda construction is not the missing
bridge.

## 3. The only remaining type of Yoneda class

The desired object must have the following asymmetric behavior:

1. over the complex generic base, its coefficient is the framed period
   `y exp(-x)-1` and is not a generic horizontal zero relation;
2. at a chosen finite place, its integral lattice contains a primitive
   extension class in
   `Ext^1(O/(mu_exp), O/(varpi^a))`; and
3. after algebraic specialization, the selected coefficient becomes small
   or zero, while the finite Bockstein class remains non-split.

This is precisely the distinction between the functional and numerical
problems.  The finite lattice must remember arithmetic information that the
generic Picard--Vessiot torsor forgets.

The Airy construction of Notes 802--811 supplies a candidate finite lattice
and primitive return row, but not the theta quotient identification.  The
comparison map must therefore be defined over a specialization-aware
integral period ring, not merely over the generic exponential Nori category.

## 4. Interaction with the Ax--Schanuel exit

Assume such a specialization-sensitive Yoneda class is constructed for all
Hermite levels and its transition maps are coherent.  Its cyclic middle
module then supplies a fixed filtered quotient whose complex coefficient is
the selected exponential residual.  The compatible transition maps define a
completed ideal `J` in the circuit formal ring.  If the second Fitting layer
has unbounded length, then

\[
 \operatorname{length}R/(J+\mathfrak m^{N+1})\to\infty,
 \qquad I_{\rm exp}\subset\sqrt J.                  \tag{4.1}
\]

This is the fixed-ideal/positive-dimensional residual certificate of Note
503.  The residual Jacobian theorem for the minimal circuit then contradicts
the existence of that nonconstant formal branch.  Thus the generic
functional theorem is useful only to certify that no hidden generic relation
was smuggled in; the actual Ax exit still comes from the specialization-
sensitive integral Yoneda system.

## 5. Exact next construction target

Construct a single ring `A_per^int` with:

1. a generic exponential-period realization over `Frac(A_per^int)`;
2. a finite-place Dwork/Airy lattice and theta Bockstein quotient;
3. specialization maps to the complex exponential graph and to the good
   Teichmueller fibres; and
4. level-transition maps whose primitive Yoneda classes form one compatible
   inverse system.

The new theorem says that item 1 alone cannot prove item 4.  Any successful
construction must exhibit the integral specialization data explicitly.

## 6. Verdict

`PROVED`: generic relative exponential functional-period completeness does
not supply the missing numerical Yoneda bridge and rules out treating it as a
generic horizontal relation.

`REDUCTION`: the route's remaining object must be a specialization-sensitive
integral period/Fitting system with coherent level transitions.

`OPEN`: construct that system and derive the fixed positive-dimensional ideal
needed for the Ax--Schanuel contradiction.
