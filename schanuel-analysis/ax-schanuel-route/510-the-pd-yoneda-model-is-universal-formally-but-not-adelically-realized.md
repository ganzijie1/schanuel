# The PD--Yoneda model is universal formally but not adelically realized

## Status

`THEOREM`: one abstract integral divided-power coordinate ring carries both
`mu_PD=c dot log_PD(1+F)` and a primitive Yoneda extension at every prime.
Thus the algebraic model requested in Notes 508--509 exists over `Z`.
`NO-GO`: none of the presently available PD, crystalline/prismatic-syntomic,
exponential-motive, 1-motive, or comparison-period-torsor constructions
identifies that formal coordinate and extension simultaneously with the
selected complex exponential coefficient, the finite theta/Katz lattices,
and one compatible adelic class. The missing datum is an integral framed
comparison realization, not another formal Ext calculation.

## 1. The exact package that is required

For fixed `Q`, an adelic primitive-extension package would consist of:

1. a flat integral completed ring `A_Z` with a residual element
   `mu_exp in A_Z`;
2. an integral theta comparison module `J_Q` over `A_Z` and a primitive
   class

\[
 \epsilon_Q\in
 \operatorname {Ext}^1_{A_Z}(A_Z/(\mu_{\exp}),J_Q);            \tag{1.1}
\]

3. a complex comparison map under which

\[
 \mu_{\exp}\longmapsto
 c\mathbin{\cdot}H,
 \qquad H_i=\log(1+F_i)=h_i;                                  \tag{1.2}
\]

4. for every relevant finite place, an integral comparison map carrying
   `J_Q` to the primitive Katz/Hasse--Bockstein lattice and carrying
   `epsilon_Q` to the same filtered extension class; and
5. one determinant metric/product formula before any realization-dependent
   saturation.

Having (1.2) only over `C`, or a Kummer logarithm only over one `Z_p`, is not
this package. Nor is an abstract generator of the Ext group enough: the
class must be selected functorially by the framed exponential and theta
objects.

## 2. The strongest positive result: one formal `Z`-PD model

To retain the cofactor coefficients universally, put

\[
 B=\mathbf Z[C_1,\ldots,C_m],
 \qquad
 D_{\mathbf Z}=B\langle\!\langle
 F_1,\ldots,F_m\rangle\!\rangle_{\rm PD}                       \tag{2.1}
\]

be the completed free divided-power algebra, with divided powers
`gamma_n(F_i)`. Define

\[
 H_i=\log_{\rm PD}(1+F_i)
 =\sum_{n\ge1}(-1)^{n+1}(n-1)!\,\gamma_n(F_i),
 \qquad
 \mu_{\rm PD}=\sum_i C_iH_i.                                  \tag{2.2}
\]

All coefficients are integral. After tensoring with `Q`, where
`gamma_n(F)=F^n/n!`, (2.2) is the ordinary formal logarithm. Its inverse is
the integral PD exponential, so `F -> H` is a unitriangular automorphism of
every truncated PD envelope and of the completion. An actual integral
cofactor vector is obtained by base change `C_i -> c_i` after clearing its
denominators.

The nonzerodivisor assertion needed for Ext is valid **before** such a
possibly nonflat specialization. The monomials
`prod_i gamma_(n_i)(F_i)` form a torsion-free topological `B`-basis, and the completed
PD algebra embeds coefficientwise in

\[
 \mathbf Q(C_1,\ldots,C_m)[[F_1,\ldots,F_m]]                   \tag{2.3}
\]

by `gamma_n(F_i) -> F_i^n/n!`. Hence `D_Z` is a domain. The PD
automorphism `F <-> H` carries `mu_PD` to the nonzero linear form
`sum_i C_iF_i`, so `mu_PD` is a nonzerodivisor in `D_Z`.

For each rational prime `p`, the sequence

\[
 0\longrightarrow D_{\mathbf Z}/(p)
 \mathbin{\mathop{\longrightarrow}^{\mu_{\rm PD}}}
 D_{\mathbf Z}/(p\mu_{\rm PD})
 \longrightarrow D_{\mathbf Z}/(\mu_{\rm PD})
 \longrightarrow0                                             \tag{2.4}
\]

