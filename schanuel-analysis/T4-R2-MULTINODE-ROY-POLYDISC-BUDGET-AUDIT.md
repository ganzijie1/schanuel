# T4 rank-two multinode Roy polydisc budget

Date: 2026-11-27

## 1. Verdict

Let

```text
L=(A+1)^2(B+1)^2,
M_H=H(H+1)/2,
```

and use the genuinely linear coefficient lattice from
`T4-MULTIVARIATE-ROY-LINEAR-PROVIDER-PROTOTYPE-AUDIT.md`.  There are two
different simultaneous-smallness budgets, and they must not be conflated.

If a rank-two Roy grid has side length `K`, treating its `K^2 M_H` complex
jet values as unrelated linear forms gives only

```text
U_nodewise << Delta L/(K^2 M_H).                         (1.1)
```

For the current exponent tuple

```text
(a,b,h,k,d,u)=(6/5,3/5,32/25,33/50,1,27/20),           (1.2)
A=N^a, B=N^b, H=N^h, K=N^k, Delta=N^d,
```

the exponent in (1.1) is

```text
d+2a+2b-2k-2h=18/25 < 27/20.                           (1.3)
```

Thus direct multinode Dirichlet/Siegel approximation does not supply the
halo.  The occasionally quoted exponent `69/50` is obtained only when `K`
means the **total** number of nodes.  In rank two the full box has `K^2`
nodes, so that count is inapplicable.

There is nevertheless a strict analytic route.  A two-complex-variable
Taylor-box lemma constructs many genuinely bivariate integer polynomials
whose associated exponential polynomials are small on the whole polydisc
containing the grid.  Its sufficient exponent conditions are

```text
2a+2b+d > 3u,                                           (1.4)
u > max(d,a,b+k,h).                                     (1.5)
```

For (1.2),

```text
2a+2b+d-3u=11/20,
u-max(d,a,b+k,h)=u-h=7/100.                             (1.6)
```

Consequently the current tuple has a genuine, though narrow, rank-two
linear-polydisc halo window.  It yields

```text
exp(-2N^(27/20+o(1)))  on the polydisc,
exp(-N^(27/20+o(1)))   for all |beta|<H at all K^2 nodes. (1.7)
```

No product of scalar Roy values is used.

The same construction supplies an asymptotically full independent short
space.  A tensor operator-Vandermonde block gives a controlled, nonzero
adaptive six-coordinate exterior at the **coefficient/relationship
endpoint**, with logarithmic inverse and denominator cost
`O(B log(A+B))=N^(3/5+o(1))`.  Separately, injectivity of the full analytic
sampling map gives some nonzero six-row minor made from small values.  The
two statements concern the same six short coefficient columns but different
output maps.  No based intertwiner currently identifies their determinant
lines.  In particular, it is not proved that the analytic minor can be
chosen on the preassigned six rows `{beta in N^2:|beta|<3}` or that it has a
subcritical arithmetic owner.  The polydisc argument therefore proves the
analytic halo, but not a same-endpoint same-labelled
`MultivariateRoyHaloProvider`.

