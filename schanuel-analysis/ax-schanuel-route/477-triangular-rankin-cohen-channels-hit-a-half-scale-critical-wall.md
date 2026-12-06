# Triangular Rankin--Cohen channels hit a half-scale critical wall

## Status

`THEOREM` for channel capacity, Kummer tropical matching, and confluent
spectral leading coefficients under the checkerboard density asymptotics.
`BARRIER` for obtaining a strict endpoint gain or an Ax-compatible common
weight from the natural two-dimensional channel packet.

## 1. The multi-total-order packet

Fix a weight-two carrier `H` and form

\[
 W_{ij}=\sum_{t=0}^r\lambda_tH^{r-t}[f_{k_i},g_{l_j}]_t. \tag{1.1}
\]

All summands have output weight `k_i+l_j+2r`.  Expanding the brackets gives
channels

\[
 T_r=\{(a,b):a,b\ge0,\ a+b\le r\},\qquad
 N_r=|T_r|={(r+1)(r+2)\over2}.                          \tag{1.2}
\]

With the standard binomial factors absorbed into `U` and `V`, (1.1) has

\[
 W=U\Lambda V^{\mathsf T}.                              \tag{1.3}
\]

Therefore `rank W<=N_r`, and the least possible order for rank `n` is

\[
 r_{\min}=\left\lceil{\sqrt{8n+1}-3\over2}\right\rceil
 =\sqrt{2n}+O(1).                                       \tag{1.4}
\]

The apparent quadratic channel count depends on the weight polynomials in the
Rankin--Cohen coefficients.  A constant-coefficient scalar operator
`sum c_ab D^a f D^b g` still factors through the two ordinary jet fibers and
has rank at most `r+1`.  Equivalently, (1.2) uses both the modular direction
and a polynomial weight direction.

At full triangle size `n=N_r`, Cauchy--Binet has one term:

\[
 \det W=\det U\det V\prod_{(a,b)\in T_r}\Lambda_{ab}.   \tag{1.5}
\]

For a partial triangle it is a sum of products indexed by a common channel
subset.  Thus the packet still has no new cross-tower symbol.

## 2. Subquadratic jet and carrier costs

At full triangle size,

\[
 \sum_{(a,b)\in T_r}(a+b)
 ={r(r+1)(r+2)\over3},                                  \tag{2.1}
\]

while equalization to total order `r` uses

\[
 \sum_{(a,b)\in T_r}(r-a-b)
 ={r(r+1)(r+2)\over6}.                                  \tag{2.2}
\]

Both are `Theta(n^(3/2))`.  Consequently derivative factorials,
half-integral RC clearing factors, and fixed-value carrier heights contribute
at most `O(n^(3/2) log n)`.  This is a real improvement over the
`n^2 log n` critical-jet cost in Note 475.

## 3. Kummer volume is positive but loses half the logarithmic range

For either tower the carrier-degree multiset is

\[
 \mathcal D_r=\{d\text{ repeated }r-d+1\text{ times}:0\le d\le r\}.
                                                                    \tag{3.1}
\]

Let `H_p` be the sorted multiset of Newton row-difference orders on all
residue classes of a local weight period `t_p`, and let `D_r` be sorted.
The Monge assignment associated to Note 476 is exact:

\[
 V_p=\sum_{q=1}^n(h_{(q)}-d_{(q)})_+.                  \tag{3.2}
\]

In particular,

\[
 V_p\ge E_p(n)-\sum_{d\in\mathcal D_r}d
 =E_p(n)-{r(r+1)(r+2)\over6}.                          \tag{3.3}
\]

For `t_p<<r` this retains the complete local leading term.  But when
`t_p>=r`, the row orders are too shallow relative to (3.1), and (3.2) has no
uniform positive main term.  Hence the effective prime range is only
`t_p lesssim r asymp sqrt(n)`.  Prime number theory in the two weight
progressions then gives, per tower,

\[
 \sum_pV_p\log p=n^2\log n+O(n^2),                     \tag{3.4}
\]

rather than `2n^2 log n`.  Both towers provide the rigorous finite leading
coefficient

