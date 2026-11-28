# Growing-confluence Gram partition ratio and candidate exterior exponent

Date: 2026-11-28

## 0. Verdict

The full-jet exterior Christoffel kernel has an exact positive partition-ratio
representation.  Let

```text
A_s[h,(j,r)]=(h)_r j^(h-r),
0<=h<N=floor(s^2/2),       0<=j,r<s,
b_s[h]=s^h,
K_s=b_s^t(A_s A_s^t)^(-1)b_s.
```

Then

```text
K_s=det(A_s A_s^t+b_s b_s^t)/det(A_s A_s^t)-1
   =Z_s^ext/Z_s,                                             (0.1)
```

where `Z_s` is the sum of squared maximal jet minors and `Z_s^ext`
is the sum of squared minors containing the external column `b_s`.

A constrained-log-gas saddle for the initial-segment confluent minors predicts

```text
kappa=lim log(sqrt(K_s))/s^2
     =G_*=3/4 log(3)-log(2)
     =0.1308120359411369... .                                (0.2)
```

High-precision values through `s=20` approach this constant, with finite-size
and parity oscillations.  At `s=20`,

```text
kappa_20=0.1276786979211933098835,
G_*-kappa_20=0.00313333801994365... .                         (0.3)
```

This is evidence for equality in (0.2), not a proof.  The missing theorem is a
large-deviation/boundary-free-energy result for **all** confluent minors.  The
initial-segment minors have an ordinary capped log-gas determinant, but the
full Cauchy--Binet sums also contain arbitrary derivative-order sets and their
confluent Schur factors.  No bound presently shows that these factors leave the
order-`s^2` boundary free energy unchanged.

```text
EXTERNAL_KERNEL_GRAM_DETERMINANT_RATIO:              PROVED
EXTERNAL_KERNEL_CAUCHY_BINET_PARTITION_RATIO:        PROVED
INITIAL_SEGMENT_CONFLUENT_VANDERMONDE_FORMULA:       PROVED
CONSTRAINED_GAS_CANDIDATE_KAPPA_EQUALS_GSTAR:        CONJECTURED
NUMERICAL_KAPPA_S8_TO_S20:                           HIGH_PRECISION_VERIFIED
FULL_CONFLUENT_MINOR_LDP_WITH_BOUNDARY_FREE_ENERGY:  OPEN
KAPPA_STRICTLY_BELOW_GSTAR:                          NOT_PROVED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact determinant and partition identities

Put `G_s=A_s A_s^t`.  The matrix determinant lemma gives

```text
det(G_s+b_s b_s^t)=det(G_s)(1+b_s^t G_s^(-1)b_s),   (1.1)
```

which proves the first equality in (0.1).  Cauchy--Binet gives

```text
Z_s=sum_(I subset [s]^2, |I|=N) det(A_s[:,I])^2,    (1.2)
```

and, after adjoining a distinguished external column `*`,

```text
Z_s^ext=sum_(J subset [s]^2, |J|=N-1)
          det([A_s[:,J],b_s])^2.                    (1.3)
```

Applying Cauchy--Binet to `[A_s,b_s]` shows

```text
det(G_s+b_s b_s^t)=Z_s+Z_s^ext,                     (1.4)
```

and hence the second equality in (0.1).  Both partition functions are sums of
nonnegative integers.  There is no cancellation and no probabilistic analogy
is needed for these identities.

Equivalently, under the volume-sampling probability

```text
Pr_s(I)=det(A_s[:,I])^2/Z_s,
```

`K_s` is a ratio of the partition function with one forced external
functional to the unforced partition function.  What remains is to estimate
that ratio on the boundary scale `s^2`.

## 2. The solvable initial-segment sector

For a multiplicity vector

```text
m=(m_0,...,m_(s-1)),       0<=m_j<=s,
```

select at node `j` exactly the initial derivative segment
`r=0,...,m_j-1`.  If `sum m_j=M`, its square confluent Vandermonde determinant
is

```text
D_s(m)^2=
 [product_j product_(r=0)^(m_j-1) (r!)^2]
 [product_(i<j)(j-i)^(2m_i m_j)].                    (2.1)
