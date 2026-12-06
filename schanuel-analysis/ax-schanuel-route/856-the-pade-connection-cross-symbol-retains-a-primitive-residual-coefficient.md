# The Padé connection cross-symbol retains a primitive residual coefficient

## Status

- **THEOREM:** the antisymmetrized connection symbol of the Padé input and
  affine residual contains `mu` with coefficient `2 P wedge DP`.
- **THEOREM:** at the Padé base this coefficient has a primitive coordinate
  equal to `2`; it is a unit at every odd prime.
- **THEOREM:** on the selected complex sheet `mu=0`, the remaining symbol is
  controlled by the Padé remainder and its first derivative.
- **CONSEQUENCE:** unlike the affine cone of Note 855, this cross-symbol is
  genuinely residual-dependent after primitive saturation.
- **OPEN:** prove a finite-place congruence on this exact cross-symbol after
  removing all Dwork/Tate comparison factors.

## 1. Definition and exact expansion

Let

\[
 P=(P_0,P_1,P_2),\qquad
 \nu=P-yQ,\qquad
 \mathcal R=\nu+P\mu,                                   \tag{1.1}
\]

where `D` is the derivation in the common cofactor--additive direction of
Note 846.  Define the exterior-valued cross-symbol

\[
 \boxed{
 \Omega_L=P\wedge D\mathcal R-(DP)\wedge\mathcal R
 \in\bigwedge^2A^3.}                                    \tag{1.2}
\]

Since

\[
 D\mathcal R=D\nu+(DP)\mu+P D\mu,
\]

and `P wedge P=0`, one obtains

\[
 \begin{aligned}
 \Omega_L
 &=P\wedge D\nu+\mu P\wedge DP
   -(DP)\wedge\nu-\mu(DP)\wedge P\\
 &=\boxed{
 P\wedge D\nu-(DP)\wedge\nu
 +2\mu P\wedge DP.}                                    \tag{1.3}
 \end{aligned}
\]

The `D mu` term cancels identically, while the coefficient of `mu` doubles
rather than cancels.  This is precisely the cross term absent from the
ordinary derivative `D(P wedge mathcal R)=D(P wedge nu)`.

## 2. Primitive residual coefficient

The three-channel normalization gives

\[
 P_i^{(k)}(0)=\delta_{ik},\qquad0\le i,k\le2.            \tag{2.1}
\]

Hence

\[
 P(0)=e_0,qquad DP(0)=e_1,qquad
 2P(0)\wedge DP(0)=2e_0\wedge e_1.                      \tag{2.2}
\]

After the fixed Padé clearing, the coefficient ideal of
`2 P wedge DP` therefore contains the fixed integer `2` and has no odd
prime divisor.  At every selected odd Dwork prime, the residual coefficient
is primitive.

This survives the affine coordinate change of Note 855.  Substituting
`mu=mu'-nu_0/P_0` into (1.3) changes only the coefficient-only term; the
coefficient of `mu'` remains `2P wedge DP`.  Thus the symbol cannot be made
independent of the residual by the unit elimination which split the affine
cone.

## 3. Selected complex smallness

On the selected exponential sheet, `mu=0` and

\[
 \nu=P-yQ=P-e^xQ=R                                       \tag{3.1}
\]

after the harmless common unit convention.  Therefore

\[
 \Omega_L|_{\mu=0}=P\wedge DR-(DP)\wedge R.             \tag{3.2}
\]

On every fixed bounded complex neighbourhood, Notes 837 and 842 give

\[
 \log\|R\|,\ \log\|DR\|
 \le-2L\log L+O_m(L)                                    \tag{3.3}
\]

before common denominator clearing, while `P,DP` have the already charged
Padé height.  Hence (3.2) has the same selected-sheet factorial smallness as
the Pluecker packet, up to polynomial factors in `L`.

At the algebraic centres of Note 850, Taylor transfer applies to all three
coordinates of (1.2), and a degree-plus-one avoidance grid preserves a
nonzero coordinate unless the entire symbol vanishes identically.  The
primitive coefficient (2.2) rules out identically zero dependence on `mu`.

## 4. The exact finite-place target

Let `Phi` be the marked relative Dwork Frobenius and let `D` be its
Gauss--Manin derivation.  Horizontality has the schematic form

\[
 D\Phi=p\,\Phi D^\sigma                                  \tag{4.1}
\]

after the explicit Tate/Dwork normalization.  Applying (4.1) separately to
`P` and `mathcal R` can create divisibility in (1.2), but all common factors
of `Phi` and the Tate factor `p` must first be saturated.

### Target CS-FROB

For an unbounded sequence of levels, prove that a primitive coordinate of
the normalized cross-symbol satisfies

\[
 \Omega_{L,N}^{\rm prim}
 \in\mathfrak p^{e_N},\qquad e_N\to\infty,              \tag{4.2}
\]

while the coefficient of `mu` remains an odd-prime unit as in (2.2).
Crucially, (4.2) must be a congruence on the complete sum (1.3), not on a
Frobenius coefficient multiplying it.  Then reduction of (1.3) would give a
direct residual-dependent congruence, passing the conservation test of Note
556.

The standard connection identity (4.1) may still cancel completely after
Tate saturation; Target CS-FROB is not claimed here.  What is proved is that
(1.2) is the first explicit same-circuit symbol for which such a theorem
would act on a primitive residual coefficient rather than on an external
comparison line.