is the primitive generator of

\[
 \operatorname {Ext}^1_{D_{\mathbf Z}}
 (D_{\mathbf Z}/(\mu_{\rm PD}),D_{\mathbf Z}/(p))
 \simeq D_{\mathbf Z}/(p,\mu_{\rm PD}).                        \tag{2.5}
\]

Indeed the two-term free resolution of `D_Z/(mu_PD)` is valid because
`mu_PD` is regular in `D_Z`; applying `Hom(-,D_Z/(p))` gives (2.5).
Exactness on the left of (2.4) uses
`(p*mu_PD : mu_PD)=(p)`, again in the domain `D_Z`.

This does **not** make `(p,mu_PD)` a regular sequence. Modulo `p`,

\[
 F_i^p=p!\,\gamma_p(F_i)=0,                                   \tag{2.6}
\]

and, since `F <-> H` remains a PD automorphism, `mu_PD mod p` is generally
nilpotent and a zerodivisor. Thus

\[
 \operatorname {Tor}_1^{D_{\mathbf Z}}
 (D_{\mathbf Z}/(p),D_{\mathbf Z}/(\mu_{\rm PD}))\ne0         \tag{2.7}
\]

in general. The regular-sequence/Tor-independent hypothesis used for the
simplest geometric reading of Note 509 is unavailable on the free PD
special fibre. Nevertheless the **oriented** Ext calculation (2.5) and the
principal middle module `D_Z/(p*mu_PD)` remain correct; they require
regularity of `mu_PD` in `D_Z`, not regularity modulo `p`.

For `m_Q` comparison directions, replace its submodule by
`(D_Z/(p))^(m_Q)` and use the primitive vector `(1,0,...,0)`, exactly as in
Note 509.

This answers one question sharply: there **is** a single abstract `Z`-model
whose rational formal coordinate is the complex logarithm and whose base
change to every `Z_p` carries a primitive Yoneda class. It is not necessary
to invent a different formal Ext group at every prime.

But (2.1)--(2.7) are tautological. The symbols `F_i` are free PD
coordinates; no realization theorem identifies them with

\[
 y_i e^{-x_i}-1                                                \tag{2.8}
\]

at the selected complex comparison point and with a compatible integral
finite-place coefficient. Moreover the class `1` in (2.5) is chosen by
hand. The PD automorphism does not select a map from it to the observed
primitive theta extension vector.

Thus `log_PD` is not merely meaningless notation: it solves the integral
formal-coordinate problem exactly. It is nevertheless only a coordinate
change. Conjugating a complex by the unitriangular map `F <-> H` preserves
its Fitting ideals, Ext primitivity, and determinant line. It creates no new
theta slope and supplies no realization maps.

## 3. Crystalline, prismatic, and syntomic realizations

At a fixed prime `p`, crystalline and prismatic theories provide integral
cohomology for suitable `p`-adic formal schemes, while syntomic cohomology
compares filtered de Rham and Frobenius data. For an algebraic unit `u`, its
Kummer/syntomic regulator has a logarithmic coordinate; in standard
normalizations it is a multiple of `log_p(u)`. Therefore, after declaring

\[
 u_i=1+F_i                                                   \tag{3.1}
\]

inside a chosen `p`-adic PD or prismatic base, one obtains a legitimate
local logarithm and a Kummer extension.

This does not provide (1.1)--(1.5), for three independent reasons.

1. A prism and its Frobenius are `p`-adic data. Base change at another prime
   uses another prism and another analytic logarithm. The formal ring (2.1)
   can map to all of them, but prismatic comparison does not identify their
   chosen numerical logarithms with one complex branch.
2. Syntomic regulators act on motivic/algebraic classes. The expression
   (2.5) is a selected comparison-matrix coefficient, not an algebraic unit
   on the original circuit base and not a supplied motivic Kummer class.
3. Even for the tautological unit (3.1), the syntomic extension is an
   extension of Tate/Kummer realizations. There is no canonical functor from
   it to