```text
FULL_R2_GRID_DIRECT_NODEWISE_27_OVER_20:              FALSE_BY_BUDGET
R2_POLYDISC_TAYLOR_BOX_HALO:                          PROVED
R2_POLYDISC_CURRENT_TUPLE:                            STRICTLY_FEASIBLE
R2_SHORT_SPACE_INDEPENDENT_COLUMNS:                   PROVED
NONLINEAR_SCALAR_VALUE_PRODUCTS_USED:                 FALSE
ADAPTIVE_COEFFICIENT_ENDPOINT_EXTERIOR:                PROVED_WITH_CONTROLLED_OWNER
ADAPTIVE_ANALYTIC_SIX_ROW_MINOR:                       NONZERO_OWNER_OPEN
COEFFICIENT_TO_ANALYTIC_DETERMINANT_LINE_INTERTWINER:  OPEN
FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:              OPEN
KAWASHIMA_2025_DIRECT_MULTINODE_PROVIDER:              FALSE
MULTIVARIATE_ROY_HALO_PROVIDER:                        OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 2. Two-variable Taylor-box lemma

Let `g_1,...,g_L` be holomorphic on the outer bidisc `D_R^2`, and suppose

```text
sum_i ||g_i||_(D_R^2) <= exp(E).                       (2.1)
```

Fix `0<theta<1`, put `X=floor(exp(Delta))`, and consider all coefficient
vectors in `{0,...,X}^L`.  Expand on the inner bidisc `D_(theta R)^2` and
retain the Taylor monomials of total degree `<T`.  Their number is

```text
m_T=T(T+1)/2.                                          (2.2)
```

Cauchy's inequality bounds the discarded tail by

```text
C_theta X exp(E)(T+1)theta^T.                          (2.3)
```

Take

```text
T >= C_theta(Delta+E+V+log(2+Delta+E+V)).              (2.4)
```

Then (2.3) is at most `exp(-V)/2`.  Partition the real and imaginary
parts of the `m_T` retained scaled Taylor coefficients into intervals of
length `exp(-V)/(4m_T)`.  The number of boxes is at most

```text
B_box <= (C m_T exp(Delta+E+V))^(2m_T).                 (2.5)
```

If

```text
L log(X+1) > log B_box,                                 (2.6)
```

two coefficient vectors occupy the same box.  Their nonzero difference
`c in Z^L` has `||c||_infinity<=X` and

```text
||sum_i c_i g_i||_(D_(theta R)^2) <= exp(-V).           (2.7)
```

Keeping the whole fibre gives at least

```text
q >= L-floor(log(B_box)/log(X+1))                       (2.8)
```

linearly independent differences satisfying (2.7).  Indeed, a real affine
`d`-plane has an injective projection to some `d` coordinate axes and hence
meets `{0,...,X}^L` in at most `(X+1)^d` points.  This is the same
affine-fibre argument as in the scalar multivector audit; the only new cost
is `m_T=Theta(T^2)`.  When `V` dominates `Delta+E`, (2.6) is implied by

```text
L Delta >> V^3.                                        (2.9)
```

Equations (1.4) and (2.8) follow from (2.9): the exceptional codimension
has exponent at most `3u-d`, strictly below `2a+2b`.

For the exponential-polynomial basis

```text
g_(a1,a2,b1,b2)(z1,z2)
 =z1^a1 z2^a2 exp(b1 z1+b2 z2)                         (2.10)
