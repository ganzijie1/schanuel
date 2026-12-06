# The Leray edge requires a genuinely relative K2 class

## Status

`PROVED LERAY-BIDEGREE OBSTRUCTION / PRECISE RELATIVE NORMAL-FUNCTION
TARGET`.

Note 583 shows that the Deligne realization of the base mixed symbol has
zero restriction to every point. This note locates the stronger obstruction
in the Leray filtration for a family `pi:X->B`. The base class occupies
bidegree `(2,0)`, whereas the first normal-function edge in total degree two
occupies `(1,1)`. No Leray differential carries the former to the latter.
Ordinary relative correspondences preserve the base filtration degree, and
therefore cannot perform the required promotion.

The smallest possible replacement is a genuinely relative motivic class
whose primary fibre class vanishes but whose `(1,1)` Abel--Jacobi edge is
nonzero. A Kodaira--Spencer map can control the infinitesimal invariant of
such an existing edge class; it cannot create the edge class from the base
symbol.

## 1. Absolute-Hodge Leray indexing

Work over a smooth open curve `B` on which `pi:X->B` is smooth, and use
rational coefficients to avoid irrelevant integral torsion. In mixed Hodge
modules, or equivalently on the smooth locus in admissible variations, the
absolute-Hodge Leray spectral sequence has the form

\[
 E_2^{a,b}
 =\operatorname {Ext}_{\operatorname {MHM}(B)}^a
   \bigl(\mathbf Q_B(0),R^b\pi_*\mathbf Q_X(p)\bigr)
 \Longrightarrow
 H_{\mathcal H}^{a+b}(X,\mathbf Q(p)).                    \tag{1.1}
\]

Write `L` for its decreasing Leray filtration. If a class of total degree
`n` has zero primary fibre class, it lies in `L^1`; its first possible
normal-function invariant is

\[
 \operatorname {gr}_L^1
 H_{\mathcal H}^{n}(X,\mathbf Q(p))
 \longrightarrow E_\infty^{1,n-1}.                       \tag{1.2}
\]

For the higher `K_2` degree of Notes 577 and 583, `p=2` and `n=2`.
Consequently the minimal normal-function slot is

\[
 \boxed{
 E_2^{1,1}
 =\operatorname {Ext}_{\operatorname {VMHS}(B)}^1
   \bigl(\mathbf Q_B(0),R^1\pi_*\mathbf Q_X(2)\bigr).}   \tag{1.3}
\]

This is the higher-cycle analogue of the usual Abel--Jacobi edge
`E_2^{1,2p-1}` for an ordinary codimension-`p` cycle. More generally a
relative higher cycle in `CH^p(X,n)` has total Deligne degree `2p-n`, and
its first normal-function slot is

\[
                         E_2^{1,2p-n-1}.                  \tag{1.4}
\]

## 2. The base symbol lies one Leray column too deep

Let

\[
             \xi\in H_{\mathcal H}^2(B,\mathbf Q(2))      \tag{2.1}
\]

be the Deligne realization of the mixed base symbol. For connected fibres,
the pullback `pi^*xi` is induced by the unit into the `R^0` summand. In
(1.1) it therefore lies in

\[
 E_2^{2,0}
 =\operatorname {Ext}_{\operatorname {MHM}(B)}^2
   \bigl(\mathbf Q_B(0),R^0\pi_*\mathbf Q_X(2)\bigr),     \tag{2.2}
\]

and hence in `L^2`. Its image in the normal-function quotient `L^1/L^2`
is zero. This refines the pointwise vanishing in Note 583: the pulled-back
class does not merely have zero fibre restriction; it has no
Leray-level-one Abel--Jacobi component.

The cohomological Leray differential has bidegree

\[
                         d_r:(a,b)\longmapsto(a+r,b-r+1).  \tag{2.3}
\]

There is therefore no differential

\[
                              (2,0)\longrightarrow(1,1).  \tag{2.4}
\]

Indeed no `d_r`, `r>=2`, enters `(1,1)` from a nonnegative base column.
The only differential which can touch `(2,0)` from the relative direction
at the first stage is

