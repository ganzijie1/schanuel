# Note 1797. Bounded toric image support forces a generic coset, not a fixed arithmetic envelope

## 1. Scope and result

Let `k` be an algebraically closed field of characteristic zero and let

\[
 V\subset \mathbf G_a^a\times\mathbf G_m^n             \tag{1.1}
\]

be irreducible.  Write `B` for the closure of its additive projection and
`K=k(B)`.  The generic torus fibre is a `K`-subvariety

\[
                         W\subset T_K,\qquad T=\mathbf G_m^n. \tag{1.2}
\]

This note proves the following strongest safe extension of Note 1792.

> **Generic-coset theorem.**  Suppose `W` is geometrically irreducible of
> dimension `d`.  For an unbounded set of positive integers `q`, assume the
> reduced image `[q]W` is cut out set-theoretically over `\bar K` by Laurent
> equations whose Newton polytopes, after individual monomial translations,
> lie in one fixed bounded polytope of the fixed character lattice `Z^n`.
> Then `W_(\bar K)` is a coset of a `d`-dimensional subtorus of `T`.

In particular, if `d>0`, the generic fibre, and hence `V`, has a
positive-dimensional vertical torus stabilizer.  If the geometric generic
fibre is merely reduced with finitely many components, the same argument
makes it a finite union of cosets.  Because subtori of the split torus are
defined by integer characters, Galois-conjugate components have the same
subtorus direction.

The conclusion lives over the function field `K`.  The coset constants may
be nonconstant rational functions on `B`.  Therefore the theorem does
**not** construct one fixed low-dimensional `\overline Q`-envelope containing
the mixed power images.  Section 6 gives an exact counterexample to that
extra inference.

## 2. Exact degree of a toric power image

First work over an algebraically closed characteristic-zero field `L` and
let `W subset T_L` be geometrically irreducible of dimension `d`.  Put

\[
 S=Stab_T(W),\qquad S_q=S\cap\mu_q^n.                  \tag{2.1}
\]

The deck group of `[q]` is `mu_q^n`.  For a generic `w in W`, a second point
of `W` above `[q]w` is `zeta w`.  If `zeta` does not stabilize `W`, then

\[
                         W\cap\zeta^{-1}W             \tag{2.2}
\]

is proper.  There are only finitely many deck elements, so a generic `w`
avoids all such intersections.  Hence the generic degree is exactly

\[
 \boxed{\deg([q]|_W)=|S_q|.}                          \tag{2.3}
\]

Compactify `T` by `(P^1)^n` and let `H` be the sum of the coordinate
hyperplane classes.  The power map is finite and

\[
                         [q]^*H=qH.                   \tag{2.4}
\]

The projection formula therefore gives

\[
 \boxed{
 |S_q|\deg_H([q]W)=q^d\deg_H(W).}                    \tag{2.5}
\]

This is the arbitrary-codimension replacement for the hypersurface norm
calculation in Note 1792.  It automatically uses the squarefree image and
keeps the stabilizer multiplicity separate.

If `s=dim S`, then the finite component group of `S` contributes only a
bounded periodic factor and

\[
                         |S_q|\le C_Sq^s.             \tag{2.6}
\]

Since every stabilizer orbit lies in `W`, one has `s<=d`.  Equations
(2.5)--(2.6) imply

\[
                 \deg_H([q]W)\gg_W q^{d-s}.           \tag{2.7}
\]

Thus bounded image degree along unbounded `q` forces `s=d`.  A generic
`S`-orbit is then dense and closed in `W`, so irreducibility gives

\[
                              W=wS.                   \tag{2.8}
\]

## 3. Why uniformly bounded Newton support gives bounded degree

The support hypothesis must mean bounded **exponent geometry**, not merely
a bounded number of terms.  More precisely, after multiplying each Laurent
equation by a monomial unit, assume all exponent vectors lie in a fixed
finite box, or in one fixed lattice polytope `P_0`.

After clearing Laurent monomials and homogenizing in `(P^1)^n`, these
equations have uniformly bounded multidegree.  At the generic point of an
irreducible codimension-`c` component, `c` generic linear combinations of
the equations isolate that component.  Multiprojective Bezout therefore
gives a constant

