# Frobenius-orbit compression requires a filtered Hecke--Riesz comparison

## Status

`LOCAL THEOREMS / CONDITIONAL POSITIVE CRITERION / BARRIER`.  The
Frobenius-depletion operator in Bannai--Kings Lemma 5.7 is the geometric
operator `1-phi^*`, not a scalar Euler factor.  At the non-CM fibre
`lambda=-1/2`, its canonical `59`-isogeny orbit is infinite and cannot be
closed by repeating a fibre.  Hecke trace records the sum of all branches,
not the canonical branch; a norm or a scalar Fredholm determinant retains
only determinant data and forgets the primitive Yoneda filtration.

There is one rigorous conditional finite replacement.  A finite-projective
ordinary or Riesz complex can carry the Frobenius cone if there is an
**integral Hecke-equivariant filtered comparison** from the Katz packet to
that complex, with a unit integral spectral projector.  The full mapping
cone and its higher Fitting ideals must be retained.  Neither the existence
of a Hecke eigenvalue nor the Fredholm determinant alone supplies this
comparison.  No such comparison is presently known for the `Q=7,p=59`
packet.

## 1. The geometric Frobenius chain is infinite

Let `O` be a complete mixed-characteristic DVR of residue characteristic
`p`, and let `E_0/O` be an ordinary elliptic curve on an Igusa
neighbourhood.  Iterating the canonical-subgroup quotient gives

\[
 E_0\xrightarrow{q_0}E_1\xrightarrow{q_1}E_2\longrightarrow\cdots,
 \qquad E_{i+1}=E_i/C_i,                                    \tag{1.1}
\]

where the composite `q_(r-1)...q_0` has cyclic finite-flat kernel of order
`p^r` after the Igusa trivialization.

### Theorem 1.1 (no finite orbit for a non-CM fibre)

If `End(E_0 over Qbar)=Z`, then the curves in (1.1) do not repeat up to
isomorphism compatibly with the canonical isogenies.

### Proof

If `E_r` were isomorphic to `E_0`, the composite with that isomorphism
would be an endomorphism of `E_0` of degree `p^r` with cyclic kernel.  Every
nonzero endomorphism of a non-CM elliptic curve is `[n]`, of degree `n^2`.
If `r` is odd, `p^r` is not a square.  If `r=2s`, the only possible degree
is that of `[p^s]`, whose geometric kernel is
`(Z/p^s Z)^2`, not cyclic.  Both cases are impossible. `\square`

For the project fibre,

\[
 j(E_0)=21952/9                                                   \tag{1.2}
\]

is not an algebraic integer, so `E_0` is not CM.  The theorem applies at
`p=59`.  The fact that multiplication by `59` permutes the finite
`14`-torsion labels does not close the base curves: labels may recur while
the points lie on different `E_i`.

## 2. A finite orbit closure would require a return map

Write `C_i` for the packet complex on `E_i` and
`F_i:C_i -> C_(i+1)` for Frobenius pullback in one fixed convention.  A
finite truncation

\[
 C_0\longrightarrow C_1\longrightarrow\cdots\longrightarrow C_r          \tag{2.1}
\]

is not an endomorphism of a finite module.  To form a cyclic shift one must
choose an additional return map `G:C_r -> C_0`.  On
`P=direct_sum_(i=0)^r C_i`, let `S_G` be the block shift with final block
`G`.  Whenever the complexes are represented by equal-rank finite free
modules, block elimination gives

\[
 \det(1-S_G)=
 \det(1-GF_{r-1}\cdots F_0).                                \tag{2.2}
\]

Thus a finite orbit determinant is exactly the determinant of a **chosen
return correspondence**.  It is not determined by the open chain (2.1).
An invertible geometric return would contradict Theorem 1.1.  A
noninvertible return adds its own kernel, cokernel, and Fitting factors, so
they must be included as another torsion cone.

Consequently, truncating the orbit, identifying the last fibre with the
first, or imposing periodic boundary conditions is not a harmless finite
approximation to `Cone(1-phi^*)`.