\[
                              d_2:E_2^{0,1}\longrightarrow E_2^{2,0}.
                                                                  \tag{2.5}
\]

Thus a base class can at most occur as the *obstruction* or transgression of
a relative invariant. Inverting (2.5) would require a noncanonical choice
of preimage and null-homotopy; that preimage does not survive the spectral
sequence. It is not a canonical map from (2.2) to (1.3). For a smooth
projective morphism the decomposition theorem gives Leray degeneration in
the underlying geometric realization, so this proposed transgression is
absent there as well.

## 3. Why pull, cup, push, and external product remain in column two

Let `T` be an ordinary `B`-linear algebraic correspondence assembled from
pullback, cup product with a fixed relative algebraic class, and proper
pushforward. Such operations are compatible with regulators and the Leray
filtration. In particular,

\[
                         T(L^a)\subseteq L^a,              \tag{3.1}
\]

up to any explicitly displayed additional base class, which can only
increase the filtration index. Relative pushforward changes fibre degree
and Tate twist, not the base column `a`.

If `gamma` is a fixed class whose Leray leading term is in column zero, then

\[
              \operatorname {gr}_L(\pi^*\xi\smile\gamma)
              \in E_*^{2,*}.                              \tag{3.2}
\]

It cannot acquire an `E_*^{1,*}` component. Fibrewise this is the same
functoriality calculation as in Note 583:

\[
 i_b^*r_{\mathcal D}\bigl(T(\xi)\bigr)
 =T_b\bigl(i_b^*r_{\mathcal D}(\xi)\bigr)=T_b(0)=0.       \tag{3.3}
\]

Injectivity or full faithfulness of `T` does not help: zero remains zero,
and column two remains column two. A construction can evade (3.1) only by
introducing a boundary map, a relative cone, or a chosen null-homotopy that
is not an ordinary operation on the absolute cohomology class. That is new
relative data, not a more elaborate fixed external product.

## 4. Kodaira--Spencer controls an existing edge; it does not create one

Put

\[
                         \mathcal H=R^1\pi_*\mathbf Q(2).  \tag{4.1}
\]

A class in (1.3) is an extension of admissible variations

\[
 0\longrightarrow\mathcal H\longrightarrow\mathcal E
 \longrightarrow\mathbf Q_B(0)\longrightarrow0.          \tag{4.2}
\]

Choose a local Hodge-compatible lift `e` of `1`. Its Gauss--Manin
derivative gives the infinitesimal invariant

\[
 [\nabla e]\in
 \frac{\ker\bigl(\nabla:\Omega_B^1\otimes F^{-1}\mathcal H
             \to\Omega_B^2\otimes F^{-2}\mathcal H\bigr)}
      {\nabla(F^0\mathcal H)},                             \tag{4.3}
\]

with the evident simplification on a curve. The Kodaira--Spencer or Higgs
field enters (4.3) through the Hodge-graded part of `nabla`. It can make an
already existing normal function vary and can make its infinitesimal
invariant nonzero. It preserves the relative cohomological index `b` and
does not supply a map from `(2,0)` to `(1,1)`.

Compatibility with the regulator identity of Note 577 requires more than a
nonzero Kodaira--Spencer map. There must be a horizontal algebraic
coefficient morphism

\[
                         \lambda:\mathcal H\longrightarrow\mathcal L       \tag{4.4}
\]

to the circuit coefficient line, and a relative edge class `eta` satisfying

\[
                         \lambda_*\delta(\eta)=-R\nu       \tag{4.5}
\]

in the same filtered de Rham complex, including the algebraic correction of
Note 577. If `lambda` is merely an analytic moving frame, then

\[
             \nabla(\lambda(e))=\lambda(\nabla e)+(\nabla\lambda)(e),       \tag{4.6}
\]

and the second term destroys (4.5). Non-isotriviality by itself therefore
does not type the required coefficient.

