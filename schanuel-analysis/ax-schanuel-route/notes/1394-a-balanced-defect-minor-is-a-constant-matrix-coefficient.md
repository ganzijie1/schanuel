# A balanced defect minor is a constant matrix coefficient

## 1. From the full Wronskian to a proper defect minor

Let `E` be a finite-dimensional `K`-section space stable under algebraic
translation by a connected algebraic group `G`, with representation

\[
                         \rho:G\longrightarrow GL(E).       \tag{1.1}
\]

The balanced Laurent space of Note 1389 has `det rho=1`, which makes its
full Wronskian independent of the base point.  A defect construction uses
a proper `r`-plane `R subset E`, represented by
`r_0 in wedge^r R`, and a fixed arithmetic covector
`lambda in wedge^r E^vee`.  Its Pluecker matrix coefficient is

\[
             \Delta_{R,\lambda}(g)
       =\langle\lambda,(\wedge^r\rho(g))r_0\rangle\in K[G]. \tag{1.2}
\]

At a `K`-generic numerical point `p` of an irreducible locus `V subset G`,
the value `Delta(p)` is algebraic over `K` only if the restriction
`Delta|_V` belongs to the finite constant field of `K(V)/K`.  In the
geometrically integral case it must be constant in `K`.  This is the
generic-point principle of Note 1385 applied to the proper minor.

Thus balancing the determinant character of the full representation does
not automatically algebraize its proper minors.  A useful proper minor
must be a constant matrix coefficient on `V` (or on the group orbit being
used).

## 2. Exact finite-dimensional criterion

Put

\[
 C_R=\operatorname {span}_K\{
   (\wedge^r\rho(g))r_0-r_0:g\in G(\overline K)\}
       \subset\wedge^rE.                                  \tag{2.1}
\]

Then

\[
 \boxed{
 \Delta_{R,\lambda}(g)\text{ is constant on }G
 \Longleftrightarrow
 \lambda(C_R)=0.}                                        \tag{2.2}
\]

Indeed, subtracting the value at the identity in (1.2) gives exactly the
pairing with the generators in (2.1).  Since `wedge^r E` is finite
dimensional, `C_R` is finite dimensional and the condition is an ordinary
linear annihilator computation over `K`.

For `G_a^n times G_m^n`, (2.2) can be checked by the commuting infinitesimal
nilpotent operators for the additive translations and the integral weight
decomposition for the torus.  The fixed covector must annihilate every
nonzero torus weight occurring in the cyclic exterior module and every
positive nilpotent descendant of its weight-zero part.  This is the exact
representation-theoretic meaning of a **balanced defect minor**.

## 3. Two minimal examples

For the torus representation with basis `e_-,e_0,e_+` of weights
`-1,0,1`, take

\[
 r_0=e_-+e_+,qquad\lambda=e_-^\vee+e_+^\vee.             \tag{3.1}
\]

Then

\[
                         \Delta(u)=u^{-1}+u,               \tag{3.2}
\]

which is nonconstant and therefore transcendental at a generic
transcendental `u`.  The full exterior determinant is nevertheless one.
This shows why Note 1389 does not automatically descend every relation
minor.

For additive translation on `E=<1,x>`, use

\[
 \rho(z)e_x=e_x+ze_1,qquad r_0=e_x,qquad\lambda=e_x^\vee. \tag{3.3}
\]

Although the line `K e_x` is not invariant, its displacement space is
`K e_1`, which `lambda` annihilates.  Hence

\[
                         \Delta(z)=1.                      \tag{3.4}
\]

This is the elementary leading-coefficient mechanism behind Hermite
triangularity: a proper constant minor can exist without the defect plane
being invariant or special.

## 4. Why moving the dual does not solve arithmetic descent

For any fixed `lambda`, the contragrediently moving covector

\[
                  \lambda_g=(\wedge^r\rho(g))^{-\vee}\lambda \tag{4.1}
\]

satisfies

\[
 \langle\lambda_g,(\wedge^r\rho(g))r_0\rangle
 =\langle\lambda,r_0\rangle.                            \tag{4.2}
\]

But at `g=p` its coordinates are generally transcendental.  Equation
(4.2) is therefore another joint/moving construction, not a fixed
`O_K`-lattice functional.  Arithmetic use requires a fixed `lambda`
satisfying (2.2), not cancellation by a dual chosen after evaluation.

## 5. Interface with Ax--Schanuel and the Ferrers programme

Condition (2.2) supplies the algebraic-normality part of the desired
bordered determinant.  It can be attacked by the existing
Ferrers/Hermite calculations: identify a fixed top-weight covector and
prove that every nonconstant translation descendant lies below its pivot,
so the pairing is a nonzero constant.

This condition is separate from Ax--Schanuel.  If no fixed covector passes
(2.2), one may instead study the zero divisor of the nonconstant matrix
coefficient; Ax--Schanuel becomes relevant only after persistent vanishing
is shown to create a non-special positive-dimensional exponential germ, as
in Note 1391.  It still does not make the generic value algebraic.

Even a nonzero constant minor gives normality, not smallness.  To enter
Philippon one must attach it to the first omitted analytic remainder and
prove a two-sided estimate whose height avoids the factorial loss of Note
1390.  The next concrete construction target is therefore:

> find a Ferrers-bordered cyclic exterior submodule `C_R` and a fixed
> primitive covector `lambda` with `lambda(C_R)=0` and
> `lambda(r_0)` a unit, then identify the adjacent omitted coefficient as a
> nonzero small remainder.

Unlike a general appeal to “balanced characters,” this is a finite exact
linear-algebra statement that can be checked at each proposed window.

## 6. Verification

`tools/check-balanced-defect-matrix-coefficient.py` verifies the torus
failure (3.2), the additive leading-coefficient success (3.4), the full
balanced determinant, and the contragredient moving-dual identity.