\[
 \operatorname {Ext}^1(A/(\mu_{\exp}),J_Q)                    \tag{3.2}
\]

   selecting a primitive vector in the theta Hasse--Bockstein module.
   Taking their external product gives the split class excluded in Notes
   490 and 508.

The Frobenius identity

\[
 \varphi(H)=pH                                                 \tag{3.3}
\]

does not repair the last point. After the natural Tate/Cartier normalization
it is a unit-root identity; before normalization its factor `p` is exactly a
lattice rescaling. Pointwise filtered-Frobenius off-diagonal entries can
also be moved between filtration and Frobenius by gauge, as in Note 366.

Hence these theories give genuine prime-local integral logarithm classes,
but neither a cross-prime complex comparison of (2.5) nor the required
primitive theta--Kummer Yoneda gluing.

## 4. Exponential motives and irregular connections

The exponential motive

\[
 M_i=E^{-x_i}\oplus\mathbf1                                   \tag{4.1}
\]

has a Betti/de Rham comparison matrix whose framed coefficient is (2.5).
This is the strongest existing complex realization of the desired scalar.
However, Notes 489, 492, and 502 establish the exact failures:

1. `(y_i,-1)` and `(1,1)` are fibre-functor frames, not morphisms of the
   exponential-motive category;
2. a zero matrix coefficient of an invertible comparison matrix defines no
   quotient object `A/(F_i)` and no Yoneda extension;
3. the category is rational and supplies no canonical integral lattice for
   the selected coefficient; and
4. its finite realization is Artin--Schreier/Fourier--Deligne data, not a
   crystalline realization of the scalar `exp(-x_i)`.

Irregular Hodge and rapid-decay theories enrich the complex filtered/Betti
side but do not change these four typing failures. Consequently this
candidate supplies (1.2) but neither the left side of (1.1) as an integral
object nor the finite comparison maps.

## 5. Universal vector extensions and 1-motives

For an algebraic unit `u` on a base, the toric 1-motive

\[
 [\mathbf Z\mathbin{\mathop{\longrightarrow}^{1\mapsto u}}
 \mathbf G_m]                                                  \tag{5.1}
\]

and its universal vector extension realize the ordinary Kummer logarithm.
Their Betti, de Rham, and Tate-module realizations are the natural home of
linear logarithmic periods.

There are again two different constructions which must not be conflated.

* On the original algebraic circuit base,
  `u_i=y_i exp(-x_i)=1+F_i` is not an algebraic unit: `exp(-x_i)` is the
  comparison period. Thus (5.1) is not an algebraic 1-motive there.
* Over the formal ring (2.1), one can tautologically take `u_i=1+F_i` and
  form a Kummer 1-motive. Its logarithm is exactly (2.2), but this merely
  repackages the free coordinate. No morphism identifies the tautological
  1-motive with (4.1) at the selected comparison point.

Even if that identification were given, ordinary Kummer and universal
vector extensions supply a linear logarithm extension. They do not
canonically select a primitive class joining it to `J_Q`; the strongest
cofactor/logarithm three-step connection is algebraically gauge-split by
Note 488. Biextensions and duality pairings add genuine 1-motive geometry,
but their alternating pairing is not the required external primitive vector
in (1.1).

Thus 1-motives solve the realization problem for algebraic units, not the
problem of proving that the exponential period coordinate (2.5) is one
such unit in a common integral category.

## 6. The comparison-period torsor

Let

\[
 \mathcal P_{\exp}
 =\operatorname {Isom}^{\otimes}(\omega_{dR},\omega_B)         \tag{6.1}
\]

for the rational Tannakian subcategory generated by the exponential motives.
After choosing frames, each `F_i` is a regular coordinate on this torsor.
Completing its rational coordinate ring along `(F_1,...,F_m)` therefore
produces a well-typed rational ring containing `mu=c dot log(1+F)`. On this
ring one may also write the universal primitive module extension of Note
508.

This is the closest candidate, but the Ext class is still externally added.
The torsor structure does not choose the unit vector in
`Ext^1(A/(mu),J_Q)`, because `J_Q` is not an object of the exponential
Tannakian category. More decisively, no known integral model of (6.1)
simultaneously has:

