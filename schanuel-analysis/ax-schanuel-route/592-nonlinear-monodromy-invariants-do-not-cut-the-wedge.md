# Nonlinear monodromy invariants do not cut the wedge

## Status

`EXPLICIT INVARIANT-RING CLASSIFICATION / FITTING-PLUECKER SATURATION /
DEGENERATE SINGLE-VALUED EXCEPTION`.

Notes 590--591 exclude horizontal linear returns from the Kummer and
double-logarithm systems.  This note tests the remaining possibility: a
nonlinear algebraic function, Fitting ideal, Pluecker rank condition, or
Heisenberg central coordinate whose branch-independent zero locus is
exactly

\[
                         R_{ij}=V_i(\ell_j-A_j)
                                  -V_j(\ell_i-A_i)=0.       \tag{0.1}
\]

At the generic point of the cofactor curve, the answer is again negative
whenever the projected Kummer monodromy moves `R_ij`.  The reason is
geometric rather than linear: every single-valued algebraic incidence is a
union of monodromy orbits, while the hyperplane (0.1) is not orbit-stable.
For full two-dimensional projected monodromy the invariant ring is just the
base field, and the monodromy saturation of the ideal `(R_ij)` is the unit
ideal.

There is one degenerate exception.  If the projected monodromy has rank one
and the wedge row annihilates it, then `R_ij` is single-valued and reduces to
`f(C-c dot A)`.  Its constant `C` is a period/rigidification constant; unless
`C` is proved arithmetic over the fixed field, this does not give the
arithmetic incidence required by Note 588.

## 1. Kummer translation invariants

Let `K_0=Qbar(B)` be the arithmetic function field and let
`K=C(B)` be its complex scalar extension at the chosen embedding. Put

\[
                         x=\ell_i-A_i,\qquad y=\ell_j-A_j. \tag{1.1}
\]

Let `M_ij subset Q^2` be the projected monodromy lattice. Its Zariski
closure `G` acts on `A_K^2=Spec K[x,y]` by translations

\[
                         (x,y)\longmapsto(x,y)+\tau(a,b),
 \qquad (a,b)\in M_{ij},\quad\tau=2\pi i.                \tag{1.2}
\]

Since invariance under a lattice equals invariance under its Zariski
closure for algebraic functions over `K`, there are three cases. Any
incidence defined over `K_0` remains invariant after this scalar extension,
so a no-go over `K` is also a no-go for an arithmetic incidence.

### Rank two

Here `G=G_a^2`.  Its infinitesimal derivations are `partial_x,partial_y`, so

\[
                         K[x,y]^G
 =\ker\partial_x\cap\ker\partial_y=K.                     \tag{1.3}
\]

The same holds in the rational function field:

\[
                         K(x,y)^G=K.                       \tag{1.4}
\]

Thus no nonconstant algebraic single-valued function of the two logarithms
exists.  In particular no such function can have zero locus (0.1).

### Rank one

Let `M_ij` span `m=(a,b) != 0`, and set

\[
                              z=bx-ay.                     \tag{1.5}
\]

After a constant linear change of coordinates the action is translation in
one coordinate.  Therefore

\[
                         K[x,y]^G=K[z],
 \qquad K(x,y)^G=K(z).                                    \tag{1.6}
\]

Write `w=(-V_j,V_i)`, so `R_ij=w dot (x,y)`.  Its zero
hyperplane is `G`-stable if and only if

\[
                         w(m)=V_i b-V_j a=0.               \tag{1.7}
\]

When (1.7) fails, `G` translates `R_ij` through every scalar value and the
invariant ring contains no equation distinguishing `R_ij=0`.  When (1.7)
holds, `[V_i:V_j]=[a:b]` is constant.  Writing
`V_i=fa,V_j=fb`, one has

\[
                         R_{ij}=-fz,
 \qquad z=C-c\cdot A,                                    \tag{1.8}
\]

up to replacing the constant annihilating row `c` by its negative.  Here
`C=c dot ell` is the flat Kummer constant of Note 591.  Since `x,y` in
(1.1) already contain the shift by `A`, the shift is not subtracted twice.

### Rank zero

Both logarithms are single-valued on the chosen geometric component.  The
branch obstruction disappears, but algebraicity and arithmetic descent do
not follow from single-valuedness.  Their values can still be fixed complex
period constants.

## 2. Orbit stability is the complete zero-locus test

Let `Z` be the zero scheme of any single-valued algebraic function, section
of an equivariant coherent sheaf, or determinantal/Fitting construction
formed from the full variation.  Analytic continuation preserves the full
object, hence

\[
                              GZ=Z.                        \tag{2.1}
\]

