# A general wedge-conditioning criterion for multi-anchor carriers

Date: 2026-11-28

## 0. Verdict

Let `P_1,...,P_k` be legal dual polynomials for a simultaneous `k`-anchor
Hermite--Pade relation with `M` sampled columns. Suppose

\[
 |L_uP_i|\le\epsilon_iR_i\quad(1\le i\le k,\ 1\le u\le M)         \tag{0.1}
\]

and their anchor matrix `A` obeys

\[
 |\det A|\ge\delta\prod_iR_i.                                      \tag{0.2}
\]

Then every coefficient matrix `X` in the normalized relation satisfies

\[
 H(X)\ge
 \left(\frac{\delta}{(k!)^2{M\choose k}\prod_i\epsilon_i}
 \right)^{1/k}.                                                     \tag{0.3}
\]

Consequently, if `epsilon_i=exp(-g_i Q+o(Q))` and
`delta=exp(-kappa Q+o(Q))`, with fixed `k` and `log M=o(Q)`, then

\[
 \frac{\log H(X)}Q
 \ge\frac{g_1+\cdots+g_k-\kappa}{k}-o(1).            \tag{0.4}
\]

Exterior powers average scalar potential gaps; they do not cancel them.
Subextensive entry height requires an exponentially ill-conditioned anchor
wedge with `kappa>=sum g_i`, unless the vector dual is genuinely coupled and
cannot be represented by the componentwise bounds (0.1).

```text
WELL_CONDITIONED_EXTERIOR_POWER_OF_SCALAR_DUALS:     NO_GAIN
ENTRY_HEIGHT_RATE:                                  AVERAGE_COMPONENT_GAP
EXPONENTIALLY_SINGULAR_ANCHOR_WEDGE:                 PAYS_THE_MISSING_RATE
GENUINELY_COUPLED_VECTOR_DUAL_OUTSIDE_0_1:           NOT_EXCLUDED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact exterior pairing

Taylor duality for the `k` polynomials gives

\[
 A+BX=0,                                                        \tag{1.1}
\]

where `B` is `k by M`. Taking the top exterior power and applying
Cauchy--Binet gives

\[
 (-1)^k\det A
 =\sum_{I\subset\{1,\ldots,M\},\ |I|=k}
   \det(B_I)\det(X_I).                                         \tag{1.2}
\]

Hadamard in the max norm and (0.1) imply

\[
 |\det(B_I)|\le k!\prod_i(\epsilon_iR_i).                      \tag{1.3}
\]

There are `binom(M,k)` summands, so (0.2) forces one coefficient minor to
satisfy

\[
 |\det(X_I)|\ge
 \frac{\delta}{k!{M\choose k}\prod_i\epsilon_i}.               \tag{1.4}
\]

Every such minor is at most `k! H(X)^k`. This proves (0.3).

## 2. Interpretation

For fixed `k`, the combinatorial factors in (0.3) contribute only
`O(log M)`. If every component has the same gap `g` and the anchor wedge is
subexponentially conditioned, (0.4) returns exactly `g`, independently of
`k`. This generalizes the exact `P,xP` two-anchor audit.

Trying to cancel the determinant by making anchor rows nearly dependent
decreases `delta`. In the normalized equation `I+A^(-1)BX=0`, the same loss
appears as the large norm of `A^(-1)`. Thus determinant cancellation is not
free.

The remaining vector-equilibrium possibility is sharply defined: its useful
dual estimate must be coupled before componentwise absolute values are
taken. Nikishin-type negative interactions or different phases matter only
if they give a direct bound on exterior minors that beats the product of
scalar jet bounds without making the anchor wedge singular.

## 3. Reproduction

Run

```powershell
python computations/check_t4_h3_k_anchor_wedge_conditioning.py
```

The checker verifies finite exact Cauchy--Binet identities, the minor bounds,
and the exponent ledger.
