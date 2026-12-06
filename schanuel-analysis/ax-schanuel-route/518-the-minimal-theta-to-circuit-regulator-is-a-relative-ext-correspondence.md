# The minimal theta-to-circuit regulator is a relative Ext correspondence

## Status

`THEOREM / AUDIT / CONDITIONAL CANDIDATE`. None of the presently available
syntomic regulators, elliptic-polylogarithm or Eisenstein classes, Kato zeta
elements, Hida/Coleman families, ordinary normal functions, or 1-motives
satisfies Target 5.1 of Note 517. The obstruction is visible before any
estimate: their source and target categories do not simultaneously contain
the primitive theta Yoneda extension and the framed exponential-period
coefficient `y exp(-x)-1`.

`POSITIVE REDUCTION`: the weakest well-typed regulator is not a scalar
regulator. It is a relative, bivariant Ext correspondence consisting of
coefficient maps which carry the theta short exact sequence by pullback and
pushout to an extension of the circuit excess line, with nonsplit part
supported on the Jacobian-discriminant ideal. Elliptic
polylogarithm/Eisenstein--Iwasawa theory is the strongest existing candidate
for its theta input. A framed exponential-motive normal function is the only
candidate among those audited for its complex output. No existing category
contains both with compatible integral `p`-adic lattices.

## 1. The minimum type required by Target 5.1

Work over a fixed `p`-adic integral coefficient ring `A`. Let the retained
theta defect be

\[
 e_\theta:\quad
 0\longrightarrow J_\theta\longrightarrow M_\theta
 \longrightarrow P_\theta\longrightarrow0,
 \qquad
 [e_\theta]\in\operatorname {Ext}^1_A(P_\theta,J_\theta).   \tag{1.1}
\]

Let `L_circ` be the rank-one circuit excess lattice, let
`P_exp=A/(mu_exp)`, and let `I_J` be the ideal of maximal Jacobian minors.
By Note 516 the circuit excess factor splits after inverting `I_J`. Thus an
arithmetic circuit extension must be a class

\[
 e_{\rm circ}\in
 \ker\left(
 \operatorname {Ext}^1_A(P_{\exp},L_{\rm circ})
 \longrightarrow
 \operatorname {Ext}^1_{A[1/I_J]}
 (P_{\exp}[1/I_J],L_{\rm circ}[1/I_J])
 \right).                                                     \tag{1.2}
\]

The minimal way to send (1.1) to (1.2) is to construct coefficient maps

\[
 b:P_{\exp}\longrightarrow P_\theta,
 \qquad
 a:J_\theta\longrightarrow L_{\rm circ},                    \tag{1.3}
\]

in one filtered integral realization category and require

\[
 e_{\rm circ}=a_*b^*e_\theta.                                \tag{1.4}
\]

Equation (1.4) retains the Yoneda filtration. It distinguishes the
primitive module `A/(p mu)` from the split module
`A/(p) direct-sum A/(mu)`, unlike `K_0`, a determinant, a characteristic
ideal, or a scalar regulator. For a primitive fixed-prime class, (1.4) must
remain primitive modulo `(p,mu_exp)`.

The complex realization must additionally identify the framed quotient
coordinate with

\[
 \operatorname {per}_{\mathbf C}(\mu_{\exp})
       =u\bigl(y\exp(-x)-1\bigr),                             \tag{1.5}
\]

for a controlled unit `u`, while the localization of (1.4) away from
`I_J` must split. These are not consequences of (1.3); they are essential
parts of the regulator datum.

We call (1.3)--(1.5) a **framed relative Abel--Jacobi/Ext
correspondence**. It is the minimum type of Target 5.1.

## 2. Syntomic regulators: the right comparison formalism, wrong codomain

The ordinary syntomic regulator has type

\[
 r_{\rm syn}:H^i_{\rm mot}(X,\mathbf Q_p(r))
 \longrightarrow H^i_{\rm syn}(X,r),                         \tag{2.1}
\]

or, after choosing a realization description, an Ext class between Tate or
filtered-Frobenius objects. Nekovar--Niziol provide functorial products and
period maps; Yamashita gives the explicit Kummer logarithm recalled in
Notes 366 and 515.

This is useful for (1.4) only if all four coefficient objects in (1.3) are
already realized in the same syntomic category and `a,b` are supplied
there. The regulator does not construct `a,b` from an external theta Smith
defect. In particular:

* its integral input is a motivic/algebraic class, while the computed
  `J_theta` is an integral evaluation/Bockstein lattice;
* rational syntomic comparison does not canonically recover the lattice
  orientation selecting the primitive vector; and
* the complex realization of a Kummer class is a logarithmic period, not
  the nonhorizontal framed coefficient (1.5).

