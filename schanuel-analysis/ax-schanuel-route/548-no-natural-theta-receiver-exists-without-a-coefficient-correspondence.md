# No natural theta receiver exists without a coefficient correspondence

## Status

`BASE-TYPING NO-GO / NATURALITY NO-GO / MINIMAL POSITIVE DATA`.
For an arbitrary defect-one circuit `W`, the moving cofactor line and a Katz
theta/Gauss--Manin lattice live on different bases and in different
coefficient categories.  If no morphism, correspondence kernel, or common
realization object is supplied, there is no naturally defined nonzero map
between them.

This is stronger than saying that no useful formula is known.  Under the
standard naturality requirement, the automorphism groups of the unframed
theta lattice and of the residual presentation force every proposed linear
receiver or pairing to be zero.  Pulling both objects to a product base avoids
the type error but gives an external tensor product, whose determinant is
adelically neutral by Note 428.

The no-go does not say that a deliberately framed comparison is impossible.
It identifies the minimum extra datum: a common base change together with a
nonzero coefficient morphism, or equivalently a correspondence kernel that
produces such a morphism.  To transport the primitive theta extension rather
than only a line, one needs the two coefficient maps and the pullback/pushout
identity of Note 518.

## 1. The two objects are not initially on one base

On an algebraic open `U subset W`, let

\[
 \Phi_W:\mathcal O_U^n\longrightarrow\Omega^1_{U/\overline{\mathbf Q}},
 \qquad e_i\longmapsto d\log y_i-dx_i,                    \tag{1.1}
\]

and let

\[
 \mathcal C_W=\ker\Phi_W                                  \tag{1.2}
\]

be the rank-one cofactor line.  It is algebraic and nonconstant by Notes 430,
431, and 433.

The Katz/Eisenstein object instead lives on an ordinary modular base `M`, or
on an Igusa/level/weight cover of it.  Write schematically

\[
 \mathcal J_\theta\in\operatorname {Coh}(M)
\]

for its integral defect lattice, with Gauss--Manin connection, Frobenius,
filtration, torsion sections, and moment maps when those structures have been
constructed.

Without a base morphism

\[
 f:U\longrightarrow M,                                    \tag{1.3}
\]

the expression

\[
 \operatorname {Hom}_U(\mathcal C_W,f^*\mathcal J_\theta)
\]

is not defined.  A map to the coarse `j`-line is not automatically (1.3):
one needs the elliptic family, level structure, ordinary/Igusa data, and the
chosen integral lattice on which Katz's operators act.

One can always pull the two objects to `U x M`, but this gives

\[
 \operatorname {pr}_U^*\mathcal C_W
 \quad\text{and}\quad
 \operatorname {pr}_M^*\mathcal J_\theta.                 \tag{1.4}
\]

No contraction is supplied.  Their automatic combination is an external
tensor product.  Every determinant then factors into circuit and theta
determinants, so the theta factor pays its own archimedean and denominator
cost by the product formula, exactly as in Note 428.

## 2. The theta-automorphism no-go

The type problem persists even if the theta lattice is made constant on `U`.

### Theorem 2.1 (an unframed external lattice selects no receiver)

Let `A` be a characteristic-zero domain, let `C` be an invertible `A`-module,
and let `J` be a finite locally free `A`-module of positive rank.  Suppose a
rule constructed only from the circuit data and the *unframed* module `J` is
natural under every automorphism of `J`.  Then each of the following natural
maps is zero:

\[
 C\longrightarrow J,
 \qquad J\longrightarrow C,
 \qquad C\otimes J\longrightarrow A.                    \tag{2.1}
\]

The same holds integrally over a 2-torsion-free ring when the automorphism
`-id_J` is available.

### Proof

For a proposed `tau:C->J`, naturality under `g in GL(J)` says
`g tau=tau`.  Taking `g=u id_J` gives `(u-1)tau=0`.  Over a
characteristic-zero domain choose `u != 1`; after passing to the fraction
field this forces `tau=0`, hence `tau=0` over `A`.  The equations
`sigma g=sigma` and `b(c,gj)=b(c,j)` prove the other two assertions.  Over a
2-torsion-free integral lattice, `g=-id_J` already suffices. `square`

