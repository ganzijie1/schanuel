# Theta-smoothed adelic equilibrium profile

## 0. Purpose and boundary

The failure of equal consecutive loads identifies a real logarithmic-potential
problem.  This note computes the natural continuum endpoint scale and the
minimum theta depth that would remove it.  It does **not** construct the
required same-map theta return or prove that every short profile converges to
the continuum equilibrium measure.

For logarithmic energy on `[0,B]`, the equilibrium measure is the rescaled
arcsine law

```text
d mu_B(x)=dx/(pi sqrt(x(B-x))).                      (0.1)
```

Its potential is constant on the interval.  A unit cell adjacent to either
endpoint has mass `Theta(B^(-1/2))`.  Thus a single discrete profile of total
load `T` which follows the continuum equilibrium has endpoint load

```text
Theta(T/sqrt(B)).                                    (0.2)
```

At the active powers this is `N^(21/20+o(1))`, exceeding the coefficient
height power one by exactly `1/20`.

If one legitimate same-owner theta construction can distribute the endpoint
mass over `H=N^(eta+o(1))` interlaced layers, the per-layer endpoint load is

```text
Theta(T/(H sqrt(B)))=N^(21/20-eta+o(1)).             (0.3)
```

Therefore `eta>1/20` gives a strict sublinear power, while `eta=1/20` is the
critical endpoint.  This is a quantitative task for multilevel theta, not a
proof that theta already supplies it.

## 1. Exact endpoint-cell calculation

Substitute `x=B sin^2(theta)` in (0.1).  For `B>=1`,

```text
mu_B([0,1])=(2/pi) arcsin(B^(-1/2)).                 (1.1)
```

Since `y<=arcsin y<=pi y/2` for `0<=y<=1`,

```text
2/(pi sqrt(B)) <=mu_B([0,1])<=1/sqrt(B).             (1.2)
```

The same holds at the right endpoint by symmetry.  If an integer profile of
total mass `T` rounds the mass of every unit cell, its endpoint load differs
from `T mu_B([0,1])` by at most one.  Hence (0.2) is an exact scale statement
for this discretization.

The equilibrium law is relevant because the top-cofactor potentials contain

```text
sum_(k!=j) rho_k log|j-k|.                           (1.3)
```

Constant logarithmic potential is the continuum condition that flattens this
part of the cofactor ratios.  The factorial term, 2-adic potential and
internal primitive content are additional arithmetic fields and can perturb
the true optimum.  Thus (0.2) is a diagnosed continuum scale, not a universal
lower bound for every possible integral profile.

## 2. Active exponent ledger

Use

```text
T=N^(27/20+o(1))/log N,
B=N^(3/5+o(1)).                                      (2.1)
```

Then

```text
power(T/sqrt(B))=27/20-(1/2)(3/5)=21/20.            (2.2)
```

After `H=N^eta` layers the power becomes `21/20-eta`.  The exact threshold
for the coefficient power one is

```text
eta_critical=21/20-1=1/20.                          (2.3)
```

The logarithmic factors do not change these powers.  A construction should
take `eta=1/20+epsilon`, leaving a fixed positive exponent margin.

## 3. Required same-map construction

The candidate provider is:

```text
ThetaSmoothedAdelicEquilibrium:
  (a) build H interlaced integral profile layers whose aggregate node loads
      approximate the arcsine equilibrium distribution;
  (b) keep every layer's real, 2-adic, factorial and primitive-content
      potentials within N^(1+o(1));
  (c) prove an integral prefix identity which adds the layer valuations on
      one primitive marked certificate rather than H unrelated vectors;
  (d) preserve the exact mod-16 class through the minimum-basis/Bockstein
      frame and return to the literal Roy body;
  (e) give all adapted-HN quotient maps with total transition height o(N).
                                                               (3.1)
```