`NEGATIVE CONCLUSION`: syntomic theory is the appropriate language in which
a future correspondence could live, but the regulator functor alone gives
neither coefficient map in (1.3). It therefore does not satisfy Target 5.1.

## 3. Elliptic polylogarithm and Eisenstein classes

The elliptic polylogarithm is a genuine extension object. Its torsion
specializations give Eisenstein classes in symmetric powers of the elliptic
Gauss--Manin local system. Bannai--Kings identify their syntomic realization
on the ordinary locus with Katz's Eisenstein measure. Kings constructs an
integral Eisenstein--Iwasawa class whose moments recover the varying-weight
etale Eisenstein classes.

This is the closest existing theory to the theta source because the current
Bockstein matrices are themselves moment matrices for the Katz measure. It
can plausibly contribute to Target 3.1 of Note 517:

1. one Iwasawa sheaf owns all weights;
2. moment maps give integral normalizations; and
3. torsion and isogeny distribution relations supply coherent finite-place
   transition maps.

But it does not yet produce (1.3). The moment maps land in parallel
Eisenstein coefficient systems; they do not identify the rank-one Smith
defect of the theta evaluation matrix with a motivic subquotient. Primitive
saturation can erase precisely that defect. Moreover its complex
realizations are elliptic polylogarithm, Eisenstein, and
Eisenstein--Kronecker periods. The universal-cover exponential factor in a
Kronecker theta transformation is not by itself an algebraic scalar or a
normal-function morphism, and no theorem identifies it with (1.5).

`STRICT POSITIVE CONCLUSION`: the Eisenstein--Iwasawa/polylogarithm object is
the best existing candidate for `C_theta` and its coherent weight-disc
lattice. `STRICT NEGATIVE CONCLUSION`: no existing specialization or
regulator from it supplies `a:J_theta->L_circ` or the complex coefficient
(1.5). It is a source-half candidate, not the bridge.

## 4. Kato zeta elements

Kato constructs norm-compatible zeta elements from modular units and
Siegel-unit `K`-theory classes and maps them to Galois cohomology of modular
forms. Schematically, after projection to a modular eigensystem,

\[
 z_{\rm Kato}\in H^1_{\rm Iw}(\mathbf Q,T_f(1)),              \tag{4.1}
\]

and explicit reciprocity relates its local `p`-adic Hodge image to a
`p`-adic zeta or `L`-value. This supplies excellent integral norm
compatibility and a genuine global arithmetic class.

Its type nevertheless misses (1.4): (4.1) is an extension of Galois
representations, not the extension of the two quotient modules in (1.1).
Projection to `T_f` and a Perrin--Riou/Coleman regulator produces a vector
or scalar distribution; characteristic ideals and main-conjecture
divisibilities retain determinant/Fitting data but not the particular
theta Yoneda filtration. At the complex place the corresponding Beilinson
regulator gives modular `L`-values or modular-unit periods, not (1.5).

`NEGATIVE CONCLUSION`: a Kato zeta element can provide arithmetic size and
norm compatibility after a bridge has been constructed. It cannot serve as
the bridge, and its explicit reciprocity law does not create the missing
coefficient maps (1.3).

## 5. Hida and Coleman families

Hida theory provides an ordinary Hecke algebra `I`, an `I`-adic Galois
representation, and coherent classical specializations. Coleman theory
provides finite-slope families over affinoids; Loeffler--Zerbes construct
Rankin--Eisenstein classes varying in Coleman families and an explicit
reciprocity law.

These families solve a real part of the normalization problem: they can put
many weights and their Galois classes in one `p`-adic analytic coefficient
module. An ordinary Hida branch is therefore another plausible ambient
space for the integral theta line in Target 3.1. Coleman families broaden
the slope range, but their natural lattices can vary and require additional
denominator control.

They do not solve Target 5.1:

* an eigenfamily line is not automatically the rank-one cokernel/extension
  line of the full primitive theta evaluation complex;
* big logarithm and explicit-reciprocity maps land in distribution or
  `p`-adic `L`-function modules, hence normally scalarize the class;
* a `p`-adic family has classical complex specializations at arithmetic
  weights, but not one complex analytic realization over the whole weight
  disc; and
* no specialization theorem identifies any of those complex periods with
  the fixed irregular coefficient (1.5).

`NEGATIVE CONCLUSION`: Hida/Coleman theory can globalize the fixed-prime
theta source, but its standard regulator is determinant/scalar valued and
does not provide the circuit target.

## 6. Normal functions and 1-motives

An ordinary normal function is already an extension in a variation of
mixed Hodge structures,