This is the family version of Note 515.  A Kummer or circuit class can select
a horizontal coordinate, but it cannot select a primitive vector in an
external theta quotient while the full `GL(J)` symmetry is retained.  A
Smith profile gives the existence of a defect line; it does not orient that
line as a receiver for `C_W`.

## 3. The residual-presentation no-go

There is an independent symmetry on the circuit side.  Abstract the
logarithmic differential matrix as a surjection

\[
 \Phi:V\longrightarrow E,
 \qquad \operatorname {rank}V=n,\quad\operatorname {rank}E=n-1, \tag{3.1}
\]

with `C=ker Phi`.  Replacing the residual generators by another basis sends
`Phi` to `Phi g^(-1)` for `g in GL(V)` and identifies the kernel through `g`.

### Theorem 3.1 (no presentation-free contraction to a trivial carrier)

Let `T` be an external coefficient module on which changes of residual
presentation act trivially.  A linear rule

\[
 \alpha_\Phi:\ker\Phi\longrightarrow T                  \tag{3.2}
\]

which is natural under `GL(V)` and depends only on the isomorphism class of
the presentation is zero.

### Proof

Pass to the function field, where the exact sequence
`0->C->V->E->0` splits.  Its stabilizer contains an automorphism `g` which
acts by `lambda` on `C`, acts identically on a chosen complement, and hence
satisfies `Phi g=Phi`.  It is therefore an automorphism of the *same*
presentation.  Naturality gives `alpha g=alpha`, whereas linearity gives
`alpha g=lambda alpha` on `C`.  Choosing `lambda !=1` forces `alpha=0` over
the function field, hence over the original torsion-free coefficient ring.
`square`

For the actual exponential coordinates, arbitrary `GL_n` changes need not
preserve the labeled exponential-group structure.  The theorem is therefore
a no-go for a *presentation-independent* construction, not a prohibition on
using labels.  If a proposal chooses a coordinate subset, a theta vector, or
a tensor carrying the matching central character, that choice is precisely
additional framing data and must be included in its arithmetic height and
base-change audit.

This also explains the role of Note 431.  The moving line `C_W subset K^n`
has no fixed rational direction, and Note 433 rules out a fixed algebraic
direction.  Identifying it with one constant theta vector cannot be natural
on all circuits.

## 4. A common Tannakian category is not by itself a bridge

Suppose theta and circuit objects `T_theta,T_circ` are placed in one neutral
Tannakian category with fibre functor `omega` and Tannaka group `G`.  Then

\[
 \operatorname {Hom}(T_\theta,T_{\rm circ})
 =\operatorname {Hom}(\omega T_\theta,omega T_{\rm circ})^G. \tag{4.1}
\]

Thus a realization category transports an already existing invariant
morphism; it does not manufacture one.  If the two representations have no
common constituent of the required character, the Hom group is zero.  If it
is nonzero but has dimension greater than one, the category still does not
choose a distinguished vector without further framing.

The same point applies to exponential motives.  They give a valid complex
period category for `exp(-x)`, but no currently constructed invariant tensor
identifies the framed matrix coefficient `y exp(-x)-1` with the primitive
Katz defect lattice.  Ordinary logarithm/Poincare data do not supply it:
Note 488 proves that the strongest length-three connection built only from
the cofactor and logarithmic forms is algebraically gauge-split.

Therefore each phrase below is insufficient on its own:

- "both objects are motivic";
- "both have de Rham realizations";
- "both lie in a Tannakian category"; or
- "their periods have the same numerical value".

One must exhibit the invariant morphism or Ext class before applying
realization functors.

## 5. The raw Gauss pullback is not the Katz bridge

Note 474 constructs homogeneous polynomials

\[
 \widetilde G_k(C_a,C_b)
\]

from two chosen cofactor coordinates.  This is a legitimate pullback of a
raw polynomial family along a chosen rational map to `P^1`.  It avoids the
external-tensor no-go because the entries genuinely depend on `C_W`.

It does not contradict the present theorem.  The construction chooses
`(C_a,C_b)`, has no full `PGL_n` descent, and does not produce an elliptic
scheme, level-14 torsion basis, Igusa trivialization, Katz measure lattice,
or Gauss--Manin/Frobenius comparison on `W`.  Its Bernoulli antidiagonal
normalization is not a source/target bundle rescaling.  Thus it is a raw
algebraic cofactor polynomial, not a natural receiver for the primitive
Katz lattice.

