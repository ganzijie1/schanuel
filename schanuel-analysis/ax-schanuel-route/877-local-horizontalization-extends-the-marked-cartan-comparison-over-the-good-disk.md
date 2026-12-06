# Local horizontalization extends the marked Cartan comparison over the good disk

## Status

- **THEOREM:** after one fixed shrink around `p=7,a=0`, the three-level
  marked Airy first quotient is uniformly isomorphic to the constant marked
  `A_6` discriminant line.
- **THEOREM:** this comparison remains unimodular on every Hasse--Hermite jet
  order and every Ferrers shape.
- **POSITIVE ADVANCE:** the local-family part of Gate A in Note 872 is
  closed.  The remaining comparison is global algebraic descent to the
  same-circuit Padé/Hermite complex.

## 1. Horizontal frame on the pinned disk

Apply Note 808 at the explicit good point `a_0=0` of Note 860.  After one
fixed rescaling `a=7^m u`, the marked rank-three connection has an integral
horizontal gauge

\[
 G,G^{-1}\in GL_3(O\langle u\rangle),
 \qquad G\equiv I\pmod\pi.                                \tag{1.1}
\]

In this frame the primitive Airy Frobenius is a constant matrix `F_0`, and
the framed return block is

\[
 K_N(u)=K_0(u)F_0^N,
 \qquad K_0,K_0^{-1}\in GL_2(O\langle u\rangle).           \tag{1.2}
\]

The return projection to the minimal slope line is a unit at `u=0` by Note
860, hence remains a unit after shrinking the disk once.

## 2. Three-level filtered quotient

At `p=7`, the two primitive slopes have `pi`-valuations `2` and `4` per
Frobenius level.  Consequently

\[
 \operatorname {Smith}(F_0^{3q})
 =\bigl(\pi^{6q}u_1,\pi^{12q}u_2\bigr)
 =\bigl(7^qu_1',7^{2q}u_2'\bigr),                         \tag{2.1}
\]

with all `u_i,u_i'` units.  In particular, the first filtered quotient at
three levels is

\[
 Q_1(F_0^3)\simeq O/(7).                                  \tag{2.2}
\]

Note 876 identifies (2.2), with its marked return generator, with

\[
 (\operatorname {coker}C_6,[e_1]).                        \tag{2.3}
\]

Since `F_0` and the Cartan object are constant in the horizontal frame and
`K_0(u)` is unimodular, (2.3) extends over the whole pinned disk with only
the fixed comparison ideal already charged in Note 808.

## 3. Arbitrary jet order

For the divided jet algebra `O[u]/(u^T)`, multiplication by `K_0(u)` is a
block Toeplitz automorphism whose diagonal block is `K_0(0)`.  Thus it is
unimodular for every `T`.  Direct sums over Hermite nodes retain this
property for every Ferrers multiplicity shape.

Therefore the marked Cartan endpoint comparison commutes with all local
Hasse truncations:

\[
 \operatorname {Jet}_\Gamma(Q_1(F_0^{3q}))
 \simeq
 \operatorname {Jet}_\Gamma(O/(7^q))                     \tag{3.1}
\]

up to a fixed bounded gauge, uniformly in `q` and `Gamma`.

Adding the single residual endpoint and chaining the Cartan blocks now gives
the local filtered cyclic receiver

\[
 O\langle u\rangle/(7^q\mu)                               \tag{3.2}
\]

with the quotient metric of Note 875.

## 4. Exact remaining theorem

Everything in (1.1)--(3.2) is local analytic at the chosen finite place.
The missing global theorem is:

> Construct one algebraic filtered chain map from the global three-channel
> Padé/Hermite complex to the marked relative exponential complex whose
> localization at `p=7` is (3.1), whose final quotient coefficient is
> `mu=y exp(-x)-1`, and whose kernel/cokernel distortion is
> `O(L log L)+O(1)` independently of `q`.

Once this map exists, the Cartan endpoint marking supplies the primitive
Yoneda chain and Note 875 supplies the bounded residual quotient selector.
No further local Smith, nearby-cycle, or jet nonvanishing statement is
missing.

