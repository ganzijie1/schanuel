# The K2 wedge regulator is not a canonical normal-function value

## Status

`EXACT REALIZATION-TYPE OBSTRUCTION / RELATIVE-TRANSGRESSION TARGET`.
Assume the logarithmic-integrability hypothesis of Note 577 and form

\[
 \Xi_{ij}=\frac12\bigl(\{Y_i,Z_j\}-\{Y_j,Z_i\}\bigr)
       \in K_2(U)\otimes\mathbb Q.                            \tag{0.1}
\]

Its natural complex realization is a global class in
`H_D^2(U,Q(2))`. It pulls back to zero in `H_D^2(point,Q(2))`; hence it has
no natural pointwise value at `b in U`. Its logarithmic regulator one-form
can be transgressed only after choosing a base point and the corresponding
relative/path realization. An algebraic base point fixes an integration
normalization, but it does not make the value at the unrelated selected
point zero. Doing that would require a new global period identity or would
amount to choosing the transcendental selected point itself as base point.

The proposed correction `dF_ij/2` is exact only on a logarithmic cover.
Its branch changes contain variable logarithms and a half-integral central
period, so it is a Cech--de Rham gauge correction, not the differential of
a global algebraic function. Standard Poincare biextensions and 1-motives
can capture the boundary/toric quotient of the class, but not the full
weight-`-3` interior part or a canonical scalar value. A family of ordinary
fiberwise algebraically trivial cycles has a weight-`-1` normal function
and therefore cannot be a direct realization of this weight-`2` `K_2`
regulator.

This does not rule out a new relative higher-cycle construction. It proves
that such a construction must add substantive data beyond `Xi_ij`: an
arithmetic relative lift, a compatible biextension rigidification, a
motivic realization of the algebraic correction, and a theorem forcing the
resulting **value**, not merely its derivative, to vanish when `R=0`.

## 1. The natural realization is global on the curve

Let `U` be the common open curve on which all `Y_i` and `Z_i` are units.
The Adams-weight-two regulator has type

\[
 r_D:K_2(U)^{(2)}\longrightarrow H_{\mathcal D}^2(U,\mathbb Q(2)).
                                                                    \tag{1.1}
\]

For a smooth complex curve the Deligne-cohomology exact sequence gives

\[
 H_{\mathcal D}^2(U,\mathbb Q(2))
 \simeq
 \frac{H^1(U,\mathbb C)}
 {F^2H^1(U,\mathbb C)+H^1(U,\mathbb Q(2))}.                   \tag{1.2}
\]

Here `F^2 H^1=0`; the possible right-hand term involving `H^2` is also
zero in Hodge level `2` on a curve. Thus `r_D(Xi_ij)` is a global
cohomology class represented locally by the regulator one-form of Note 577.

For a point `b`, however,

\[
 H_{\mathcal D}^2(\{b\},\mathbb Q(2))=0.                     \tag{1.3}
\]

Consequently

\[
 b^*r_D(\Xi_{ij})=0                                          \tag{1.4}
\]

for every `b`. Equation (1.4) is not the desired vanishing criterion: it is
identically zero because a point has no `H^1`. The regulator is a class on
the base curve, not a section whose fiber at `b` can be compared with an
origin.

This is the first decisive distinction between (0.1) and Target NF-W of
Note 579. A normal function has values in a family of intermediate
Jacobians. The symbol (0.1), without a relative construction, supplies one
fixed Deligne class of the entire curve.

## 2. Relative transgression exposes the missing constant

Fix an algebraic base point `b_* in U` for the moment. A local one-form
representative `eta_ij` can be integrated to

\[
 N_\gamma(b)=\int_\gamma\eta_{ij},                            \tag{2.1}
\]

where `gamma` is a path from `b_*` to `b`. Changing `gamma` adds a period of
the class (1.2). Therefore (2.1) is naturally a relative-period torsor, not
a complex-valued algebraic function.

The relative Deligne exact sequence must be read carefully here. Both
`H_D^1(U,Q(2))` and `H_D^1({b_*},Q(2))` contain the constant group
`C/Q(2)`, and evaluation maps the former onto the latter. Hence, once the
algebraic base point and relative class are declared, there is no additional
free `C/Q(2)` constant hiding in the relative cohomology group. The base
point really does normalize (2.1).

What it does **not** do is imply

\[
 \int_{b_*}^{b_0}\eta_{ij}=0\pmod{\text{regulator periods}}. \tag{2.2}
\]

Equation (2.2) is a new global period relation, whereas Note 577 proves only
a local differential identity. Choosing `b_*=b_0` would make (2.2)
tautological, but `b_0` is `Qbar`-generic and transcendental over the
coefficient field. That choice has no arithmetic descent and is exactly the
forbidden endpoint framing of Notes 568, 570, and 579.

## 3. Exact branch computation for the correction

Put `tau=2 pi i` and choose branches