\[
 0\longrightarrow H\longrightarrow E\longrightarrow
 \mathbf Z(0)\longrightarrow0.                               \tag{6.1}
\]

Thus normal functions have the correct non-additive shape: a morphism of
extensions can retain a Yoneda class rather than only its determinant.
Toric 1-motives similarly give Kummer extensions with integral Betti and
etale lattices, and Poincare biextensions give canonical pairings with dual
1-motives.

The complex target excludes the ordinary versions. A 1-motive attached to
an algebraic unit produces a linear logarithmic period. Tensor products,
biextensions, and height pairings produce alternating monodromy classes or
real splitting invariants, not the chosen holomorphic scalar (1.5). More
decisively, Notes 488 and 502 show that the frame `(y,-1)` defining
`y exp(-x)-1` is not horizontal. It therefore does not define a morphism or
normal function in the ordinary connection/mixed-Hodge category, and the
resulting length-three connection is gauge-split.

Exponential motives do contain `exp(-x)` as a Betti--de Rham period matrix
entry. Hence a **framed exponential-motive normal function** is the only
audited object with a plausible complex realization (1.5). However the
known exponential-motive formalism does not supply the common integral
crystalline/syntomic lattice, the theta coefficient object, or the maps
(1.3). Calling the framed matrix coefficient a normal function before
constructing those maps is ill typed.

`CONDITIONAL POSITIVE CONCLUSION`: normal functions give the correct Ext
architecture, and exponential motives give the correct complex period
ambient category. Their required integral `p`-adic synthesis is presently
missing.

## 7. Candidate table

| candidate | natural source and target | integral theta line | complex value `y exp(-x)-1` | verdict |
|---|---|---:|---:|---|
| syntomic regulator | motivic cohomology to syntomic cohomology/filtered `phi` Ext | only after separately realizing `J_theta` | no for ordinary Kummer input | comparison framework only |
| elliptic polylog/Eisenstein--Iwasawa | polylog extension to Eisenstein classes/moments | plausible source; not yet the primitive Smith subquotient | no | best theta-side candidate |
| Kato zeta element | Iwasawa Galois cohomology to `p`-adic `L`-value regulator | no canonical map from the theta defect | no | arithmetic scalar/determinant input only |
| Hida/Coleman family | family Galois cohomology to distributions | plausible weight-disc ambient line | no common complex family and no exponential coefficient | helps Target 3.1, not 5.1 |
| ordinary normal function/1-motive | Ext in VMHS or 1-motive realizations | possible only for a supplied motivic theta object | no; frame is nonhorizontal | correct Ext shape, wrong period |
| framed exponential normal function | hypothetical Ext in integral exponential realizations | not constructed | potentially yes | only surviving circuit-side candidate |

## 8. The minimal viable regulator target

The audit leaves one precise candidate, not a menu of interchangeable
regulators.

### Target 8.1 (relative polylogarithmic--exponential Ext regulator)

Construct a category `R_exp,p` with integral etale/syntomic, de Rham, and
framed rapid-decay Betti realizations, together with:

1. an Eisenstein--Iwasawa/polylogarithmic object whose integral ordinary
   realization contains the retained theta extension (1.1), including its
   primitive orientation;
2. a framed exponential object whose complex period quotient is (1.5);
3. maps `a,b` of (1.3) in `R_exp,p` satisfying (1.4);
4. splitting of (1.4) after inverting `I_J`, and bounded integral
   denominators before localization; and
5. compatibility over the fixed `p` weight disc, so every Hensel level maps
   to the same section of one separated finite circuit lattice.

This is weaker than demanding a universal adelic regulator: it is fixed at
one prime and uses the coherent Hensel branch of Note 517. It is stronger
than an equality of `p`-adic `L`-values or determinant ideals because it
retains the extension filtration.

No cited theorem constructs `R_exp,p` or the correspondence. Thus the
strict current conclusion is negative. The useful positive result is the
reduction: future work should first realize the primitive Katz-measure
defect as a subquotient of the Eisenstein--Iwasawa/polylogarithm object, and
then seek a supported Ext morphism to an integral exponential realization.
Testing further scalar regulators cannot satisfy Target 5.1.

## Primary sources

The syntomic comparison statement uses Nekovar--Niziol and the explicit
Kummer formula recorded from Yamashita. The elliptic-polylogarithm and Katz
measure comparison uses Bannai--Kings; the integral weight-varying class
uses Kings. Kato's zeta elements and reciprocity law are from his
Ast\'erisque monograph chapter. Ordinary families are from Hida and Coleman;
the family Euler-system comparison is from Loeffler--Zerbes. The
exponential-period realization boundary is from Fresan--Jossen. Full
bibliographic data and imported scopes are recorded in `references.md`.