## 3. What Hecke trace does and does not recover

The `p`-Hecke correspondence is finite over the modular curve.  At a point
`E`, its trace has the form

\[
 (T_p f)(E)=\sum_{C\subset E, |C|=p} a(E,C),f(E/C),         \tag{3.1}
\]

with normalization factors `a(E,C)`.  The canonical subgroup contributes
one term; the other `p` subgroups contribute independent terms.  Even if
`f` is a global Hecke eigenform and `T_p f=a_p f`, Equation (3.1) determines
only their weighted sum.  It does not determine the canonical value
`f(E/C_can)`.

This is already linear algebra.  The summation map

\[
 \operatorname {tr}:L^{p+1}\longrightarrow L               \tag{3.2}
\]

has a rank-`p` augmentation kernel.  A primitive packet class may lie in
that kernel.  No scalar eigenvalue of the sum detects it.  Selecting the
canonical summand requires the ordinary Igusa structure and is not a Hecke
trace operation on the unmarked fibre.

There is nevertheless a precise positive descent criterion.  For a finite
locally free map `A -> B` of rank `d`, restriction and corestriction on an
Ext class `e` satisfy

\[
 \operatorname {cor}(\operatorname {res}(e))=d e.            \tag{3.3}
\]

If `d` is a unit, the class is descent-invariant, and the coefficient
modules descend, then `d^(-1)cor` recovers `e` and preserves primitivity.
If `p` divides `d`, corestriction can send a primitive class into `p Ext`
and is not a primitive integral retraction.

Neither case closes the present canonical chain.  The full Hecke
correspondence has unit degree `p+1` but averages all branches and fails the
invariance hypothesis for a selected canonical branch.  The canonical
degree-`p` isogeny has nonunit degree and its target is a different fibre.

## 4. Norms preserve the wrong amount of information

Norms are useful for determinant lines.  They are insufficient for the
primitive extension.  Over `R=O[[D]]`, compare

\[
 M_{cyc}=R/(pD),
 \qquad
 M_{split}=R/(p)\oplus R/(D).                               \tag{4.1}
\]

They have the same zeroth Fitting ideal,

\[
 \operatorname {Fitt}_0(M_{cyc})
 =\operatorname {Fitt}_0(M_{split})=(pD),                    \tag{4.2}
\]

but

\[
 \operatorname {Fitt}_1(M_{cyc})=R,
 \qquad
 \operatorname {Fitt}_1(M_{split})=(p,D).                   \tag{4.3}
\]

The first is the primitive Yoneda extension and the second is split.  Any
construction which first takes a determinant and then applies a field,
finite-flat, or orbit norm gives the same answer for (4.1).  A norm may
multiply the intersection length, but it cannot reconstruct (4.3) or the
connecting morphism `R/(D) -> R/(p)[1]`.

Restriction of scalars of the **whole filtered module** can preserve the
extension.  It does not compress an infinite orbit to bounded rank, and a
later determinant/norm again forgets the filtration.

## 5. The orbit shift has no unit-root Fredholm determinant

One might place all fibres in a Banach direct sum and let Frobenius act as
a shift.  The unit-root model already rules out the naive Fredholm step.
Let

\[
 \mathcal B=c_0(L_0,L_1,\ldots),
 \qquad
 S(x_0,x_1,\ldots)=(0,F_0x_0,F_1x_1,\ldots),                \tag{5.1}
\]

where each `F_i` carries a unit vector to a vector of unit norm.  Then `S`
is not completely continuous: the images of the coordinate unit vectors
remain unit-separated.  Therefore the usual nonarchimedean Fredholm
determinant `det(1-TS)` is not available.  Artificial weights tending to
zero would make a weighted shift compact, but would alter the integral
lattice and insert exactly the extra valuations being measured.

The compact operator `U_p` on a suitable overconvergent Banach module is a
different object.  Coleman--Buzzard Riesz theory gives a finite-projective
summand when its Fredholm determinant has a coprime finite factor.  This can
legally finite-ize the problem only under the following criterion.