1. integral Betti and de Rham fibre functors preserving the selected frame;
2. crystalline/prismatic fibre functors at every prime;
3. the primitive Katz theta lattice as a module over the same base; and
4. comparison points whose coordinate specializations satisfy one product
   formula.

A rational period torsor and separate `B_dR` or syntomic comparison torsors
do not form one integral adelic torsor. Their coordinate functions agree
across realizations only for a motivic tensor relation already present in
the category; the selected coefficient and primitive theta extension are
exactly the missing relation.

## 7. Minimal failure theorem

**Theorem 7.1 (candidate-package no-go).** Starting with the specified
objects `M_i`, the cofactor line, the primitive theta complex, and the
standard realization functors listed above, none of the five candidates
canonically constructs the package of Section 1.

**Proof.** The free PD envelope constructs `mu_PD` and an abstract primitive
module extension, but has no maps from the actual framed realizations.
Crystalline/prismatic-syntomic theory constructs prime-local Kummer classes
only after an algebraic or formal unit is supplied and gives no primitive
map into `J_Q`. Exponential motives supply the complex matrix coefficient
but not a morphism, integral lattice, or crystalline coefficient. A genuine
1-motive requires an algebraic unit; the formal substitute is tautological
and its cofactor extension splits. The rational comparison-period torsor
correctly houses the coordinate but has neither a common integral model nor
a canonical Ext class involving the external theta module. In every case at
least one of items 1--5 in Section 1 is absent before the primitive
class can be compared across places. QED.

The theorem is not an impossibility result for a future integral category.
It isolates its minimum new datum: a morphism from the formal PD model to an
adelic framed comparison algebra,

\[
 D_{\mathbf Z}\longrightarrow A_{\rm per}^{\rm int},          \tag{7.1}
\]

whose complex and finite specializations realize the same `F_i`, together
with a functorial primitive lift

\[
 1\longmapsto\epsilon_Q\in
 \operatorname {Ext}^1_{A_{\rm per}^{\rm int}}
 (A_{\rm per}^{\rm int}/(\mu_{\exp}),J_Q).                    \tag{7.2}
\]

Without (7.1), `log_PD` remains a free coordinate. Without (7.2), the
primitive Yoneda class remains a chosen algebraic generator unrelated to
theta geometry. These are independent missing assertions.

### TARGET 7.2 (integral framed realization theorem)

There exist one flat completed integral ring `A_per^int`, a map (7.1), an
integral theta module `J_Q`, and a primitive class (7.2), such that the
complex specialization sends `F_i` to `y_i exp(-x_i)-1`, every finite
specialization identifies `J_Q` and `epsilon_Q` with the primitive
Katz/Hasse--Bockstein lattice and its filtered extension, and all these
specializations preserve one metrized determinant line and product formula.

This is the minimum new theorem. Removing the complex clause leaves only a
formal PD deformation; removing the finite clause leaves only a period
coordinate; removing primitivity leaves a split extension; and removing the
common determinant line prevents an adelic contradiction.

## Sources and exact imported scope

* Berthelot--Ogus, *Notes on Crystalline Cohomology*: divided-power
  envelopes and crystalline realization are local to a specified PD base.
* Bhatt--Scholze, *Prisms and Prismatic Cohomology*, Annals of Mathematics
  196 (2022), 1135--1275: integral `p`-adic cohomology and comparison
  relative to prisms; no cross-prime framed exponential-period torsor is
  asserted here.
* Nekovar--Niziol, *Syntomic cohomology and regulators for varieties over
  p-adic fields*: filtered-Frobenius syntomic comparison and regulators at a
  fixed `p`-adic place.
* Huber--Wustholz, *Transcendence and Linear Relations of 1-Periods*:
  1-motives control linear periods of algebraic 1-motives, not a selected
  exponential-motive comparison coordinate.
* Fresan--Jossen, *Exponential Motives*: rational Betti/de Rham,
  `D`-module, and ell-adic realizations, but no canonical integral
  crystalline lattice for the selected coefficient.