```

If `sum m_j=N-1` and the external value at `s` is adjoined, then

```text
D_s^ext(m)^2=D_s(m)^2 product_j(s-j)^(2m_j).         (2.2)
```

These formulas are exact.  They exhibit the external kernel as an insertion
free energy for a capped confluent log gas, provided the initial-segment
sector has the same boundary free energy as the full sums (1.2)--(1.3).

It is important that this proviso is real.  Even at `s=2,3`, noninitial
derivative selections can have nonzero minors.  The checker prints their exact
contribution.  At `s=3`, initial segments account for only
`822/24552=0.03348...` of `Z_s` and `5248/48168=0.10895...` of `Z_s^ext`.
Therefore (2.1) is not an exact reduction of (1.2).

## 3. Continuum saddle and the candidate constant

Define the empirical occupancy measure

```text
mu_s=(1/s^2) sum_j m_j delta_(j/(s-1)).              (3.1)
```

The constraints `0<=m_j<=s` and `sum m_j~c s^2` become

```text
dmu=alpha(x)dx,       0<=alpha<=1,
integral_0^1 alpha=c.                                  (3.2)
```

After removing the common powers of `s`, the order-`s^4` part of
`log D_s(m)^2` is twice the logarithmic energy

```text
E(alpha)=integral integral alpha(x)alpha(y)log|x-y| dxdy. (3.3)
```

The factorial product in (2.1) is only `O(s^3 log s)` and does not affect the
leading equilibrium profile.  At `c=1/2`, the unique capped equilibrium is

```text
a=(2-sqrt(3))/4,
alpha_*(x)=1,                              x in [0,a] union [1-a,1],
alpha_*(x)=(2/pi)asin(1/(4sqrt(x(1-x)))),  a<x<1-a.   (3.4)
```

Let `U_*(x)=integral alpha_*(y)log|x-y|dy`.  Its Euler--Lagrange value is a
constant `C_*` on the free band.  Removing one internal particle from that
band changes the squared Vandermonde free energy by `-2C_* s^2+o(s^2)`.
Equation (2.2) shows that inserting the external particle changes it by
`2U_*(1)s^2+o(s^2)`.  The common scale and factorial terms cancel or are
`o(s^2)`.  Thus the formal boundary saddle is

```text
log(Z_s^ext/Z_s)=2s^2[U_*(1)-C_*]+o(s^2),            (3.5)
```

and therefore

```text
kappa=U_*(1)-C_*=G_*.                                (3.6)
```

The companion constrained-equilibrium audit proves exactly

```text
G_*=3/4 log(3)-log(2).                                (3.7)
```

### 3.1 What is theorem and what is saddle calculus

The following parts are proved:

```text
(1.1)--(1.4): exact full partition ratio;
(2.1)--(2.2): exact initial-segment determinants;
(3.4), (3.7): exact constrained equilibrium and potential gap.
```

The inference (3.5) for the **full** partition functions is conjectural.  A
proof needs all of the following:

1. an LDP for arbitrary derivative-order patterns, not only multiplicities;
2. control of generalized confluent-Schur factors at order `s^4`;
3. a boundary free-energy expansion accurate to `o(s^2)`, stronger than a
   bulk LDP accurate only to `o(s^4)`;
4. uniformity when the inserted external point is one lattice step beyond a
   saturated edge.

The number of all derivative subsets is `exp(Theta(s^2))`.  Hence replacing
the full partition sum by the initial-segment sector without a comparison
theorem could change precisely the scale being measured.

## 4. High-precision calibration

The Gram entries are built directly from power sums,

```text
G_s[h,k]=sum_(r<=min(h,k,s-1))(h)_r(k)_r
          sum_(j=0)^(s-1) j^(h+k-2r).                (4.1)
```

Rows and columns are scaled by `s^(-h)`; the external vector then becomes the
all-one vector, while `K_s` is unchanged.  Only one `N x N` matrix is retained
at a time.  Every new value is repeated at two precision levels.

| `s` | `log sqrt(K_s)/s^2` | `G_*-kappa_s` |
|---:|---:|---:|
| 8  | 0.092836844079410441 | 0.037975191862 |
| 10 | 0.105828478579897146 | 0.024983557361 |
| 12 | 0.114327364565806810 | 0.016484671375 |
| 13 | 0.114445805224386694 | 0.016366230717 |
| 14 | 0.121672013815657709 | 0.009140022125 |
| 15 | 0.124337329921694738 | 0.006474706019 |
| 16 | 0.126070012151932361 | 0.004742023789 |
| 17 | 0.127099554729553113 | 0.003712481212 |
| 18 | 0.126816161171489661 | 0.003995874770 |
| 19 | 0.125728940828774851 | 0.005083095112 |
| 20 | 0.127678697921193310 | 0.003133338020 |

The nonmonotonicity is genuine at the displayed precision.  It rules out
using monotone extrapolation, but the shrinking gap and the exact saddle
constant strongly favor `kappa=G_*`.  The table does not rule out a smaller
limit or persistent subsequence oscillations.

At `s=19`, roughly 300 decimal digits produce a false shift of about
`4.8e-5`; 500 and 650 digits agree far beyond the displayed figures.  At
`s=20`, 650 and 800 digits agree.  This is why ordinary double-precision scans
are not evidence in this problem.

## 5. Consequence for the multiplicity bridge

The optimized root-density construction gives, for every fixed
`gamma<G_*`,

```text
rho_s<=exp(-gamma s^2+O(s log s)).                   (5.1)
```

The Cauchy--Schwarz bridge would require `kappa<gamma`.  If the candidate
equality (0.2) is correct, no fixed `gamma<G_*` can satisfy this.  The two
exponents meet at the same constrained-equilibrium constant, so optimizing
the root density has reached the natural barrier of global Cauchy--Schwarz.

This does not prove the height inequality impossible.  It says the next gain
must use structure discarded by the norm:

```text
signed/reflection-block correlation,
phase cancellation in the actual jet vector,
or a boundary free-energy correction beyond the leading potential saddle.
```

## 6. Reproduction

Run the exact identities and the stable values through `s=12` with

```powershell
python computations/check_t4_h3_growing_confluence_partition_ratio.py
```

The longer high-precision calibration through `s=20` is

```powershell
python computations/check_t4_h3_growing_confluence_partition_ratio.py --extended
```

The extended run is intentionally slow and sequential.  It does not retain
matrices from earlier values of `s`.