Conversely the hypersurface `R_ij=0` is stable precisely when

\[
                              w(M_{ij})=0.                 \tag{2.2}
\]

Indeed

\[
                         R_{ij}(h+\tau m)
                         =R_{ij}(h)+\tau w(m).             \tag{2.3}
\]

If one `w(m)` is nonzero, a point of `R_ij=0` is continued to a point where
`R_ij != 0`.  Thus no invariant reduced zero scheme, regardless of the
number or degree of its equations, can equal the wedge hypersurface.

The same argument handles first-order and directional incidences.  If `F`
is single-valued algebraic and `delta` is an algebraic base derivation, then
`delta F` is single-valued.  Its zero set is orbit-stable.  It cannot equal
`R_ij=0` when (2.2) fails.  In particular a nonlinear function cannot have

\[
                         \delta F=uR_{ij}                  \tag{2.4}
\]

with `u` a branch-invariant generic unit unless `w(M_ij)=0`.

## 3. Fitting ideals saturate to the unit ideal

Work at the generic field `K`.  The monodromy saturation of the principal
ideal `(R_ij)` contains, for every `m in M_ij`,

\[
                         R_{ij},\quad R_{ij}+\tau w(m).     \tag{3.1}
\]

If `w(m) != 0`, their difference is a nonzero element of `K`, hence a unit.
Consequently

\[
 \boxed{
 \sum_{m\in M_{ij}}(R_{ij}+\tau w(m))=K[x,y].}            \tag{3.2}
\]

The smallest branch-invariant closed subscheme containing the wedge
hypersurface is therefore the whole logarithmic fibre; the ideal of the
orbit saturation is zero.  Dually, imposing every branch translate as a
simultaneous Fitting equation gives the unit ideal and the empty scheme.
Neither operation recovers `(R_ij)`.

This applies to any presentation matrix whose selected minor is `R_ij`.
Fitting ideals are independent of presentation and commute with the
monodromy automorphisms.  If the rank-drop locus were exactly `R_ij=0`, it
would have to be invariant, contradicting Section 2.  Adding rows, taking
higher minors, or multiplying minors only replaces the noninvariant
hyperplane by its orbit union or orbit intersection.

At a `Qbar`-generic point, every nonzero element `w(m) in Qbar(B)` is a
local unit.  Hence allowing coefficients that vanish at special algebraic
points does not change the generic conclusion.

## 4. Pluecker rank conditions give the same criterion

Vectorially put

\[
                         R=V\wedge(\ell-A).                \tag{4.1}
\]

Its coordinates are the `2 x 2` Pluecker minors of the matrix

\[
                         P=\begin{pmatrix}V\\ \ell-A\end{pmatrix}.         \tag{4.2}
\]

The condition `R=0` is `rank P<=1`.  Under a branch translation,

\[
                         R\longmapsto R+\tau V\wedge m.    \tag{4.3}
\]

Therefore the full Pluecker rank locus is branch invariant if and only if

\[
                         V\wedge M=0,
 \quad\text{equivalently}\quad M\subset K V.              \tag{4.4}
\]

For a full logarithmic branch lattice this is impossible.  The ideal of all
Pluecker minors then has unit monodromy saturation by the same subtraction
as (3.1).  Pluecker relations such as `V wedge R=0` are tautologies in the
ambient wedge representation; they do not define the selected collision.

Thus a coherent determinantal formulation does not repair branch descent.
It makes the orbit-instability coordinate-free.

## 5. Genuine Heisenberg monodromy has only constant period invariants

Use upper-triangular Heisenberg coordinates

\[
 g(x,y,z)=
 \begin{pmatrix}
 1&x&z\\0&1&y\\0&0&1
 \end{pmatrix}.                                           \tag{5.1}
\]

Left continuation by `g(a,b,c)` is

\[
 (x,y,z)\longmapsto(x+a,y+b,z+c+ay).                      \tag{5.2}
\]

If two independent horizontal monodromies have nonzero commutator, their
Zariski closure contains the central subgroup and is the full Heisenberg
group.  The infinitesimal left-action derivations may be taken as

\[
                         D_x=\partial_x+y\partial_z,
 \qquad D_y=\partial_y,
 \qquad D_z=\partial_z.                                   \tag{5.3}
\]

Their common kernel is

\[
                         K[x,y,z]^{H}=K,
 \qquad K(x,y,z)^H=K.                                    \tag{5.4}
\]

Equivalently, left translation is transitive on the Heisenberg period
torsor.  The central coordinate `z` is not invariant: central monodromy
translates it.  The commutator is invariant only as a structural parameter
of the representation, not as a solution coordinate whose zero can detect
`R_ij`.