## 6. Minimum sufficient additional data

There are three equivalent levels at which a legal comparison may be added.

### 6.1 Direct modular pullback

On an open `U subset W`, supply:

1. a morphism `f:U->M` classifying the required ordinary elliptic family,
   level structure, and integral Katz lattice; and
2. a nonzero, generically primitive coefficient morphism

   \[
   \alpha:\mathcal C_W\longrightarrow f^*\mathcal J_\theta
   \quad\text{or}\quad
   \beta:f^*\mathcal J_\theta\longrightarrow\mathcal C_W^\vee. \tag{6.1}
   \]

The map `f` solves the base typing; `alpha` or `beta` breaks both automorphism
obstructions.  Neither can be omitted.  Compatibility with connection,
Frobenius, filtration, and integral lattices must be proved rather than
inferred from the underlying coherent map.

### 6.2 A correspondence with a kernel

Instead of a direct map, supply a correspondence

\[
 U\xleftarrow{q}Z\xrightarrow{r}M                         \tag{6.2}
\]


and a specified integral kernel `K_Z` for which the pull--tensor--push object

\[
 \mathcal T_Z=Rq_*(r^*\mathcal J_\theta\otimes K_Z)       \tag{6.3}

\]

is defined and base-change compatible, together with a nonzero morphism
`C_W->H^i(T_Z)` or its dual.  A bare algebraic correspondence is insufficient:
the kernel, cohomological degree, trace map, integral lattice, and pairing are
the data that select the receiver.

### 6.3 A common realization category

Supply objects `T_theta,T_circ` in one integral realization category and an
explicit invariant morphism

\[
 T_\theta\longrightarrow T_{\rm circ}                   \tag{6.4}
\]

whose relevant realization is (6.1).  The morphism, not merely the category,
is the additional datum.

These data are sufficient only to define a nonzero line-level bridge.  The
stronger bridge required by Note 547 must retain the theta Yoneda extension.

## 7. Minimum Ext bridge for the revised Ax route

Use the notation of Note 518:

\[
 e_\theta\in\operatorname {Ext}^1(P_\theta,J_\theta),
 \qquad L_{\rm circ}=\mathcal C_W\ \text{or its declared dual}. \tag{7.1}
\]

After one of the base changes in Section 6, the minimum well-typed datum is

\[
 b:P_{\exp}\longrightarrow f^*P_\theta,
 \qquad
 a:f^*J_\theta\longrightarrow L_{\rm circ},              \tag{7.2}
\]

and the identity

\[
 e_{\rm circ}=a_*b^*e_\theta.                             \tag{7.3}
\]

For Target FP or PF of Note 547, one must additionally prove:

1. `(7.3)` is nonzero and primitive in the integral category;
2. it splits after inverting the declared circuit Jacobian minor or
   discriminant;
3. its complex framed quotient is a controlled unit times the selected
   exponential residual coefficient;
4. its determinant or Schur complement is exactly `u M_I`, with `u` having
   the required bounded valuation or global height; and
5. the construction is compatible with the selected exponential sheet.

The local construction of Note 515 supplies (7.3) only after a theta framing
`iota_Q` is explicitly chosen.  Eisenstein--Iwasawa/polylogarithm theory is
the best current source for `e_theta`, but no known theorem supplies the map
`a` to the moving circuit line or the complex identification in item 3.

## 8. Verdict

**NO-GO.**  In the absence of a map from `W` to the modular/elliptic base, a
kernel correspondence, or a common realization morphism, the Katz
theta/Gauss--Manin lattice cannot naturally receive the moving cofactor line.
The objects are on different bases; product pullback is external and neutral;
and `GL(J_theta)` plus residual-presentation symmetry forces every unframed
linear receiver to vanish.

**MINIMUM POSITIVE TARGET.**  Construct either `(f,alpha)`, `(Z,K_Z,alpha)`,
or an invariant morphism (6.4), and then refine it to the two maps `(a,b)` of
(7.2) carrying the primitive theta extension by (7.3).  This is the first
point at which the exact Schur-complement identity demanded by Note 547 is
well typed.  Further Katz packet computation without this coefficient
correspondence cannot close the Ax--Schanuel bridge.