Items `(c)--(e)` are essential.  Merely averaging `H` independently chosen
profiles does not shorten any one polynomial and does not create Stepanov
compression.  The required strict arithmetic compression is precisely that
the terminal valuation is additive across the layers while the coefficient
and transition height sees the smoothed per-layer endpoint load only once.

The existing principal theta-thickening rank theorem shows that distinct
associated-graded symbols can exist.  It does not yet identify those symbols
with the interlaced equilibrium layers or provide the marked integral return.

### 3.1 The integer load-distribution part is available

Partition `[0,B]` into the Voronoi cells of the integer nodes and let
`mu_j` be their arcsine masses.  For any integer layer size `n`, set
`rho_j=floor(n mu_j)` and add one to the coordinates with the largest
fractional remainders until `sum rho_j=n`.  Then

```text
|rho_j-n mu_j|<1.                                    (3.2)
```

The arcsine density is decreasing away from each endpoint up to the centre;
integrating it over a unit cell gives uniformly

```text
max_j mu_j=O(B^(-1/2)).                              (3.3)
```

Therefore

```text
max_j rho_j=O(n/sqrt(B)+1).                          (3.4)
```

Split the active total load into `H` integers `n_l` differing by at most
one and apply this construction to every layer.  This proves the existence
of integer low-order profile loads with the desired endpoint smoothing.
For `eta>1/20`, their maximal load has power below one and hence lies well
below the `Z`-degree cap `A=N^(6/5+o(1))`.

Each layer, however, has order about `T/H`, not `T`.  Equation (3.2) does not
put its circuit in the active order-`T` kernel.  The missing theta prefix
identity must compose the lower-order layers and return one active
certificate.  This is exactly where the same-map arithmetic compression is
needed.

## 4. Interaction with Bost and Stepanov

If (3.1) is built, the local layers become candidates for
`LocalPacketHNTransport`: their direct sum maps onto the actual kernel, and
Bost's surjective slope inequality transports their minimum slopes.  The
arcsine calculation supplies the missing parameter choice `eta>1/20`.

In Stepanov language, the layers must provide arithmetic constraint
compression.  The real Chebyshev theorem forbids interpreting them as free
extra geometric zeros of one exponential polynomial.  The valuation return
in `(c)`, not the continuum potential theory, is what would create the gain.

## 5. Status

```text
INTERVAL_LOG_EQUILIBRIUM_IS_ARCSINE:                PROVED
ARCSINE_ENDPOINT_UNIT_CELL_MASS:                    THETA_B_MINUS_1_OVER_2
SINGLE_LAYER_EQUILIBRIUM_ENDPOINT_POWER:            21/20
THETA_SMOOTHING_CRITICAL_POWER:                     1/20
THETA_SMOOTHING_STRICT_POWER_REQUIRED:              GREATER_THAN_1/20
INTERLACED_INTEGRAL_EQUILIBRIUM_LAYERS:             OPEN
INTEGER_ARCSINE_LOW_ORDER_LOAD_LAYERS:               PROVED
LOW_ORDER_LAYERS_LIE_IN_ACTIVE_ORDER_T_KERNEL:       FALSE
THETA_PREFIX_COMPOSITION_TO_ORDER_T:                 OPEN
SAME_MAP_ADDITIVE_VALUATION_RETURN:                 OPEN
THETA_SMOOTHED_ADELIC_EQUILIBRIUM:                 NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 6. Exact audit and source

The checker verifies the endpoint integral, elementary bounds and all active
power identities:

```powershell
python computations/check_t4_theta_smoothed_adelic_equilibrium_profile.py
```

For the equilibrium-measure fact, see the standard logarithmic-energy
characterization and the arcsine density, for example M. Duits and
A. B. J. Kuijlaars, *An equilibrium problem for the limiting eigenvalue
distribution of banded Toeplitz matrices*:
https://arxiv.org/abs/0704.0378

The endpoint calculation and exponent ledger are derived explicitly above.
