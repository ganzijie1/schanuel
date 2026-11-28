# Two-flow bandwidth audit

## Setup

For the two-logarithm instance of Roy's criterion use the full family

`q_(m,n,k)(U,V)=D^k P_N(mU+nV,2^m 3^n)`

for `0<=m,n<=N^s1` and `0<=k<=N^s0`.  Write

`P_N(Z,W)=sum_j f_j(Z)W^j`, with `deg f_j<=A=floor(N^t0)`.

On the `W^j` component the two normalized translation operators are

`S_U=2^(-j)T_(U,2)=exp(U partial_Z)` and
`S_V=3^(-j)T_(V,3)=exp(V partial_Z)`.

## Exact logarithm lemma

Let `N=partial_Z` on polynomials of degree at most `A`.  Then `N^(A+1)=0`
and

`log(S_U)=sum_(r=1)^A (-1)^(r+1)(S_U-I)^r/r=U N`.

Moreover, no polynomial in `S_U` of degree below `A` represents `log(S_U)`
on this space.  Indeed `S_U` is a unipotent Jordan operator with minimal
polynomial `(X-1)^(A+1)` (for `U!=0`), while the residue class of `log X`
modulo `(X-1)^(A+1)` has nonzero coefficient `(-1)^(A+1)/A` in degree `A`
in `X-1`.  The same statement holds for `S_V`.

Consequently, an exact strategy that first recovers the step lengths from
`log(S_U)` and `log(S_V)` requires translation bandwidth at least
`A=N^t0`.  Roy supplies only `N^s1`; for the standard feasible tuple

`(t0,t1,s0,s1,u)=(1.2,0.5,1.25,0.7,1.3)`,

this is exponentially separated at the power scale.

## Scope of the obstruction

This rules out the operator-logarithm implementation, not the full two-flow
Macaulay strategy.  The coefficient polynomials `q_(m,n,k)(U,V)` already live
in `Q[U,V]`, so reduction modulo a hypothetical `G(U,V)` may exploit the curve
directly without reconstructing `U` and `V` from translations.

The remaining test is therefore narrow: form the two-flow curve Macaulay row
extension `A_G=[B_G;c]` and determine whether

`||pl_prim(B_G)||/||pl_prim(A_G)||`

admits a `G`-dependent upper bound of order
`exp(O_G(N^kappa polylog N))` for some `kappa<u`.  The evaluation projection
still gives the opposing lower bound `exp(N^u-O_G(E+log s))`.  A successful
upper bound enters the proof phase; a matching supercritical lower bound ends
this route.