\[
 \ell_k=\log Y_k,\qquad z_k=\log Z_k.                         \tag{3.1}
\]

The regulator representative and the correction of Note 577 are

\[
 S_{ij}=\ell_i\,dz_j-z_j\,d\ell_i
       -\ell_j\,dz_i+z_i\,d\ell_j,                           \tag{3.2}
\]

\[
 F_{ij}=z_j\ell_i-z_i\ell_j,
 \qquad \frac12(S_{ij}+dF_{ij})
       =D_{ij}:=\ell_i\,dz_j-\ell_j\,dz_i.                   \tag{3.3}
\]

Let a branch translation be

\[
 \ell_k\mapsto\ell_k+\tau m_k,
 \qquad z_k\mapsto z_k+\tau n_k,
 \qquad m_k,n_k\in\mathbb Z.                                \tag{3.4}
\]

Direct expansion gives

\[
 \Delta S_{ij}=\tau\,d(
 m_i z_j-n_j\ell_i-m_jz_i+n_i\ell_j),                        \tag{3.5}
\]

and

\[
 \begin{split}
 \Delta F_{ij}={}&\tau(
 m_i z_j+n_j\ell_i-m_jz_i-n_i\ell_j)\\
 &+\tau^2(n_jm_i-n_im_j).                                    \tag{3.6}
 \end{split}
\]

Equations (3.5)--(3.6) imply

\[
 \Delta D_{ij}=\tau(m_i\,dz_j-m_j\,dz_i),                   \tag{3.7}
\]

as they must. They also prove that `F_ij/2` is not a single-valued
function on `U`. Its change includes both variable logarithms and

\[
 \frac{\tau^2}{2}(n_jm_i-n_im_j).                            \tag{3.8}
\]

The factor `1/2` is harmless rationally but not integrally. Exponentiating
the local gauge illustrates the issue:

\[
 \exp\!\left(\frac{\Delta F_{ij}}{2\tau}\right)
 =(-1)^{n_jm_i-n_im_j}
 Z_j^{m_i/2}Y_i^{n_j/2}Z_i^{-m_j/2}Y_j^{-n_i/2}.             \tag{3.9}
\]

Without a double cover or chosen square roots, (3.9) is not an algebraic
transition function. After inverting `2`, it still defines a torsor
transition, not a preferred trivialization.

Therefore `dF_ij/2` legitimately changes a local Cech--de Rham
representative, but it cannot be used by itself to change the global
normal-function value or set that value to zero.

## 4. The period lattice is not a scalar endpoint lattice

Under logarithmic integrability,

\[
 d\log Z_k=V_k\nu,
 \qquad D_{ij}+C_{ij}=-R_{ij}\nu,                             \tag{4.1}
\]

where `C_ij=(V_iA_j-V_jA_i)nu` is algebraic. The class (1.2) is defined
modulo the full lattice `H^1(U,Q(2))`. Turning its representative into a
scalar function requires evaluation on relative paths. Around a closed
loop this scalar changes by the corresponding regulator period; under a
Kummer branch change it also has the affine transformation (3.7).

The correct geometric object is therefore a biextension or higher-regulator
torsor with nonconstant transition functions. A torsor has no zero in a
fiber until it is rigidified. Poincare rigidification along a zero section
does not rigidify the value at the unrelated moving pair `(Y,Z)`. Choosing
a local frame makes a scalar, but changing the frame changes its value by
exactly the missing integration constant.

The algebraic correction `C_ij` has a separate period problem. To add it at
the level of values one needs one of the following:

1. `C_ij=dG` for a declared algebraic gauge `G`;
2. `C_ij=dlog G` with the required integral residues for a Kummer
   extension; or
3. an independently constructed motivic extension whose de Rham class is
   `[C_ij]` and whose other realizations use the same lattice.

Algebraicity of the coefficients of `C_ij` proves none of these conditions.
Even if one holds, (4.1) says only that the derivative of a chosen lift
vanishes at `b_0`; it does not say that its value is zero there.

## 5. Weight obstruction to an ordinary cycle normal function

Let `Bbar` be the smooth compactification and `D=Bbar-U`. The mixed Hodge
structure on the open curve has

\[
 \operatorname {Gr}_1^W H^1(U)=H^1(Bbar),
 \qquad
 \operatorname {Gr}_2^W H^1(U)=\widetilde H^0(D)(-1).        \tag{5.1}
\]

After the twist in (1.1), `H^1(U)(2)` has weights `-3` and `-2`. Its
interior Hodge types are

\[
 (-1,-2),\qquad(-2,-1),                                      \tag{5.2}
\]

while its boundary type is `(-1,-1)`.

By contrast, the Hodge realization of a 1-motive has only weights
`0,-1,-2` and types

\[
 (0,0),\ (-1,0),\ (0,-1),\ (-1,-1).                         \tag{5.3}
\]