\[
 \boxed{2n^2\log n+O(n^2).}                            \tag{3.5}
\]

The loss is sharp for the formal input: binomial carriers and the local model
`f_s=(1+pz)^s` attain the valuation `(h-d)_+` generically.

## 4. Confluent spectral reuse loses the same half

For one checkerboard tower, a channel column has the form

\[
 \sum_\nu c_\nu\alpha_\nu^K y_\nu^a
 P_b(K+6i)x_\nu^i.                                     \tag{4.1}
\]

For a fixed spectral point `nu`, the polynomial degrees `b=0,...,r` give up
to `q=r+1` independent confluent columns.  A full determinant therefore needs
only

\[
 m\sim n/q\sim\sqrt{n/2}                               \tag{4.2}
\]

distinct spectral points.

Using `|alpha_j| asymp j^(-1/2)` and `x_j asymp j^(-3)`, with asymptotically
uniform multiplicity `q`, the confluent Vandermonde gives

\[
 \sum_{u<v}q^2\log|x_u-x_v|
 =-{3\over4}n^2\log n+O(n^2),                          \tag{4.3}
\]

and `K=kappa_f n+O(1)` gives

\[
 qK\sum_{j\le m}\log|\alpha_j|
 =-{\kappa_f\over4}n^2\log n+O(n^2).                  \tag{4.4}
\]

Thus one tower has coefficient `3/4+kappa_f/4`, and two towers have

\[
 \boxed{C_{\rm arch}^{\triangle}
 ={3\over2}+{\kappa_f+\kappa_g\over4}.}                \tag{4.5}
\]

This is exactly half the full checkerboard coefficient
`3+(kappa_f+kappa_g)/2`.  The same phenomenon holds for rectangular channel
sets: increasing confluence capacity in one tower decreases its number of
distinct nodes, and the two retained logarithmic proportions add to one,
not two.

For a single standard bracket of order `n-1`, the weight-polynomial degrees
already run from zero to `n-1`, so one spectral point can support all columns.
This corrects the optimistic hypothetical constant-coefficient estimate
recorded, with an explicit qualification, in Note 475.

## 5. The natural endpoint is again exactly critical

Put `kappa_f+kappa_g=kappa`.  Comparing (3.5) with (4.5), the leading net
coefficient is

\[
 C_{\rm arch}^{\triangle}-2=-{1\over2}+{\kappa\over4}. \tag{5.1}
\]

At the forced natural endpoint `kappa=2`, both sides have coefficient two.
The `n^2 log n` terms cancel exactly.  The subquadratic costs in Section 2 do
not decide the remaining `O(n^2)` sign, while current absolute Pluecker bounds
and local Fitting lower bounds are not sharp enough to compute that sign.

## 6. Common weight creates a larger Ax obstruction

The common output line in (1.1) raises the highest weighted degree by `r`.
If the packet acts on the same selected collision with `n asymp D`, (1.4)
changes the Ax ledger by

\[
 {rN_D\over4}
 ={\sqrt{2\lambda}\over24}D^{7/2}+o(D^{7/2})           \tag{6.1}
\]

when `n=lambda D+o(D)`.  This dominates every available
`D^3 log D` secondary.

A Rees symbol can store the unequal weights formally, but specializing its
homogenizing parameter requires an actual positive-degree theta/Hasse
section.  Its divisor restores (6.1).  Treating the packet as an external
reservoir avoids this Ax term but returns to the factorized, selected-sheet
neutral determinant (1.5).

### BARRIER 6.1

Natural multi-total-order theta/Rankin--Cohen channels improve the rank and
factorial scales, but they simultaneously halve both spectral contraction and
provable Kummer volume.  They are exactly critical at `kappa=2`, and coupling
them to the Ax collision adds a fatal `D^(7/2)` skew.

The missing object must supply a genuine second spectral label which raises
channel rank without polynomial dependence on the row weight, forbids
confluent reuse of one spectral point, and lives in a filtered integral line
without common-weight homogenization.  Ordinary theta multiplication, Hasse
jets, and standard Rankin--Cohen coefficients do not have these properties.

