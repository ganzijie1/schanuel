# The Kummer motivic coaction gap

## 1. What the motivic structure already gives

The Kummer extensions attached to the independent units `2` and `3` form a
mixed Tate/1-motivic object. On the formal motivic side, the two weight-one
extension classes are independent because `2` and `3` are multiplicatively
independent. The unipotent radical acting on their logarithmic periods is a
two-dimensional additive group.

The 2026 theorem of Kupers--Rudenko--Sierra identifies the Goncharov Lie
coalgebra of a number field with its motivic Lie coalgebra. In particular, it
gives the expected cofree description of the category of mixed Tate motives.
This determines the formal motivic relations. It does **not** prove that the
complex period evaluation map has no extra numerical kernel.

That distinction is decisive: Borel regulators detect the primitive
K-theory classes and their linear independence, while a polynomial relation
between `log 2` and `log 3` would be a nonlinear relation in the numerical
period algebra.

## 2. A conditional coaction-stability lemma

Let

```text
ev : Q[X,Y] -> C,
X |-> log 2,   Y |-> log 3,
I = ker(ev).
```

After passing to the relative unipotent period algebra (equivalently, fixing
and inverting the nonzero Tate period), the formal Kummer motivic Galois group
contains independent translations

```text
(X,Y) |-> (X+s,Y+t).
```

Suppose the numerical relation ideal `I` were stable under this translation
coaction. Then `I=0`.

Indeed, coaction stability implies stability under the two infinitesimal
derivations `d/dX` and `d/dY`. If `I` contained a nonzero polynomial of least
positive total degree, every nonzero partial derivative would be a member of
`I` of smaller degree. Hence both partial derivatives would have to vanish.
In characteristic zero the polynomial would be constant, impossible for the
kernel of a unital evaluation map. Therefore

```text
trdeg_Q Q(log 2,log 3)=2.
```

The argument is all-degree and has no analytic denominator loss. It shows
exactly why a genuine period-Galois action would be much stronger than the
finite-degree Pade constructions studied so far.

## 3. Why this is not already a proof

The kernel of a numerical period evaluation is not known to be stable under
the formal motivic coaction. Period evaluation is a ring homomorphism to
`C`, but not a known injective comodule morphism. A numerical identity at one
complex point cannot automatically be transported by formal motivic Galois
translations.

As a concrete warning, analytic monodromy gives translations of logarithms
only for functional identities continued along parameter loops. A hypothetical
identity

```text
P(log 2,log 3)=0
```

at one fixed point is not a functional identity, so monodromy does not act on
it. Proving that it does propagate is precisely the missing specialization or
period-injectivity statement isolated in
`G-FUNCTION-SPECIALIZATION-BRIDGE.md`.

Thus the following implication is valid:

```text
coaction stability of numerical Kummer relations
    => algebraic independence of log 2,log 3,
```

but the premise is currently conjectural. Calling the cofree motivic Lie
coalgebra itself a proof would conflate formal motivic relations with actual
complex-number relations.

## 4. Comparison with the function-field case

For Anderson motives over function fields, ABP-type lifting criteria and
difference Galois theory can promote a numerical relation among special values
to a functional relation among deformation series. This is why strong
algebraic-independence theorems exist for Carlitz logarithms and
polylogarithms.

The characteristic-zero Kummer problem lacks the analogous lifting theorem.
An effective replacement would need to turn any algebraic relation at
`z=1` between the G-functions in
`G-FUNCTION-SPECIALIZATION-BRIDGE.md` into a coaction-stable functional or
motivic relation. This is now the narrowest all-degree bridge identified in
the project.

## 5. Primary references

- Kupers--Rudenko--Sierra, *Mixed Tate motives over number fields*:
  <https://arxiv.org/abs/2608.26392>
- Bonfanti, *A conjecture in Schanuel style for 1-motives*:
  <https://arxiv.org/abs/2509.08700>
- Bertolin et al., *Semi-abelian analogues of Schanuel Conjecture and
  applications*: <https://arxiv.org/abs/2010.15170>
- For the function-field comparison, Matsuzuki, *Algebraic independence of
  v-adic Carlitz multiple polylogarithms via period interpretations*:
  <https://arxiv.org/abs/2611.25267>