\[
                         \deg_H([q]W)\le C(P_0,n)      \tag{3.1}
\]

independent of the number of supplied equations and of `q`.  Combining
(3.1) with Section 2 proves the generic-coset theorem.

If one assumes only `|supp(F)|<=M`, with exponents allowed to escape, (3.1)
does not follow: a binomial can have arbitrarily large Newton width.  The
argument also fails if a `q`-dependent `GL_n(Z)` change of character lattice
is allowed.  Note 1792 supplies no no-lacunarity theorem, so no stronger
claim about support cardinality is made here.

## 4. Return to the mixed additive--toric variety

The mixed integer map is

\[
 [q](x,y)=(qx,y^q).                                   \tag{4.1}
\]

Multiplication by `q` identifies `B` with its additive image `qB` and
identifies their function fields.  Under this identification, the generic
torus fibre of `[q]V` is exactly `[q]W`.  Thus a uniform toric-support bound
for the generic elimination ideals of `[q]V` satisfies the hypotheses of
Section 3.

If `W_(\bar K)=wS`, translation by the constant split subtorus `S` fixes the
generic fibre.  Taking closures shows

\[
                         S\subset Stab_T(V).           \tag{4.2}
\]

So for a geometrically irreducible positive-dimensional generic fibre the
bounded-support hypothesis really does force a positive-dimensional
vertical stabilizer of the total mixed variety.

For a geometrically reduced generic fibre with components `W_i`, bounded
degree of the total image bounds every component image.  Applying Section 2
to each `W_i` makes each component a coset.  The absolute Galois group of
`K` fixes the character lattice of the split torus, so conjugate components
have the same subtorus direction.  The generic fibre is therefore a finite
union of cosets of one subtorus.  Without geometric reducedness one should
first pass to the reduced generic fibre; bounded support says nothing about
nilpotent multiplicities.

## 5. What is and is not a character conclusion

For a coset `wS`, let

\[
 L=S^\perp\subset M=\mathbf Z^n.                      \tag{5.1}
\]

It is cut out over `\bar K` by finitely many character equations

\[
                         Y^u=c_u,qquad u\in L,        \tag{5.2}
\]

where `c_u in \bar K^*`.  Thus the generic fibre is indeed cut out by
finitely many character cosets.  If `d=0`, this statement merely says that
the generic fibre is a finite set of torus points; it gives no
positive-dimensional stabilizer.  For `d>0`, `dim S=d` and the stabilizer is
positive-dimensional.

Crucially, (5.2) does not say `c_u in \overline Q^*`, nor that the same
constants work for different power images.  The character lattice is
constant; the coset point can move algebraically with the additive base.

## 6. Counterexample to a fixed-envelope inference

Take

\[
 V=\{(x,y_1,y_2)\in\mathbf A^1\times\mathbf G_m^2:y_1=x\},             \tag{6.1}
\]

over the open base `x!=0`.  Its generic torus fibre is

\[
                         \{y_1=x\}\times\mathbf G_m,  \tag{6.2}
\]

a moving coset with stabilizer the second `G_m`.  Under (4.1), writing the
target additive coordinate as `X`, its `q`-th image is

\[
                         q^qY_1-X^q=0,                \tag{6.3}
\]

with `Y_2` free.  The toric support in `(Y_1,Y_2)` is always the two-point
set `{0,e_1}`.  Thus the generic toric support is uniformly minimal.

Nevertheless the hypersurfaces (6.3), for distinct `q`, are pairwise
nonassociate irreducible polynomials in `k[X,Y_1]`.  A nonzero polynomial
has only finitely many irreducible divisors, so no proper algebraic subset of
`A^1 times G_m^2` contains all these images.  Their union is Zariski dense in
the full mixed ambient space.

This example proves that a function-field character conclusion, even with
a fixed vertical stabilizer and two-term toric equations, does not supply
the fixed `\overline Q`-envelope required by the radial argument.  Control
of additive degree or arithmetic height is an additional, independent
obligation.

## 7. Exact checker

`tools/check-generic-torus-fibre-power-degree.py` verifies the stabilizer
and degree ledgers in a non-coset curve and a character coset, and audits
the bounded toric support, pairwise coprimality, and increasing additive
degree of the moving-coset counterexample (6.3).