Thus the weight-`-3` interior quotient of `r_D(Xi_ij)` is not 1-motivic.
Only the boundary weight-`-2` quotient can be represented by toric or
generalized-Jacobian 1-motive data. That quotient is controlled by tame
symbols at `D`, and Note 576 proves that boundary-supported data cannot
select the `Qbar`-generic wedge zero.

If `Bbar` has genus zero, the interior weight-`-3` part vanishes and the
remaining regulator may be 1-motivic. It is still the fixed global class
of Section 1, and its point pullback is still zero for every `b`; the weight
exception does not create a normal-function value.

There is an independent mismatch with ordinary algebraically trivial
cycles. For a smooth projective family `f:X->U`, the Abel--Jacobi normal
function of a codimension-`p` fiberwise algebraically trivial cycle is an
extension by

\[
 R^{2p-1}f_*\mathbb Q(p),                                    \tag{5.4}
\]

which is pure of weight `-1`. A direct regulator-compatible realization
of (0.1) would have to identify this with the weight-`-3,-2` coefficient in
(1.2), contradicting strictness of the weight filtration. Higher Chow
cycles can have the required higher-regulator type, but then one no longer
has the ordinary algebraically trivial-cycle theorem used in Note 579.

## 6. Properness blocks the direct Poincare pullback

One might try to map the torus coordinates `(Y,Z)` into an abelian variety
and pull back its Poincare bundle. This cannot work as a universal algebraic
construction. Every morphism

\[
 \mathbb G_m^r\longrightarrow A                               \tag{6.1}
\]

to an abelian variety is constant. Indeed, restriction to each coordinate
line extends by properness to `P^1 -> A`, and an abelian variety contains
no rational curves.

A curve-specific map `Bbar -> A` can be nonconstant when `g(Bbar)>0`, but
the pullback of an invariant differential on `A` is holomorphic on `Bbar`.
For a nonconstant rational unit `Y`, the form `dlog Y` has nonzero residues
at its zeros and poles. It therefore cannot be such a pullback. The
logarithmic monodromy needed by (3.2) belongs to the open/generalized-
Jacobian geometry, not to a direct smooth proper Poincare pullback.

Allowing a semiabelian or generalized Jacobian target captures the boundary
Kummer data. It does not repair the two remaining problems: two bare torus
directions have no nontrivial standard algebraic Poincare class of the
required kind, and a biextension fiber is a torsor rather than a canonically
based scalar. This is the same monodromy distinction proved in Notes 465
and 573.

This properness argument does not exclude a new degenerating smooth-
projective family over `U` whose limiting mixed Hodge structure contains
the Kummer data. Such a family would be additional geometry, and the
weight and value conditions of Sections 2 and 5 would still have to be
proved.

## 7. What a positive construction would have to add

The preceding obstructions leave one precise route. A positive realization
of `Xi_ij` as the value required by NF-W must construct all of the following:

1. a relative higher cycle or relative `K_2` class over `(U,b_*)`, not only
   the absolute class (0.1);
2. an algebraic rigidification over the coefficient field which fixes the
   ambiguity (2.2) and includes the complete branch cocycle (3.5)--(3.9);
3. a common integral realization, with the `2`-denominator and all tame
   symbols retained;
4. a motivic realization of `C_ij`, rather than addition of its complex de
   Rham representative alone;
5. a morphism from the resulting higher biextension torsor to the circuit
   coefficient object; and
6. an identity of values showing that `R(b)=0` forces the rigidified value
   to be zero, without choosing `b` as the integration base point.

Condition 6 is much stronger than (4.1). If the resulting object is an
algebraically number-field-motivated ordinary normal function, Note 579
then gives the desired contradiction immediately. If it is a higher normal
function, an arithmetic field-of-definition theorem for its zero locus is
also required.

## 8. Verdict

`PROVED`: the natural Deligne regulator of `Xi_ij` is a global
`H_D^2(U,Q(2))` class and has identically zero pullback to every point. It
is not a pointwise normal-function value.

`PROVED`: the correction `dF_ij/2` is only locally exact; its exact branch
law contains variable logarithms, a central half-period, and an integral
double-cover obstruction.

`PROVED`: the full regulator has a weight-`-3` interior part outside the
1-motive category, while its 1-motivic boundary part cannot select the
generic wedge zero. An ordinary algebraically trivial-cycle normal function
has the wrong pure weight `-1` for a direct realization.

`PROVED`: a direct algebraic pullback of the Poincare bundle from the torus
coordinates is constant by properness; curve-specific abelian pullbacks
cannot reproduce nonzero logarithmic residues.

`OPEN BUT SHARPENED`: a relative higher-cycle/biextension construction with
an arithmetic rigidification and a value-level circuit morphism satisfying
the six conditions of Section 7. The absolute mixed symbol and its
infinitesimal identity do not supply these data.