```

on a bidisc of radius `O(K)`, fixed translations and fixed nonzero
exponential prefactors change only constants, and

```text
E=O(A log(K+2)+BK+log L).                              (2.11)
```

Thus the exponent of `E` is at most `max(a,b+k)`.  Take the inner radius
large enough to contain unit bidiscs about all grid points.  Cauchy's
estimate gives, for `|beta|<H`,

```text
|partial^beta f(z_m)| <= beta! exp(-2N^u).              (2.12)
```

Since `log(beta!)=O(H log H)=o(N^u)` under `h<u`, (1.7) follows.  The
operators `partial_(z_j)` are exactly the trajectory realizations of
`D_j=partial_(X_j)+Y_j partial_(Y_j)`.

## 3. Linear exterior and the remaining fixed-label gap

The construction above searches the full lattice `Z^L`; it never restricts
to rank-one tensors.  Every jet is one linear functional of one coefficient
vector.  Formula (2.8) supplies far more than six independent short vectors.

At the fixed coefficient-jet node used in
`RESTRICTED-MULTIAUXILIARY-ROY-SURVIVAL-AUDIT.md`, the scalar square block is

```text
J_(A,B,c)=L_partial V_(0,...,B) diag(c^0,...,c^B),      (3.1)
```

with

```text
||J^(-1)||_infinity <= (B+1)^(B+1)(A+1)^B,
den(J^(-1)) | c^B B!.                                  (3.2)
```

For two axes use the literal tensor linear map `J tensor J`.  This is a
map on the full coefficient tensor lattice, not multiplication of evaluated
scalar values.  It is injective, its inverse norm is the square of (3.2),
and its inverse denominator divides `(c^B B!)^2`.  Therefore any six
independent short coefficient vectors have a nonzero coefficient-endpoint
wedge.  By Cauchy-Binet, some six coefficient-endpoint coordinates give a
nonzero minor; charging its inverse and denominator once costs only

```text
O(B log(A+B))=o(N^u).                                  (3.3)
```

This proves an adaptive six-coordinate linear exterior in the rational
coefficient endpoint.  These coordinates are polynomial coefficients after
the operator-Vandermonde transform; they are not the small complex Roy
values from (1.7).

On the analytic side, the Cartesian confluent sampling map is injective once
each axis has sampling capacity `KH >= (A+1)(B+1)`.  The current exponent
margin is

```text
k+h-(a+b)=7/50>0.                                      (3.4)
```

Hence six independent short columns have some nonzero analytic six-row
minor, all of whose entries are Roy-small.  This rank argument gives no
quantitative lower singular value, integral content, or comparison to the
coefficient-endpoint wedge.  The winning coordinates also need not be the
six fixed low multijets.  A near-full short space can still lie in the kernel
of that fixed rank-six projection because its exceptional codimension in
(2.8) tends to infinity.  Neither Siegel's lemma nor Cauchy-Binet repairs
this determinant-line and label mismatch.

The exact missing assertion is

```text
wedge^6(pr_B3 Phi_analytic(S_short)) != 0,              (3.5)
```

with a subcritical primitive-minor owner and a based determinant-line
intertwiner to the coefficient endpoint, where `pr_B3` is the prescribed
six-label projection.  This is a restricted interpolation-determinant or
fixed-frame theorem, not another dimension estimate.

## 4. Tensor degree allocation

For anisotropic boxes `(A_i,B_i)` and grid side exponents `k_i`, put

```text
L=product_i (A_i+1)(B_i+1),
ell=sum_i(a_i+b_i).                                    (4.1)
```

The two-variable polydisc condition becomes

```text
ell+d>3u,
u>max_i(d,a_i,b_i+k_i,h_i).                            (4.2)
```

Redistributing a fixed value of `ell` cannot improve the first inequality;
it can only reduce the largest basis-growth term in the second.  For direct
nodewise approximation the relevant exponent is

```text
d+ell-(k_1+k_2)-(h_1+h_2),                             (4.3)
```

so balanced tensor allocation also cannot rescue (1.3).  The gain comes
from analytic polydisc correlation, not from recounting tensor dimensions.

## 5. Kawashima 2025: exact use and exact mismatch

Kawashima, *Pade approximations for products of functions*, arXiv:2511.10057,
Proposition 3.8 proves that

```text
T:g(z) -> g(log(1+z))                                  (5.1)
```

is an order-preserving linear bijection from a one-variable exponential
Pade space to the one-variable system

```text
(1+z)^omega_i log^j(1+z).                              (5.2)
```

Corollary 3.9 gives explicit approximants, and Lemma 4.2 gives an integral
denominator containing

```text
(n+2)!^(r_1+...+r_m)                                   (5.3)
```

together with powers of the rational frequency-difference denominators and
an lcm factor.  These are useful exact normal-form and finite-owner formulas.

They do not directly provide (1.7):

1. (5.1) is one formal variable and preserves order at the single expansion
   point `z=0`; it does not control a rank-two growing Cartesian node grid.
2. The arithmetic theorem evaluates at a fixed algebraic `alpha` and uses
   rational `omega_i`.  The Roy nodes and exponential tuple are generally
   transcendental and grow with `N`.
3. Tensoring two pure Pade remainders makes their evaluated remainder a
   product of two scalar values.  That is precisely the nonlinear provider
   forbidden here.  Taking the full tensor coefficient lattice restores
   linearity but gives no new two-variable remainder theorem.
4. If the logarithmic multiplicity `R=sum r_i` must cover `H` and `n` covers
   the `B` frequency range, (5.3) has

   ```text
   log denominator >= R log((n+2)!)=N^(h+b+o(1)).       (5.4)
   ```

   At the current tuple `h+b=47/25>27/20`.  If `R` is fixed, the denominator
   is subcritical but the construction no longer covers the growing halo.

Thus Kawashima supplies a clean one-variable change-of-coordinates model and
an explicit denominator warning.  It does not close (3.4) or furnish the
rank-two multinode halo.

## 6. Reproduction

Run

```powershell
python computations/check_t4_r2_multinode_roy_polydisc_budget.py
```

The checker verifies all rational exponent margins, the node-count
distinction, a finite Taylor-box count, the independent-fibre bound, the
tensor inverse-owner formula, and the Kawashima denominator exponent.