Under conjugation the center is fixed, but period continuation acts by left
or right multiplication, not conjugation.  Replacing continuation by
conjugation therefore creates a spurious central invariant.

The Fitting loci of the fixed commutator operator measure whether the
monodromy representation is abelian or whether its central rank drops.
Those conditions depend on the connection/representation matrices.  They
do not depend on the selected solution coordinate `ell-A` and cannot have
zero locus (0.1) without inserting that coordinate noninvariantly.

## 6. Abelian depth two leaves only a flat central constant

For commuting Kummer monodromy, Note 572 classifies the depth-two layer by
a symmetric bilinear form.  In suitable solution coordinates the central
period transforms by linear and quadratic expressions in the logarithms.
Solving the two commuting locally nilpotent invariance equations subtracts
the corresponding quadratic shuffle term.  Any surviving central invariant
is a flat integration constant.

This is the depth-two analogue of (1.8).  It can label an orbit of the
period torsor, but its value is not fixed by the algebraic connection.  An
equation involving that constant is defined over the arithmetic coefficient
field only after an arithmetic rigidification of the constant.  Moreover,
its derivative is zero; it cannot have directional zero locus precisely
`R_ij=0`.

The ordered double logarithm of Note 590 illustrates the distinction.  Its
central coordinate changes by lower logarithms.  A single-valued completion
either retains a flat period constant or introduces conjugates and becomes
real analytic.  The latter is not a holomorphic algebraic coherent section
and cannot feed the arithmetic constructibility argument of Note 588.

## 7. The degenerate single-valued exception is not yet arithmetic

Assume rank-one projected monodromy and (1.7).  Then `R_ij` is genuinely
single-valued and has the form

\[
                         R_{ij}=f(C-c\cdot A).              \tag{7.1}
\]

There are now two separate field-of-definition questions.

1. The row `c`, functions `f,A`, and connection may be defined over the
   fixed number field `F`.
2. The flat constant `C=c dot ell` is a period of the selected Betti--de
   Rham solution and need not lie in `Fbar`.

Thus (7.1) defines a divisor over `F(C)`, not necessarily over `F`.  If `C`
is chosen from the selected `Qbar`-generic point, the construction is the
forbidden endpoint rigidification of Note 582.  To activate the generic-zero
argument one must independently prove that `C` is an arithmetic constant or
torsion period and that the resulting divisor is defined over `F`.

If those statements are proved, the exception is useful: the algebraic
single-valued section (7.1) has the exact wedge zero.  They do not follow
from nonlinear invariant theory, Fitting ideals, or the depth-two
connection.

## 8. Finite-level norms and theta determinants

Taking a product over finitely many branch translates gives

\[
                         N_S(R)=\prod_{m\in S}
                         (R+\tau w(m)).                    \tag{8.1}
\]

Its zero locus is the union of the translated hyperplanes, not `R=0`.
It is invariant only under the finite permutation group actually preserving
`S`; the characteristic-zero Kummer lattice has no finite orbit on the
affine line when `w(M) != 0`.  Passing to more levels enlarges the union and
approaches the orbit saturation of Section 3.

Theta multiplication and interpolation determinants can package such
finite products or minors, but cannot change this invariant-theoretic fact.
A determinant descending under the full branch group has an orbit-stable
rank locus.  It cannot isolate one nonstable translate without selecting a
branch or characteristic depending on the endpoint.

## 9. Verdict

`CLASSIFIED`: for full two-dimensional projected Kummer monodromy,
`K[x,y]^G=K`; for rank one it is the polynomial ring in the single
annihilating linear coordinate.

`PROVED`: every algebraic single-valued zero scheme, coherent Fitting locus,
and Pluecker determinantal incidence is monodromy invariant.  It can equal
`R_ij=0` only if `w(M_ij)=0`.  Otherwise the simultaneous translated ideal
is the unit ideal and the orbit saturation is the whole fibre.

`PROVED`: genuine full Heisenberg left monodromy also has only constant
algebraic invariants.  Its central coordinate is translated, while its
commutator is representation data rather than the moving residual.

`DEGENERATE EXCEPTION`: rank-one monodromy annihilated by the wedge row gives
the single-valued form `f(C-c dot A)`.  It is arithmetic only after a new
field-of-definition or torsion theorem for `C`.

`OPEN`: construct a genuinely relative arithmetic incidence whose full
monodromy orbit is intrinsic and whose pullback to the circuit is the wedge
zero without choosing a logarithmic branch.  No polynomial invariant,
Fitting ideal, Pluecker minor, or standard central coordinate of the tested
Kummer/Heisenberg systems has this property.