### Proposition 5.1 (filtered Hecke--Riesz compression criterion)

Let `A` be an affinoid integral weight algebra.  Suppose:

1. a perfect pre-depletion Katz packet complex `K_Katz` over `A`, together
   with a declared linearization of `phi^*`, is given, and its depleted
   complex is `C_Katz=Cone(1-phi^*:K_Katz -> K_Katz)`;
2. a compact Hecke operator on a Banach complex has a Riesz factor whose
   finite-projective complex is `P`;
3. its spectral projector is integral, equivalently the selected factor and
   its complement have unit resultant in `A`;
4. there is an integral Hecke-equivariant filtered quasi-isomorphism
   `K_Katz -> P` intertwining `phi^*` with a declared endomorphism of `P`;
5. the comparison respects the vertical/horizontal filtration defining the
   primitive Yoneda class.

Then `Cone(1-phi^*|P)` is a finite perfect replacement, and all Fitting
ideals and the Yoneda connecting morphism may be computed on it.  If the
projector or comparison is only rational, its lattice cone must be added and
primitivity is not automatic.

### Proof

Under hypotheses 3--4, the Riesz splitting and comparison are defined over
the same integral ring.  Mapping cones preserve filtered quasi-isomorphisms,
so the two Frobenius cones are filtered quasi-isomorphic.  Their coherent
cohomology modules are isomorphic, hence have the same Fitting ideals, and
the connecting morphism is preserved by the filtered derived equivalence.
`\square`

The Fredholm determinant alone proves none of hypotheses 4--5.  Like
`Fitt_0`, it records an Euler determinant.  It cannot distinguish the two
modules in (4.1).  Smoothness of a Fredholm spectral curve or a simple
`U_p` eigenvalue therefore does not identify the primitive Katz extension.

## 6. Consequence for `Q=7,p=59`

The four proposed shortcuts now have definite statuses.

1. **Finite Frobenius orbit:** impossible by Theorem 1.1.  The non-CM
   canonical-isogeny chain has no geometric return.
2. **Hecke trace:** finite but insufficient.  It controls the sum of sixty
   `59`-isogeny branches, not the selected canonical branch, and its
   augmentation kernel can contain the primitive class.
3. **Trace/norm descent:** valid only for a finite unit-degree invariant
   descent datum.  The canonical branch does not satisfy it; determinant
   norm loses `Fitt_1` and the Yoneda class in all cases.
4. **Fredholm determinant:** the raw Frobenius orbit shift is not compact.
   A global `U_59` Riesz summand is conditionally usable only with the
   integral filtered comparison of Proposition 5.1.

Thus the Frobenius cone cannot presently be pressed back into the original
fixed `48 x 48` lattice.  The smallest legal finite target is a global
ordinary/Riesz perfect complex together with:

1. an integral projector and declared `U_59`/Frobenius relation;
2. an integral filtered comparison to the regularized Katz packet;
3. the factorial and regularization elementary-modification cones from
   Note 523; and
4. both `Fitt_0`, `Fitt_1`, and the Yoneda connecting morphism after
   specialization.

No theorem cited in Notes 519, 521, or 523 supplies item 2.  Consequently
the existing fixed-fibre `(0^47,1)` Smith block cannot yet be identified
with the Frobenius-depleted Eisenstein--Iwasawa class by Hecke, trace, norm,
finite orbit, or Fredholm compression.

## 7. Source boundary

- Bannai--Kings Lemma 5.7 supplies the geometric operator `1-phi^*`; it
  does not scalarize it after evaluation at a non-Frobenius-fixed fibre.
- Katz's ordinary/Igusa theory supplies the canonical branch and unit-root
  splitting on the marked ordinary tower; it does not make the branch a
  finite orbit.
- Coleman--Buzzard Fredholm/Riesz theory supplies finite-projective slope
  summands for compact `U_p`; it does not compare their integral filtered
  complexes with the selected Katz packet.

These inputs justify the conditional criterion, not its missing comparison
hypothesis.
