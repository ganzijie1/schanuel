# Note 2103. Separating Dehn twists are invisible to the two-step path torsor

## 1. The tempting compact-type construction

The two-dimensional Tate quotient of Note 2092 suggests degenerating a
genus-three curve of compact type into three elliptic components.  There
are two disjoint separating nodes, and their associated classes look like
the elliptic polarization directions

\[
 \omega_1,\qquad\omega_2.
\]

It is tempting to claim that the two commuting separating Dehn twists give
two direct central residues in the two-step path torsor.  The Johnson
filtration shows that this is false at the required depth.

## 2. Action on the two-step nilpotent quotient

Let \(\pi\) be a surface group and let

\[
 \Gamma_1\pi=\pi,\qquad
 \Gamma_{k+1}\pi=[\pi,\Gamma_k\pi].
\]

The universal two-step nilpotent quotient is

\[
 E=\pi/\Gamma_3\pi,                                  \tag{2.1}
\]

with center

\[
 \Gamma_2\pi/\Gamma_3\pi.
\]

For an element \(\varphi\) of the Torelli group, its action on (2.1) is
measured by the first Johnson homomorphism

\[
 \tau(\varphi):
 H\longrightarrow\Gamma_2\pi/\Gamma_3\pi,\qquad
 [x]\longmapsto[\varphi(x)x^{-1}].                   \tag{2.2}
\]

The Johnson kernel is precisely the kernel of this action.  Separating
Dehn twists lie in the Johnson kernel.  Therefore, for every separating
twist \(T_c\),

\[
 \boxed{T_c|_{\pi/\Gamma_3\pi}=\operatorname{id}.}   \tag{2.3}
\]

Equivalently, its logarithm has no degree-one-to-degree-two Johnson block.

## 3. Direct commutator calculation

If \(c\) bounds a genus-one subsurface, then in the surface group

\[
 c=[a,b]\in\Gamma_2\pi.
\]

Modulo \(\Gamma_3\pi\), the class of \(c\) is central.  Conjugating a
generator \(x\) by \(c\) gives

\[
 cxc^{-1}x^{-1}=[c,x]\in\Gamma_3\pi,                 \tag{3.1}
\]

which is trivial in (2.1).  This is the elementary reason behind (2.3).

The separating twist becomes visible at the next Johnson level, where
\([c,x]\) survives in

\[
 \Gamma_3\pi/\Gamma_4\pi.
\]

That is a weight \(-3\) effect, not the weight \(-2\) Tate center used by
the real biextension with weights \(0,-1,-2\).

## 4. Consequence for two compact-type nodes

Two disjoint separating twists commute, as required for local
normal-crossing monodromy.  But each of them is already trivial on the
two-step quotient.  Their direct central residue matrix is therefore

\[
 C=0                                                  \tag{4.1}
\]

in the length-two path torsor.  In particular it cannot have rank two
before quotienting the old Tate line.

Thus the compact-type degeneration

\[
 E_1\cup E_2\cup E_3
\]

does provide two rational Tate classes in the limiting Hodge structure,
but the two separating local monodromies do not move those classes at the
two-step level.  Availability of target Tate lines is not the same as a
nonzero residue in those lines.

## 5. Moving endpoints are a different source

The conclusion above concerns the mapping-class action of a pure
separating Dehn twist on a based surface group.  A path torsor with moving
endpoints can acquire additional point-pushing or braid monodromy.

If a marked endpoint crosses the vanishing cycle, transport can multiply
the path by a nontrivial group element even when the mapping-class action
on \(\pi/\Gamma_3\pi\) is trivial.  Such a contribution must be calculated
as marked-point monodromy; it cannot be attributed to the separating Dehn
twist itself.

This distinction gives an exact requirement:

> Any depth-two boundary construction using compact-type nodes must exhibit
> a nonzero point-pushing matrix on the two central Tate quotients.  The
> unpointed degeneration contributes zero.

## 6. Remaining depth-two options

There are now only two possible depth-two sources.

1. **Nonseparating nodes.** Their Picard--Lefschetz transformations act
   nontrivially on \(H\).  Disjoint vanishing cycles still give commuting
   nilpotents, so Note 2102 forbids a local Heisenberg commutator; one must
   compute a direct quotient residue.
2. **Point-pushing/braid monodromy.** Global moving-point loops can be
   nonabelian and Hain's path-torsor commutator applies.  To use it at a
   boundary, one needs an explicit marked stable curve and a calculation
   of the induced action on the two-step torsor.

Passing to \(\pi/\Gamma_4\pi\) would make separating twists visible, but it
introduces weight \(-3\) and leaves the \(0,-1,-2\) real-biextension theorem.
That is a distinct, deeper route.

## 7. Verification

Run:

    python tools/check-note2103-separating-twist-depth.py

The checker verifies that conjugation by a degree-two element is trivial
modulo degree three and first appears in degree three.

## Reference

The Johnson filtration is defined by the action of the mapping class group
on the quotients \(\pi/\Gamma_{j+1}\pi\); separating twists generate the
Johnson kernel and have vanishing first Johnson homomorphism.