Even (4.5) identifies only the infinitesimal invariant. If the filtered
extension, quotient, and coefficient map descend to the fixed number field,
the generic-point argument of Note 588 can already be decisive. Without
that arithmetic coherent-sheaf descent, it says only that the projected
normal function is critical and the value-zero problem of Note 582 remains.

## 5. Vanishing cycles can add a relative class only at the price of new data

On the smooth locus `B`, the family is locally acyclic and its vanishing
cycles are zero. A degeneration along an algebraic boundary `D` supplies a
nearby/vanishing-cycle triangle and connecting morphisms which can change
cohomological degree. Such a connecting morphism is a legitimate source of
the relative or secondary data excluded from the ordinary calculation in
Section 3.

It does not turn the base symbol into (1.3) formally. It instead requires:

1. a nonzero boundary or vanishing-cycle class;
2. a connecting morphism whose restriction to `B` gives an admissible
   extension by `R^1 pi_* Q(2)`;
3. a horizontal coefficient map satisfying (4.5); and
4. an arithmetic rigidification controlling the resulting extension value.

Vanishing cycles supported at the boundary determine residues and monodromy,
not an arbitrary holomorphic coefficient on `B`. Matching their extension
to `-R nu` is a new theorem. Nor can one put the discriminant through the
selected `Qbar`-generic point over the fixed number field: a proper
`F`-defined discriminant cannot contain that point. If it did, it would
contain the whole irreducible base and there would be no smooth variation at
the selected point.

Thus nontrivial vanishing cycles are a possible source for a genuinely
relative class, but not a mechanism which bypasses the `(2,0)` versus
`(1,1)` obstruction.

## 6. Minimal nonzero target

The smallest construction compatible with the mixed-symbol degree is a
relative motivic class, schematically

\[
                         \zeta\in CH^2(X,2)_{\mathbf Q},    \tag{6.1}
\]

with the following properties.

1. Its primary fibre class in `E_2^{0,2}` vanishes, so its regulator belongs
   to `L^1`.
2. Its first edge

   \[
   \operatorname {AJ}_B(\zeta)
       \in \operatorname {gr}_L^1 H_{\mathcal H}^2(X,\mathbf Q(2))
       \simeq E_\infty^{1,1},                              \tag{6.2}
   \]

   is nonzero and is represented at the `E_2` page by a class in
   `Ext^1_VMHS(B)(Q_B(0),R^1 pi_*Q_X(2))`. Here `E_infty` is a graded
   subquotient of `E_2`, not asserted to be a canonical subgroup of it.
3. This edge is not the pullback or fixed external product of the base
   symbol; its `L^2` component is separated from (6.2).
4. A horizontal map (4.4) sends its infinitesimal invariant exactly to
   `-R nu`, with the correction and period lattice included.
5. Either its projected infinitesimal invariant has the arithmetic
   coherent-sheaf descent and strict unit-times-`R` identity of Note 588, or
   its value has the arithmetic rigidification and zero criterion of Note
   579.

The minimal nonzero spectral-sequence bidegree is therefore precisely
`(1,1)`. The regulator one-form `-R nu` is compatible with that bidegree as
an infinitesimal invariant, but it does not construct the edge class and it
does not determine its integration constant.

## 7. Verdict

`PROVED`: the base `K_2` Deligne class pulls into Leray bidegree `(2,0)`;
the desired total-degree-two normal-function edge is `(1,1)`. No Leray
differential goes from the former to the latter.

`PROVED`: ordinary `B`-linear pull/cup/push correspondences and fixed
external products preserve the base filtration column and therefore cannot
create the missing edge.

`PROVED`: Kodaira--Spencer controls the infinitesimal invariant of an
already constructed `(1,1)` extension. Vanishing cycles can contribute
only through a new boundary/relative class and an explicit connecting map.

`OPEN`: construct (6.1)--(6.2), a horizontal coefficient morphism satisfying
(4.5), and either arithmetic infinitesimal descent (Note 588) or arithmetic
value rigidification (Note 579). This is the precise content that the phrase
"relative suspension" must carry.
