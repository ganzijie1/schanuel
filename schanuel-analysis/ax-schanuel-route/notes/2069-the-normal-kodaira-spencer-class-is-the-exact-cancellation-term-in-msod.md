# Note 2069. The normal Kodaira--Spencer class is the exact cancellation term in MSOD

## 1. Result

Notes 2067--2068 show that positive-dimensional suspension and analytic
periodization do not create the needed exceptional geometry.  There is a
further guardrail: even an algebraic monodromy-stable divisor is insufficient
unless its deformation in the normal line is controlled.

Let `H(X,T)=0` be a flat local family of Cartier divisors with

\[
 H(X,0)=U(X)F(X),\qquad U(a)\ne0.                    \tag{1.1}
\]

Suppose the logarithmic horizontal vector at the boundary has the form

\[
 \mathcal N=\partial_T+\tau D_k+R,                   \tag{1.2}
\]

where `R` denotes the remaining vertical or auxiliary directions.  In the
normal line of `B=Z(F)`, define the marked deformation class

\[
 \kappa_H=\left[U^{-1}\partial_T H\right]_{T=0}
       \in\mathcal O_B,                               \tag{1.3}
\]

and similarly let `rho_H=[U^(-1)R(H)]_(T=0)`.  If the divisor is invariant,
then `N(H) in (H)`, and restriction to `B` gives the exact identity

\[
 \boxed{\kappa_H+\tau[D_kF]+\rho_H=0
        \quad\text{in }\mathcal O_B.}                \tag{1.4}
\]

At the selected point,

\[
 \kappa_H(a)+\tau D_kF(a)+\rho_H(a)=0.               \tag{1.5}
\]

Thus monodromy stability forces `D_kF(a)=0` only after proving

\[
 \kappa_H(a)=\rho_H(a)=0.                            \tag{1.6}
\]

Condition (1.6), not stability by itself, is the exact order-one input in
MSOD.

## 2. Coordinate independence

Replace the local equation by `H'=gH`, where `g` is a unit.  Modulo `(H)`,

\[
 \mathcal N(H')=g\mathcal N(H)+\mathcal N(g)H
 \equiv g\mathcal N(H).                              \tag{2.1}
\]

Also `U'=g_0U`.  Dividing by the selected unit therefore leaves (1.4)
unchanged.  The three summands are classes in the normal line

\[
 N_{B/\mathbf A^n}\simeq\mathcal O_B(B),             \tag{2.2}
\]

not artifacts of a chosen polynomial equation.

The class `kappa_H` is the normal Kodaira--Spencer class of the divisor
family.  It measures motion of the divisor relative to the chosen boundary
chart.  The term `tau[D_kF]` is motion of the logarithm coordinate under
monodromy.  Invariance says only that these motions, plus auxiliary motion,
sum to zero.

## 3. The split suspension is the universal cancellation model

Take the one-parameter construction of Note 2067,

\[
 H(X,T)=F(X-Tk).                                      \tag{3.1}
\]

At `T=0`,

\[
 \partial_T H=-D_kF,qquad D_k^XH=D_kF,              \tag{3.2}
\]

and therefore

\[
 (\partial_T+D_k^X)H=0                               \tag{3.3}
\]

identically.  The divisor is perfectly stable under the combined shear,
but its normal deformation class is

\[
 \kappa_H=-[D_kF].                                   \tag{3.4}
\]

It cancels the horizontal derivative exactly.  Since a least counterexample
satisfies `D_kF(a) != 0` for every nonzero rational `k`, this cancellation
is nontrivial at the marked point.

The same calculation works for several parameters and a matrix `K`:

\[
 H(X,T)=F(X-KT),qquad
 \partial_{T_j}H=-D_{K_j}F.                          \tag{3.5}
\]

Hence adding more deck directions merely supplies more exact cancellation
classes; it never forces one of the rational derivatives to vanish.

## 4. The corrected exceptional-intersection target

A usable geometric theorem must do more than produce a stable weakly
special family.  It must distinguish the marked divisor from its translates
and kill its normal deformation class.  The minimal target is:

> **Marked normal-residue vanishing (MNRV).**  For the divisor supplied by
> the selected exceptional intersection, the normal Kodaira--Spencer and
> auxiliary residue classes vanish at the marked point:
> `kappa_H(a)=rho_H(a)=0`, while the horizontal monodromy component is
> `tau D_k` for some nonzero rational `k`.

Then (1.5) immediately gives

\[
 D_kF(a)=0,                                           \tag{4.1}
\]

and least arity is contradicted.  Conversely, without MNRV, (3.1) is an
explicit algebraic countermodel to the inference

\[
 \text{stable divisor}\Longrightarrow D_kF(a)=0.     \tag{4.2}
\]

MNRV is the first-order part of MSOD isolated from its surrounding period
language.

## 5. Relation to current geometric Zilber--Pink theorems

Geometric Zilber--Pink for flat connections organizes loci with smaller
than expected algebraic monodromy and places their weakly special closures
in finitely many algebraic families.  That information concerns the
monodromy group and dimensions.  The split family (3.1) already has a
stable algebraic divisor and the expected weakly special direction, yet
its marked normal class is nonzero.

Therefore an application of those theorems must include a separate
argument that the selected component has zero normal Kodaira--Spencer
class.  Finiteness of weakly special families alone does not imply MNRV.
This is consistent with the family framework in Baldi--Urbanik: their
theorems classify existing atypical/weakly special loci; they do not turn
an isolated numerical period equation into a marked normal-residue
vanishing.

The main route is now reduced to a sharply typed question:

\[
 \boxed{\text{arithmetic selected fibre}}
 \stackrel{?}{\Longrightarrow}
 \boxed{\text{MNRV}}
 \Longrightarrow
 \boxed{D_kF(a)=0}
 \Longrightarrow
 \boxed{\text{arity drop}}.                           \tag{5.1}
\]

Only the first arrow remains open in this chain.

